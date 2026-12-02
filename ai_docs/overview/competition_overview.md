# Competition Overview: Generalist Gaming Agent

- **Competition**: [Generalist Gaming Agent](https://www.kaggle.com/competitions/generalist-gaming-agent)
- **Host**: GARC (Generalist Agent Research Collective)
- **Category**: Research Code Competition (Offline AI Agent)
- **Deadline**: 2027-03-01 23:59:00 UTC
- **Prize Pool**: \$50,000 USD

## Problem Formulation
Build a single **offline AI agent** capable of playing unfamiliar, real-time web/browser games that the agent has never seen before.
- **Total Games**: 32 browser games spanning 10 genres (platformers, shooters, puzzles, racing, action, etc.).
- **Split**: 4 practice games provided locally; 28 hidden games evaluated on Kaggle.
- **Observation & Action Space**: Raw screen frames + a short text brief detailing goals and controls; mouse and keyboard inputs emitted in real time while the game clock runs.

## Evaluation Metric
Each game is scored from `0` to `1` based on progress (e.g., points, money, levels reached), where `0` represents no progress and `1` matches a human baseline (capped at `1`).
