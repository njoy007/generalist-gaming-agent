# Project Gist: Generalist Gaming Agent

**Last Synchronized**: 2026-12-02
**Competition**: `generalist-gaming-agent` (Kaggle Research Code Competition, \$50,000 USD)
**Repository**: `generalist-gaming-agent` (all paths repository-relative)

## Executive Summary
Build a single **offline AI agent** capable of playing 32 unfamiliar, real-time browser games across 10 genres (4 practice games provided, 28 hidden) using raw screen frames, a short game brief, and mouse/keyboard inputs while the game clock runs. Each game is scored `0` to `1` relative to a human baseline.

## Architecture & Validation
- **Observation**: Raw screen frames + initial game brief (goals & controls).
- **Action Space**: Real-time mouse movement/clicks and keyboard presses/holds.
- **Validation**: Local evaluation harness on the 4 practice games measuring normalized progress score and per-frame decision latency.

## Current State & Roadmap
- **Completed**: Repository scaffolded with governance rules, project skills, compounding wiki, and sync/packaging utilities.
- **Next**:
  1. Download competition assets (`python scripts/kaggle_sync.py --download`).
  2. Inspect the 4 practice games and evaluation harness in `data/`.
  3. Build a fast baseline agent and benchmark latency/scores locally.
