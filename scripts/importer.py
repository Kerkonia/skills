#!/usr/bin/env python3
"""Reconstruit plugins/, modeles/ et licences/ à partir de sources.json.

Usage : python3 scripts/importer.py <dossier des clones>
Chaque dépôt de sources.json doit y être cloné sous le nom « proprietaire_depot » (ou le champ « clone »),
au commit indiqué. Le script vérifie le commit, copie les dossiers de skills, écrit les plugin.json,
la place de marché (.claude-plugin/marketplace.json), les licences et INVENTAIRE.md.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
TAILLE_MAX = 1024 * 1024  # un fichier plus gros n'est pas copié
MEDIAS = {'.mp4', '.webm', '.mov', '.wav', '.mp3', '.ogg', '.flac', '.m4a', '.pdf', '.zip', '.blend'}  # médias d'exemple : rester chez la source
IGNORES = {'.git', 'node_modules', '__pycache__', '.DS_Store', '.venv', 'dist', 'build'}

DESCRIPTIONS = json.loads((ICI / 'scripts' / 'plugins.json').read_text())


def accolades(motif: str) -> list[str]:
    m = re.search(r'\{([^{}]*)\}', motif)
    if not m:
        return [motif]
    return [r for choix in m.group(1).split(',') for r in accolades(motif[:m.start()] + choix + motif[m.end():])]


def entete(skill_md: Path) -> dict:
    texte = skill_md.read_text(errors='ignore')
    if not texte.startswith('---'):
        return {}
    fin = texte.find('\n---', 3)
    bloc = texte[3:fin] if fin > 0 else ''
    out = {}
    for ligne in bloc.splitlines():
        m = re.match(r'^\s*(name|category|license):\s*["\']?([^"\'\n]+)', ligne)
        if m:
            out.setdefault(m.group(1), m.group(2).strip())
    return out


def dossiers(racine: Path, motif: str):
    """(dossier du skill, valeur de {x}) pour chaque correspondance du motif."""
    x_index = next((i for i, seg in enumerate(motif.split('/')) if '*' in seg or '{' in seg), None)
    for m in accolades(motif):
        for p in sorted(racine.glob(m)):
            d = p.parent if p.name == 'SKILL.md' else p
            if not (d / 'SKILL.md').is_file():
                continue
            x = p.relative_to(racine).parts[x_index] if x_index is not None else None
            yield d, x


def copier(src: Path, dst: Path, ignorer=()):
    if dst.exists():
        shutil.rmtree(dst)
    for f in src.rglob('*'):
        rel = f.relative_to(src).as_posix()
        if any(part in IGNORES for part in f.relative_to(src).parts) or not f.is_file() or rel.startswith(tuple(ignorer)):
            continue
        if f.suffix.lower() in MEDIAS or f.stat().st_size > TAILLE_MAX:
            continue
        cible = dst / f.relative_to(src)
        cible.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, cible)


def main(clones: Path):
    sources = json.loads((ICI / 'sources.json').read_text())
    for d in ('plugins', 'modeles', 'licences'):
        shutil.rmtree(ICI / d, ignore_errors=True)
    plugins: dict[str, dict] = {}
    q = ICI / 'quarantaine.json'
    quarantaine = set(json.loads(q.read_text())) if q.exists() else set()

    def ajouter(plugin, dossier, source, racine):
        nom = source['id'] if dossier == racine else dossier.name
        if f'{plugin}/{nom}' in quarantaine:
            return
        p = plugins.setdefault(plugin, {'skills': {}, 'sources': set(), 'licences': set()})
        if nom in p['skills']:
            print(f'  doublon ignoré : {plugin}/{nom} (déjà pris de {p["skills"][nom]})')
            return
        p['skills'][nom] = source['id']
        p['sources'].add(source['id'])
        p['licences'].add(source['licence'])
        copier(dossier, ICI / 'plugins' / plugin / 'skills' / nom, source.get('ignorer', ()))

    for s in sources['sources']:
        racine = clones / s.get('clone', s['depot'].split(' ')[0].replace('/', '_'))
        commit = subprocess.run(['git', '-C', racine, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        if not commit.startswith(s.get('commit_clone', s['commit'])[:7]):
            sys.exit(f'{s["id"]} : clone au commit {commit[:10]}, sources.json attend {s["commit"][:10]}')
        lic = racine / s['fichier_licence'] if 'fichier_licence' in s else next(
            (f for f in sorted(racine.iterdir()) if f.is_file() and re.match(r'(?i)licen[cs]e', f.name)), None)
        (ICI / 'licences').mkdir(exist_ok=True)
        if 'licence_declaree' in s:
            (ICI / 'licences' / f'{s["id"]}.txt').write_text(s['licence_declaree'] + '\n')
        elif lic is None:
            sys.exit(f'{s["id"]} : aucun fichier de licence trouvé')
        else:
            shutil.copy2(lic, ICI / 'licences' / f'{s["id"]}.txt')
        exclus = set(s.get('exclure', []))
        n = 0
        if 'par_categorie' in s:
            pc = s['par_categorie']
            for d, _ in dossiers(racine, pc['motif']):
                if d.name in exclus:
                    continue
                cat = entete(d / 'SKILL.md').get('category', 'divers')
                ajouter(pc['prefixe'] + cat, d, s, racine)
                n += 1
        for plugin, motifs in s.get('plugins', {}).items():
            for motif in motifs:
                for d, x in dossiers(racine, motif):
                    if d.name in exclus:
                        continue
                    prefixe = plugin.split('{x}')[0]
                    # « adobe-{x} » avec x = « adobe-analytics » : ne pas doubler le préfixe
                    ajouter(x if '{x}' in plugin and x and prefixe and x.startswith(prefixe) else plugin.replace('{x}', x or ''), d, s, racine)
                    n += 1
        print(f'{s["id"]} : {n} skills')

    for m in sources.get('modeles', []):
        racine = clones / m['depot'].replace('/', '_')
        cible = ICI / 'modeles' / m['id']
        for chemin in m['copier']:
            src = racine / chemin
            if src.is_dir():
                copier(src, cible / chemin)
            elif src.is_file():
                cible.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, cible / chemin)
        print(f'modèle {m["id"]} copié')

    marche = {
        'name': 'kerkonia',
        'owner': {'name': 'Kerkonia'},
        'metadata': {'description': 'Skills publics de Kerkonia, regroupés par thème : chaque projet installe les seuls plugins dont il a besoin.'},
        'plugins': [],
    }
    lignes = ['# Inventaire', '', 'Généré par `scripts/importer.py` : ne pas modifier à la main.', '',
              '| Plugin | Skills | Sources | Licences |', '|---|---|---|---|']
    total = 0
    for nom in sorted(plugins):
        p = plugins[nom]
        desc = DESCRIPTIONS.get(nom) or DESCRIPTIONS.get(re.sub(r'-.*', '-*', nom), '').replace('{x}', nom.split('-', 1)[-1])
        if not desc:
            sys.exit(f'Description manquante dans scripts/plugins.json pour {nom}')
        dossier = ICI / 'plugins' / nom / '.claude-plugin'
        dossier.mkdir(parents=True, exist_ok=True)
        (dossier / 'plugin.json').write_text(json.dumps({
            'name': nom, 'version': '1.0.0', 'description': desc,
            'author': {'name': 'Kerkonia'}, 'license': ' AND '.join(sorted(p['licences'])),
        }, ensure_ascii=False, indent=2) + '\n')
        marche['plugins'].append({'name': nom, 'source': f'./plugins/{nom}', 'description': desc})
        total += len(p['skills'])
        lignes.append(f'| `{nom}` | {len(p["skills"])} | {", ".join(sorted(p["sources"]))} | {", ".join(sorted(p["licences"]))} |')
    (ICI / '.claude-plugin').mkdir(exist_ok=True)
    (ICI / '.claude-plugin' / 'marketplace.json').write_text(json.dumps(marche, ensure_ascii=False, indent=2) + '\n')
    lignes += ['', f'**{total} skills** dans **{len(plugins)} plugins**.', '']
    for nom in sorted(plugins):
        lignes += [f'## {nom}', '', ', '.join(f'`{k}`' for k in sorted(plugins[nom]['skills'])), '']
    (ICI / 'INVENTAIRE.md').write_text('\n'.join(lignes))
    print(f'Total : {total} skills, {len(plugins)} plugins')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).resolve())
