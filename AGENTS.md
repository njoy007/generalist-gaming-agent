# Generalist Gaming Agent — Repository Guidelines

## Purpose
This repository houses our solution for the **Generalist Gaming Agent** Kaggle Research Code Competition (`generalist-gaming-agent`), hosted by GARC. The objective is to build a single **offline AI agent** capable of playing unfamiliar, real-time web/browser games (32 games across 10 genres: 4 practice games provided, 28 hidden) using only raw screen frames, a short game brief, and mouse/keyboard actions while the clock runs.

## Non-Negotiable Invariants
1. **Immutable Raw Sources**: Never modify files in `data/` or official competition assets.
2. **Offline & Generalist Constraint**: The submitted agent must run completely offline (no external API calls during evaluation) and must not hardcode game-specific logic for the 4 practice games that fails to generalize to the 28 hidden games.
3. **Scratch Script Containment**: Keep all one-off EDA, frame-capture tests, and scratch scripts in `ai_docs/scripts/`. Production utilities belong in `scripts/`.
4. **Explicit Submission Consent**: Never submit to Kaggle (`kaggle competitions submit` or kernel push for submission) without explicit user confirmation.

## Knowledge Index & Wiki
- **Master Briefing**: [`ai_docs/gist.md`](ai_docs/gist.md)
- **Wiki Index**: [`ai_docs/index.md`](ai_docs/index.md)
- **Activity Log**: [`ai_docs/log.md`](ai_docs/log.md)
- **Dated Research Reports**: `ai_docs/improvements/research_YYYY-MM-DD.md`
- **Decisions & Findings Ledger**: [`ai_docs/architecture/decisions_and_findings_ledger.md`](ai_docs/architecture/decisions_and_findings_ledger.md)

## Project Skills (`.agents/skills/`)
- `kaggle-sync`: Sync competition files, check submission/kernel status, and track scores.
- `pre-submission`: Pre-flight checklist verifying offline compliance, latency budgets, and schema/package integrity.
- `pack-and-validate`: Package agent artifacts into `submissions/releases/` with SHA256 checksums.
- `analyze-submission-logs`: Parse evaluation logs, frame-rate/latency traces, and game-by-game score deltas.
- `git-push`: Standardized commits linking submission milestones with code diffs.

## Directory Standards
- `data/`: Raw competition files and practice game assets (gitignored).
- `notebooks/`: Exploration and submission notebooks.
- `scripts/`: Reusable production utilities (`kaggle_sync.py`, `package_submission.py`).
- `submissions/`: `description.md` registry, `releases/` archives, and `logs/` evaluation traces.
- `ai_docs/`: Compounding LLM Wiki (`overview/`, `architecture/`, `improvements/`, `scripts/`).
