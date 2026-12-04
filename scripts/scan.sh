#!/usr/bin/env bash
# Scans every skill with SkillSpector (static analysis, no LLM): one JSON report per skill in
# reports/<plugin>/<skill>.json, then SCAN.md and quarantine.json. Picks up where it stopped.
# To scan quarantined skills too, empty quarantine.json and run scripts/import.py first.
# Usage: scripts/scan.sh [number of processes, 8 by default]
set -u
cd "$(dirname "$0")/.."
mkdir -p reports
find plugins -mindepth 3 -maxdepth 3 -type d -path '*/skills/*' | sort | xargs -P "${1:-8}" -n 1 scripts/scan-one.sh
python3 scripts/report.py
