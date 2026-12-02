---
name: pre-submission
description: Quality gatekeeper verifying offline compliance, latency budgets, practice-game smoke tests, and git status before submitting.
---

# Pre-Submission Checklist

Before any live Kaggle submission:
1. **Offline Compliance**: Confirm zero external network/API calls in agent code.
2. **Latency & Memory**: Verify inference fits within real-time decision budgets and Kaggle GPU/CPU RAM limits.
3. **Practice Game Smoke Test**: Run the agent on the 4 practice games and confirm clean startup, valid mouse/keyboard actions, and no crashes/hangs.
4. **Git Hygiene**: Check `git status` to ensure no uncommitted scratch files or large binaries are staged.
5. **Explicit Consent**: Ask the user for explicit confirmation before pushing or submitting.
