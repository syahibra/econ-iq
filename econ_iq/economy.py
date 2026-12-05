"""Simplified CS2 round-economy rules.

These numbers are rules of thumb, not an official source. Kill rewards,
bomb plant bonuses and patch changes are not modelled. Check them against
the current game before relying on them.
"""

# Money a losing player gets, by number of rounds already lost in a row.
LOSS_BONUS = (1400, 1900, 2400, 2900, 3400)
WIN_REWARD = 3250
MAX_MONEY = 16000

# Per-player thresholds for each kind of buy.
FULL_BUY_MONEY = 4700
HALF_BUY_MONEY = 3000
FORCE_BUY_MONEY = 1800
SAVE_CEILING = 3500  # above this, saving is not worth it

PISTOL_ROUNDS = (1, 13)  # first round of each half (MR12)
SIDES = ("T", "CT")


def loss_bonus(loss_streak: int) -> int:
    """Money each player gets if the team loses the round."""
    index = min(max(loss_streak, 0), len(LOSS_BONUS) - 1)
    return LOSS_BONUS[index]


def _validate(money, loss_streak, round_number, side):
    if side not in SIDES:
        raise ValueError("side must be 'T' or 'CT'")
    if not 0 <= money <= MAX_MONEY:
        raise ValueError(f"money must be between 0 and {MAX_MONEY}")
    if not 0 <= loss_streak <= 20:
        raise ValueError("loss_streak must be between 0 and 20")
    if not 1 <= round_number <= 60:
        raise ValueError("round_number must be between 1 and 60")


def advise(money: int, loss_streak: int, round_number: int, side: str) -> dict:
    """Recommend a buy for one player's money and return a small report."""
    money, loss_streak, round_number = int(money), int(loss_streak), int(round_number)
    side = str(side).upper()
    _validate(money, loss_streak, round_number, side)

    bonus = loss_bonus(loss_streak)
    if_win = min(money + WIN_REWARD, MAX_MONEY)
    if_lose = min(money + bonus, MAX_MONEY)
    full_gear = "rifle, armor, grenades" + (" and a defuse kit" if side == "CT" else "")

    if round_number in PISTOL_ROUNDS:
        buy = "pistol"
        title = "Pistol round"
        reason = "Everyone starts poor. Armor and a grenade, or a better pistol, usually beats saving."
    elif money >= FULL_BUY_MONEY:
        buy = "full"
        title = "Full buy"
        reason = f"You can afford {full_gear}."
    elif money < SAVE_CEILING and if_lose >= FULL_BUY_MONEY:
        buy = "eco"
        title = "Save this round"
        reason = (
            f"If you lose you will have ${if_lose:,}, enough for a full buy next round. "
            "Skip buying now."
        )
    elif money >= HALF_BUY_MONEY:
        buy = "half"
        title = "Half buy"
        reason = "Armor and a cheaper rifle or SMG, plus a couple of grenades."
    elif money >= FORCE_BUY_MONEY:
        buy = "force"
        title = "Force buy"
        reason = (
            f"Saving only gets you to ${if_lose:,} next round, still short of a full buy. "
            "Buy armor and an SMG or shotgun."
        )
    else:
        buy = "eco"
        title = "Eco round"
        reason = "Not enough for a useful buy. Save, or take a cheap pistol upgrade."

    return {
        "buy": buy,
        "title": title,
        "reason": reason,
        "side": side,
        "money": money,
        "loss_streak": loss_streak,
        "round": round_number,
        "loss_bonus": bonus,
        "if_win": if_win,
        "if_lose": if_lose,
        "team_money": money * 5,
        "thresholds": {
            "force": FORCE_BUY_MONEY,
            "half": HALF_BUY_MONEY,
            "full": FULL_BUY_MONEY,
        },
    }
