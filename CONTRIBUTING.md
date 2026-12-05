# Contributing

Thanks for helping with econ-iq!

1. Fork the repo and create a branch: `git checkout -b my-change`
2. Make your change. Keep the buy rules in `econ_iq/economy.py` and the page in `static/`.
3. Add or update a test in `tests/` for any rule you change.
4. Run the tests: `python -m unittest discover -s tests -v`
5. Open a pull request and describe what changed and why.

Bug reports and ideas go in issues. For a wrong buy recommendation, include your side, round, money and loss streak.
