# econ-iq

[![CI](https://github.com/YOUR-USERNAME/econ-iq/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR-USERNAME/econ-iq/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**A small CS2 round economy advisor.** Enter your side, round, money and loss streak, and econ-iq tells you whether to full buy, half buy, force or save, and what your money looks like next round.

<!-- Add a screenshot: save it as docs/screenshot.png and uncomment the line below -->
<!-- ![econ-iq screenshot](docs/screenshot.png) -->

## Features

- Recommends **pistol / full / half / force / eco** from your money and loss streak
- Shows the **loss bonus** and your money next round if you win or lose
- Money meter with the force, half and full buy thresholds
- Page recolors for **T** (gold) and **CT** (blue)
- No dependencies: Python standard library plus plain HTML, CSS and JavaScript

## Quick start

You need Python 3.9 or newer.

```bash
git clone https://github.com/YOUR-USERNAME/econ-iq.git
cd econ-iq
python app.py
```

Your browser opens at <http://127.0.0.1:8000>. Press `Ctrl+C` in the terminal to stop.

Options:

```bash
python app.py --port 9000        # use another port
python app.py --no-browser       # do not open a tab
```

### Run it from VS Code

1. Open the `econ-iq` folder in VS Code and install the recommended Python extension.
2. Press `F5` (**Run econ-iq**) to start the server with the debugger.
3. To run the tests: `Ctrl+Shift+P`, then **Tasks: Run Test Task**.

## How it works

```
 browser (static/index.html + app.js)
        │  GET /api/advice?side=T&money=3200&round=6&streak=1
        ▼
 app.py  ──►  econ_iq/economy.py  ──►  JSON answer
```

| Rule | Value |
| --- | --- |
| Loss bonus (per player) | $1,400, $1,900, $2,400, $2,900, then $3,400 |
| Round win | $3,250 |
| Max money | $16,000 |
| Full buy | $4,700 or more |
| Half buy | $3,000 or more |
| Force buy | $1,800 or more |
| Pistol rounds | 1 and 13 |

If you are below $3,500 and a loss would still put you at a full buy next round, econ-iq tells you to save.

These are **rules of thumb**. Kill rewards, bomb plant bonuses and balance patches are not modelled, so double-check against the current game.

## Project structure

```
econ-iq/
├── app.py                 # entry point: web server + JSON API
├── econ_iq/
│   └── economy.py         # the buy rules (pure Python, easy to test)
├── static/
│   ├── index.html         # page
│   ├── style.css
│   └── app.js
├── tests/
│   └── test_economy.py
├── .github/               # CI, issue and pull request templates
├── .vscode/               # run and test settings
└── LICENSE
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Roadmap

- [ ] Model kill rewards and the T-side bomb plant bonus
- [ ] Per-player money for the whole team
- [ ] Overtime rules
- [ ] Load a real match from a demo file and review each round's buy

## Contributing

Ideas and bug reports are welcome in [Issues](../../issues). See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

[MIT](LICENSE) © 2026 Syahibra

econ-iq is not affiliated with or endorsed by Valve Corporation. Counter-Strike is a trademark of Valve Corporation.
