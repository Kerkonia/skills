#!/usr/bin/env python3
"""Rassemble les rapports SkillSpector de controle/ dans CONTROLE.md."""
import collections
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
REC = {'SAFE': 'sûr', 'SAFE_TO_INSTALL': 'sûr', 'REVIEW': 'à relire', 'REVIEW_BEFORE_INSTALL': 'à relire',
       'CAUTION': 'à relire', 'DO_NOT_INSTALL': 'à lire avant usage'}
lignes, alertes, par_plugin = [], [], collections.defaultdict(collections.Counter)
RELUS = {k: v for k, v in json.loads((ICI / 'scripts' / 'relus.json').read_text()).items() if not k.startswith('_')}
for f in sorted((ICI / 'controle').glob('*/*.json')):
    r = json.loads(f.read_text())
    ra = r.get('risk_assessment', {})
    plugin, skill = f.parent.name, f.stem
    sev = ra.get('severity', '?')
    par_plugin[plugin][sev] += 1
    if sev in ('CRITICAL', 'HIGH'):
        top = sorted(r.get('issues', []), key=lambda i: -i.get('confidence', 0))[:3]
        alertes.append((plugin, skill, sev, [f"{i.get('severity')} {i.get('category')} : {i.get('pattern', '')[:140]} ({i.get('location', {}).get('file', '')})" for i in top]))
echecs = (ICI / 'controle' / 'echecs.txt')
out = ['# Contrôle de sécurité', '',
       'Chaque skill est passé par [SkillSpector](https://github.com/NVIDIA/skillspector) (NVIDIA, Apache 2.0) en analyse statique, sans LLM : '
       '`scripts/controler.sh`, un rapport JSON par skill dans `controle/`. Un constat CRITICAL ou HIGH ne veut pas dire « malveillant » : '
       "l'analyse statique signale tout script qui lance une commande, lit un fichier ou appelle le réseau. Les constats relus à la main sont "
       'listés dans « Relus et gardés » ; les autres sont en quarantaine.', '', '| Plugin | Skills | CRITICAL | HIGH | MEDIUM | LOW / aucun |', '|---|---|---|---|---|---|']
for p in sorted(par_plugin):
    c = par_plugin[p]
    out.append(f"| `{p}` | {sum(c.values())} | {c['CRITICAL']} | {c['HIGH']} | {c['MEDIUM']} | {c['LOW'] + c['NONE'] + c['INFO'] + c['?']} |")
out += ['', f'**{sum(sum(c.values()) for c in par_plugin.values())} skills contrôlés.**', '']
manques = [l for l in (echecs.read_text().split() if echecs.exists() else []) if not (ICI / 'controle' / l.split('/')[1] / (l.split('/')[-1] + '.json')).exists()]
if manques:
    out += ['## Contrôle impossible', '', *[f'- `{l}`' for l in manques], '']
quarantaine = sorted(f'{p}/{k}' for p, k, _, _ in alertes if f'{p}/{k}' not in RELUS)
(ICI / 'quarantaine.json').write_text(json.dumps(quarantaine, ensure_ascii=False, indent=1) + '\n')
out += ['## Relus et gardés', '', 'Signalés CRITICAL ou HIGH, lus à la main (`scripts/relus.json`) :', '']
out += [f'- **{k}** : {v}' for k, v in RELUS.items()]
out += ['', '## En quarantaine', '', f'{len(quarantaine)} skills signalés CRITICAL ou HIGH et pas encore relus : ils ne sont **pas** dans les plugins '
        '(`quarantaine.json`, lu par `scripts/importer.py`). Pour en sortir un : le lire, puis l\'ajouter à `scripts/relus.json` avec la raison.', '']
for plugin, skill, sev, top in alertes:
    if f'{plugin}/{skill}' in RELUS:
        continue
    out.append(f'- **{plugin}/{skill}** ({sev})')
    out += [f'  - {t}' for t in top[:2]]
(ICI / 'CONTROLE.md').write_text('\n'.join(out) + '\n')
print(f'{len(alertes)} skills signalés, {len(quarantaine)} en quarantaine')
