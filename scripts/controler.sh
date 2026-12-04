#!/usr/bin/env bash
# Contrôle de chaque skill par SkillSpector (analyse statique, sans LLM) : un rapport JSON par skill
# dans controle/<plugin>/<skill>.json, puis la synthèse CONTROLE.md. Reprend là où il s'est arrêté.
# Usage : scripts/controler.sh [nombre de processus, 8 par défaut]
set -u
cd "$(dirname "$0")/.."
mkdir -p controle
find plugins -mindepth 3 -maxdepth 3 -type d -path '*/skills/*' | sort | xargs -P "${1:-8}" -n 1 scripts/controler-un.sh
python3 scripts/synthese.py
