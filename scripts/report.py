#!/usr/bin/env python3
"""Gathers the SkillSpector reports of reports/ into SCAN.md and writes quarantine.json."""
import collections
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REVIEWED = {k: v for k, v in json.loads((HERE / 'scripts' / 'reviewed.json').read_text()).items() if not k.startswith('_')}
flagged, per_plugin = [], collections.defaultdict(collections.Counter)
for f in sorted((HERE / 'reports').glob('*/*.json')):
    r = json.loads(f.read_text())
    plugin, skill = f.parent.name, f.stem
    severity = r.get('risk_assessment', {}).get('severity', '?')
    per_plugin[plugin][severity] += 1
    if severity in ('CRITICAL', 'HIGH'):
        top = sorted(r.get('issues', []), key=lambda i: -i.get('confidence', 0))[:2]
        flagged.append((plugin, skill, severity, [f"{i.get('severity')} {i.get('category')}: {i.get('pattern', '')[:140]} ({i.get('location', {}).get('file', '')})" for i in top]))
out = ['# Security scan', '',
       'Every skill goes through [SkillSpector](https://github.com/NVIDIA/skillspector) (NVIDIA, Apache 2.0), static analysis, no LLM: '
       '`scripts/scan.sh`, one JSON report per skill in `reports/`. A CRITICAL or HIGH finding does not mean "malicious": static analysis '
       'flags any script that runs a command, reads a file or calls the network. Findings read by hand are listed under "Reviewed and kept"; '
       'the others are in quarantine.', '', '| Plugin | Skills | CRITICAL | HIGH | MEDIUM | LOW / none |', '|---|---|---|---|---|---|']
for p in sorted(per_plugin):
    c = per_plugin[p]
    out.append(f"| `{p}` | {sum(c.values())} | {c['CRITICAL']} | {c['HIGH']} | {c['MEDIUM']} | {c['LOW'] + c['NONE'] + c['INFO'] + c['?']} |")
out += ['', f'**{sum(sum(c.values()) for c in per_plugin.values())} skills scanned.**', '']
quarantine = sorted(f'{p}/{k}' for p, k, _, _ in flagged if f'{p}/{k}' not in REVIEWED)
(HERE / 'quarantine.json').write_text(json.dumps(quarantine, ensure_ascii=False, indent=1) + '\n')
out += ['## Reviewed and kept', '', 'Flagged CRITICAL or HIGH, read by hand (`scripts/reviewed.json`):', '']
out += [f'- **{k}**: {v}' for k, v in REVIEWED.items()]
out += ['', '## In quarantine', '', f'{len(quarantine)} skills flagged CRITICAL or HIGH and not reviewed yet: they are **not** in the plugins '
        '(`quarantine.json`, read by `scripts/import.py`). To take one out: read it, then add it to `scripts/reviewed.json` with the reason.', '']
for plugin, skill, severity, top in flagged:
    if f'{plugin}/{skill}' not in REVIEWED:
        out.append(f'- **{plugin}/{skill}** ({severity})')
        out += [f'  - {t}' for t in top]
(HERE / 'SCAN.md').write_text('\n'.join(out) + '\n')
print(f'{len(flagged)} skills flagged, {len(quarantine)} in quarantine')
