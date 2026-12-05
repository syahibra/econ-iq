// econ-iq front end: read the form, ask the Python API, show the answer.
const $ = (id) => document.getElementById(id);

const money = $("money");
const moneyRange = $("money-range");
const round = $("round");
const streak = $("streak");
const errorBox = $("error");

const BAR_MAX = 6000; // money value at the right end of the meter
const fmt = (n) => "$" + Number(n).toLocaleString("en-US");

function currentSide() {
  return document.querySelector('input[name="side"]:checked').value;
}

function drawTicks(thresholds) {
  const labels = [
    ["Force", thresholds.force],
    ["Half", thresholds.half],
    ["Full", thresholds.full],
  ];
  $("ticks").innerHTML = labels
    .map(([name, value]) => {
      const left = Math.min((value / BAR_MAX) * 100, 100);
      return `<span class="tick" style="left:${left}%">${name}<br>${fmt(value)}</span>`;
    })
    .join("");
}

function render(data) {
  errorBox.hidden = true;
  $("verdict").textContent = data.title;
  $("reason").textContent = data.reason;
  $("if-win").textContent = fmt(data.if_win);
  $("if-lose").textContent = fmt(data.if_lose);
  $("team").textContent = fmt(data.team_money);
  $("fill").style.width = Math.min((data.money / BAR_MAX) * 100, 100) + "%";
  drawTicks(data.thresholds);
}

function showError(message) {
  errorBox.textContent = message;
  errorBox.hidden = false;
}

let pending = 0;
async function update() {
  document.documentElement.dataset.side = currentSide();
  const params = new URLSearchParams({
    side: currentSide(),
    money: money.value || 0,
    round: round.value || 1,
    streak: streak.value || 0,
  });
  const ticket = ++pending;
  try {
    const response = await fetch("/api/advice?" + params);
    const data = await response.json();
    if (ticket !== pending) return; // a newer request already won
    if (!response.ok) return showError(data.error || "Check your numbers and try again.");
    render(data);
  } catch (err) {
    showError("Can't reach the server. Is app.py still running?");
  }
}

// keep the slider and the number box in sync
moneyRange.addEventListener("input", () => { money.value = moneyRange.value; update(); });
money.addEventListener("input", () => { moneyRange.value = money.value; update(); });
[round, streak].forEach((el) => el.addEventListener("input", update));
document.querySelectorAll('input[name="side"]').forEach((el) => el.addEventListener("change", update));

update();
