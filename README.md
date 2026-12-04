# The Hope Tax — Quantifying Dallas Cowboys Fan Misery Since 2000

A data-driven web app measuring Cowboys fan suffering, 2000–2025.

**The metric:** the Hope Tax = regular-season wins paid per playoff win.
Dallas: 224 wins, 4 playoff wins, 0 conference-final appearances in 26 seasons
→ a Hope Tax of 56.0, and the winningest team that never arrives.

## Run
Open `index.html` in any browser. No build step, no dependencies.

## Recompute the data
`python3 compute2.py` regenerates `data.json` from `games.csv`;
`python3 build_app.py` rebuilds `index.html` with the data embedded.

## Data source
nflverse/nfldata `games.csv` (7,017 games, seasons 2000–2025):
https://github.com/nflverse/nfldata

## License
MIT
