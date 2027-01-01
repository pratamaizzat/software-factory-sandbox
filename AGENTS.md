# Repository Conventions

- Python 3 standard library only (zero third-party dependencies).
- Keep changes minimal, focused, and covered by `unittest` tests under `tests/`.
- Run `./.factory/check.sh --fast` during development and `./.factory/check.sh --full` before pushing.
- Never commit `.factory/runs/` artifacts.
