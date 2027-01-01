#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

mode="${1:---fast}"
if [[ $# -gt 1 ]]; then
  echo "Usage: $0 [--fast|--full]" >&2
  exit 2
fi

case "${mode}" in
  --fast|--full)
    ;;
  *)
    echo "Usage: $0 [--fast|--full]" >&2
    exit 2
    ;;
esac

echo "==> [py-compile]"
python3 -m py_compile src/app.py src/auth/tokens.py

if [[ "${mode}" == "--fast" ]]; then
  echo "==> [unit-tests]"
  python3 -m unittest discover -s tests -p "test_*.py"
  exit 0
fi

echo "==> [unit-tests-verbose]"
python3 -m unittest discover -s tests -p "test_*.py" -v

echo "==> [diff-check]"
BASE_REF="${FACTORY_BASE_REF:-origin/main}"
if ! git rev-parse --verify "${BASE_REF}" >/dev/null 2>&1; then
  BASE_REF="main"
fi
if git diff --quiet "${BASE_REF}...HEAD" -- 2>/dev/null; then
  echo "==> [diff-check] no diff against ${BASE_REF}; skipping"
else
  git diff --check "${BASE_REF}...HEAD" --
fi
