---
name: git-push
description: Standardized commits linking Kaggle submission milestones with code diffs.
---

# Git Push

1. Verify `git status` and ensure `.gitignore` excludes `data/`, `submissions/releases/`, and large weights.
2. Commit with a descriptive conventional message referencing the submission or experiment ID (e.g., `feat(agent): baseline VLM policy (Sub #1)`).
3. Push only when requested by the user.
