# Data Dictionary

Raw competition assets are stored in `data/` (gitignored) and include:
- `__init__.py`: Package initialization for the competition environment.
- `assets.sha256`: Integrity checksums for competition assets.
- `assets/<Genre>/<game-name>/web_build/dist/`: Web builds (HTML/JS/audio/images) for the 4 practice games (e.g., `assets/Action/asteroid-capitalist/web_build/dist/`).

*Note: Run `python scripts/kaggle_sync.py --download` to populate `data/` locally.*
