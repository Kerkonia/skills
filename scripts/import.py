#!/usr/bin/env python3
"""Rebuilds plugins/, templates/ and licenses/ from sources.json.

Usage: python3 scripts/import.py <folder of clones>
Each repository of sources.json must be cloned there as "owner_repo" (or the "clone" field), at the pinned commit.
The script checks the commit, copies the skill folders, writes each plugin.json, the marketplace
(.claude-plugin/marketplace.json), the licenses and INVENTORY.md. Skills listed in quarantine.json are left out.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MAX_SIZE = 1024 * 1024  # a larger file is not copied
MEDIA = {'.mp4', '.webm', '.mov', '.wav', '.mp3', '.ogg', '.flac', '.m4a', '.pdf', '.zip', '.blend'}  # sample media stay at the source
IGNORED = {'.git', 'node_modules', '__pycache__', '.DS_Store', '.venv', 'dist', 'build'}

DESCRIPTIONS = json.loads((HERE / 'scripts' / 'plugins.json').read_text())


def braces(pattern: str) -> list[str]:
    m = re.search(r'\{([^{}]*)\}', pattern)
    if not m:
        return [pattern]
    return [r for choice in m.group(1).split(',') for r in braces(pattern[:m.start()] + choice + pattern[m.end():])]


def front_matter(skill_md: Path) -> dict:
    text = skill_md.read_text(errors='ignore')
    if not text.startswith('---'):
        return {}
    end = text.find('\n---', 3)
    out = {}
    for line in (text[3:end] if end > 0 else '').splitlines():
        m = re.match(r'^\s*(name|category|license):\s*["\']?([^"\'\n]+)', line)
        if m:
            out.setdefault(m.group(1), m.group(2).strip())
    return out


def folders(root: Path, pattern: str):
    """(skill folder, value of {x}) for each match of the pattern."""
    x_index = next((i for i, seg in enumerate(pattern.split('/')) if '*' in seg or '{' in seg), None)
    for p in braces(pattern):
        for match in sorted(root.glob(p)):
            d = match.parent if match.name == 'SKILL.md' else match
            if (d / 'SKILL.md').is_file():
                yield d, (match.relative_to(root).parts[x_index] if x_index is not None else None)


def inside(path: Path, boundary: Path) -> bool:
    """True when the path, with every link resolved, stays in the source repository."""
    return path.resolve().is_relative_to(boundary)


def copy(src: Path, dst: Path, boundary: Path, ignore=()):
    """Copies a folder. `boundary` is the resolved root of the source repository: nothing outside it is read."""
    if dst.exists():
        shutil.rmtree(dst)
    if src.is_symlink() or not inside(src, boundary):
        print(f'  skipped, leaves the repository: {src}')
        return
    for f in src.rglob('*'):
        rel = f.relative_to(src).as_posix()
        # A link in a third-party repository could point at a file of this machine: links are never followed
        if f.is_symlink() or not inside(f, boundary):
            continue
        if any(part in IGNORED for part in f.relative_to(src).parts) or not f.is_file() or rel.startswith(tuple(ignore)):
            continue
        if f.suffix.lower() in MEDIA or f.stat().st_size > MAX_SIZE:
            continue
        target = dst / f.relative_to(src)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, target, follow_symlinks=False)


def main(clones: Path):
    sources = json.loads((HERE / 'sources.json').read_text())
    for d in ('plugins', 'templates', 'licenses'):
        shutil.rmtree(HERE / d, ignore_errors=True)
    plugins: dict[str, dict] = {}
    q = HERE / 'quarantine.json'
    quarantine = set(json.loads(q.read_text())) if q.exists() else set()

    def add(plugin, folder, source, root):
        name = source['id'] if folder == root else folder.name
        if f'{plugin}/{name}' in quarantine:
            return
        p = plugins.setdefault(plugin, {'skills': {}, 'sources': set(), 'licenses': set()})
        if name in p['skills']:
            print(f'  duplicate skipped: {plugin}/{name} (already taken from {p["skills"][name]})')
            return
        p['skills'][name] = source['id']
        p['sources'].add(source['id'])
        p['licenses'].add(source['license'])
        copy(folder, HERE / 'plugins' / plugin / 'skills' / name, root.resolve(), source.get('ignore', ()))

    for s in sources['sources']:
        root = clones / s.get('clone', s['repo'].split(' ')[0].replace('/', '_'))
        commit = subprocess.run(['git', '-C', root, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        if not commit.startswith(s.get('clone_commit', s['commit'])[:7]):
            sys.exit(f'{s["id"]}: clone is at {commit[:10]}, sources.json expects {s["commit"][:10]}')
        (HERE / 'licenses').mkdir(exist_ok=True)
        lic = root / s['license_file'] if 'license_file' in s else next(
            (f for f in sorted(root.iterdir()) if f.is_file() and re.match(r'(?i)licen[cs]e', f.name)), None)
        if 'declared_license' in s:
            (HERE / 'licenses' / f'{s["id"]}.txt').write_text(s['declared_license'] + '\n')
        elif lic is None or lic.is_symlink() or not inside(lic, root.resolve()):
            sys.exit(f'{s["id"]}: no license file found inside the repository')
        else:
            shutil.copy2(lic, HERE / 'licenses' / f'{s["id"]}.txt')
        excluded = set(s.get('exclude', []))
        n = 0
        if 'by_category' in s:
            bc = s['by_category']
            for d, _ in folders(root, bc['pattern']):
                if d.name not in excluded:
                    add(bc['prefix'] + front_matter(d / 'SKILL.md').get('category', 'misc'), d, s, root)
                    n += 1
        for plugin, patterns in s.get('plugins', {}).items():
            for pattern in patterns:
                for d, x in folders(root, pattern):
                    if d.name in excluded:
                        continue
                    prefix = plugin.split('{x}')[0]
                    # "adobe-{x}" with x = "adobe-analytics": do not double the prefix
                    add(x if '{x}' in plugin and x and prefix and x.startswith(prefix) else plugin.replace('{x}', x or ''), d, s, root)
                    n += 1
        print(f'{s["id"]}: {n} skills')

    for t in sources.get('templates', []):
        root = clones / t['repo'].replace('/', '_')
        target = HERE / 'templates' / t['id']
        for path in t['copy']:
            src = root / path
            if src.is_symlink() or not inside(src, root.resolve()):
                sys.exit(f'{t["id"]}: {path} leaves the repository')
            if src.is_dir():
                copy(src, target / path, root.resolve())
            elif src.is_file():
                target.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, target / path, follow_symlinks=False)
        print(f'template {t["id"]} copied')

    market = {
        'name': 'kerkonia',
        'owner': {'name': 'Kerkonia'},
        'metadata': {'description': 'Public skills of Kerkonia, grouped by theme: each project installs only the plugins it needs.'},
        'plugins': [],
    }
    lines = ['# Inventory', '', 'Written by `scripts/import.py`: do not edit by hand.', '',
             '| Plugin | Skills | Sources | Licenses |', '|---|---|---|---|']
    total = 0
    for name in sorted(plugins):
        p = plugins[name]
        desc = DESCRIPTIONS.get(name) or DESCRIPTIONS.get(re.sub(r'-.*', '-*', name), '').replace('{x}', name.split('-', 1)[-1])
        if not desc:
            sys.exit(f'No description in scripts/plugins.json for {name}')
        folder = HERE / 'plugins' / name / '.claude-plugin'
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'plugin.json').write_text(json.dumps({
            'name': name, 'version': '1.0.0', 'description': desc,
            'author': {'name': 'Kerkonia'}, 'license': ' AND '.join(sorted(p['licenses'])),
        }, ensure_ascii=False, indent=2) + '\n')
        market['plugins'].append({'name': name, 'source': f'./plugins/{name}', 'description': desc})
        total += len(p['skills'])
        lines.append(f'| `{name}` | {len(p["skills"])} | {", ".join(sorted(p["sources"]))} | {", ".join(sorted(p["licenses"]))} |')
    (HERE / '.claude-plugin').mkdir(exist_ok=True)
    (HERE / '.claude-plugin' / 'marketplace.json').write_text(json.dumps(market, ensure_ascii=False, indent=2) + '\n')
    lines += ['', f'**{total} skills** in **{len(plugins)} plugins**.', '']
    for name in sorted(plugins):
        lines += [f'## {name}', '', ', '.join(f'`{k}`' for k in sorted(plugins[name]['skills'])), '']
    (HERE / 'INVENTORY.md').write_text('\n'.join(lines))
    print(f'Total: {total} skills, {len(plugins)} plugins')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).resolve())
