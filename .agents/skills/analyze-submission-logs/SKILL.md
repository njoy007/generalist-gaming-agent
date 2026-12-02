---
name: analyze-submission-logs
description: Parse evaluation logs, frame-rate/latency traces, and game-by-game score deltas from submissions/logs/.
---

# Analyze Submission Logs

1. Inspect raw stdout/stderr and evaluation traces in `submissions/logs/`.
2. Extract per-game normalized scores (0 to 1), decision latency (ms/frame), and failure modes (timeouts, invalid actions, stuck states).
3. Summarize findings in `ai_docs/architecture/decisions_and_findings_ledger.md` and `ai_docs/log.md`.
