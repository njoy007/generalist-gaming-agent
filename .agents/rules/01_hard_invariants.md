# Hard Invariants

1. **Immutable Raw Data**:
   - `data/` is strictly read-only. Never edit, overwrite, or delete downloaded competition assets.
2. **Offline Execution & Generalization**:
   - No internet access is available during Kaggle evaluation. All model weights, dependencies, and assets must be bundled or available offline.
   - Avoid overfitting to the 4 practice games. All perception, planning, and control modules must generalize across unseen genres and mechanics.
3. **Scratch Script Containment**:
   - One-off scripts, EDA, and quick experiments must live in `ai_docs/scripts/`.
   - Do not clutter the repository root with temporary `.py` or `.ipynb` files.
4. **Submission Consent**:
   - Always run `.agents/skills/pre-submission/SKILL.md` before any submission.
   - Require explicit user confirmation before executing a live Kaggle submission.
