#!/usr/bin/env bash
# Scans one skill: scripts/scan-one.sh plugins/<plugin>/skills/<skill>
d="$1"; p=$(echo "$d" | cut -d/ -f2); s=$(basename "$d")
mkdir -p "reports/$p"
[ -s "reports/$p/$s.json" ] && exit 0
skillspector scan "$d" --no-llm --format json --output "reports/$p/$s.json" >/dev/null 2>&1
# SkillSpector exits with an error when it rates the risk high: only a missing report is a failure
[ -s "reports/$p/$s.json" ] || echo "$d" >> reports/failed.txt
