#!/usr/bin/env bash
# Contrôle d'un seul skill : scripts/controler-un.sh plugins/<plugin>/skills/<skill>
d="$1"; p=$(echo "$d" | cut -d/ -f2); s=$(basename "$d")
mkdir -p "controle/$p"
[ -s "controle/$p/$s.json" ] && exit 0
skillspector scan "$d" --no-llm --format json --output "controle/$p/$s.json" >/dev/null 2>&1
# SkillSpector sort en erreur quand il juge le risque élevé : seul un rapport absent est un échec
[ -s "controle/$p/$s.json" ] || echo "$d" >> controle/echecs.txt
