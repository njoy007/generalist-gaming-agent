# Compounding LLM Wiki Architecture

This repository uses a 3-layer compounding knowledge architecture:
- **Layer 1 (Immutable Raw Sources)**: `data/`, official competition rules, and practice game assets. Never modified.
- **Layer 2 (Compounding Markdown Wiki)**: `ai_docs/overview/`, `ai_docs/architecture/`, `ai_docs/improvements/`, `ai_docs/gist.md`, `ai_docs/index.md`, and `ai_docs/log.md`. Updated after every experiment, research report, or submission.
- **Layer 3 (System Schema)**: `AGENTS.md` and `.agents/rules/` governing agent behavior and invariants.
