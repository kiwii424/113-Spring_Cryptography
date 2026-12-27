#!/usr/bin/env bash
# Rerun the offline quiz programs and regenerate the README figures.
# Quiz2 is not included: Problem2 downloads a password list, Problem3 runs for about 45 minutes.
set -euo pipefail
cd "$(dirname "$0")"
(cd Quiz1/Problem1 && python3 main.py)
(cd Quiz3/problem1 && python3 main.py)
(cd Quiz3/problem2 && python3 main.py)
(cd Quiz3/problem3 && python3 main.py)
python3 docs/make_figures.py
