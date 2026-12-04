# Skills Kerkonia

Les skills publics de Kerkonia, pour Claude Code : plus de 1 700 skills contrôlés repris de dépôts libres (licences conservées), rangés en
plugins par thème. **Un projet installe seulement les plugins dont il a besoin** : chaque skill installé ajoute sa
description au contexte de chaque session, donc tout installer coûterait cher et brouillerait le choix des skills.

- Ce que contient chaque plugin : [INVENTAIRE.md](INVENTAIRE.md)
- D'où vient chaque skill et pourquoi il a été pris (ou non) : [CATALOGUE.md](CATALOGUE.md)
- Contrôle de sécurité de chaque skill : [CONTROLE.md](CONTROLE.md)

## Installer

Dans Claude Code, une fois :

```
/plugin marketplace add Kerkonia/skills
```

Puis, dans chaque projet, les plugins utiles :

```
/plugin install symfony@kerkonia
/plugin install methode@kerkonia
```

Pour l'équipe, déclarer la place de marché et les plugins dans le `.claude/settings.json` du projet (versionné) :

```json
{
  "extraKnownMarketplaces": { "kerkonia": { "source": { "source": "github", "repo": "Kerkonia/skills" } } },
  "enabledPlugins": { "symfony@kerkonia": true, "methode@kerkonia": true }
}
```

Un skill s'appelle ensuite `/<plugin>:<skill>` (par exemple `/symfony:doctrine-migrations`), ou Claude le choisit seul d'après sa description.

## Quels plugins pour quel projet

| Projet | Plugins conseillés |
|---|---|
| Symfony (OrpiHub, Pepprio, Pignelle) | `symfony`, `php`, `methode`, `interface` |
| Site ou appli React, Vue, nervure | `interface`, `methode`, `redaction` |
| Docs en anglais, README | `redaction` (ste80-humanizer, diagram-design) |
| Vidéo, tutoriels, réseaux sociaux | `video`, `blender`, `entreprise-marketing` |
| Assistant métier, livrables | `metier-sales`, `metier-data`, `metier-legal`, `metier-marketing`, `metier-operations` |
| Créer une entreprise, un produit | `entreprise-*` (direction, finance, produit, ventes…), `metier-small-business` |
| Un outil précis (Stripe, Kubernetes, n8n…) | le plugin `outils-*` de sa catégorie |
| Un jeu | copier `modeles/game-studios/` à la racine du projet |

## Mettre à jour

Les skills ne se modifient pas ici : ils viennent de leur dépôt d'origine, à un commit figé dans `sources.json`.

1. Cloner chaque dépôt de `sources.json` dans un même dossier (`proprietaire_depot`), au commit voulu.
2. Changer le commit dans `sources.json`.
3. `python3 scripts/importer.py <dossier des clones>` : recopie les skills, réécrit les `plugin.json`, la place de marché et `INVENTAIRE.md`.
4. `scripts/controler.sh` : contrôle SkillSpector de chaque skill, puis `CONTROLE.md`. Relire tout nouveau constat CRITICAL ou HIGH avant de publier.

Ajouter une source : une entrée dans `sources.json` (dépôt, commit, licence, plugins), une description en français dans
`scripts/plugins.json` pour chaque nouveau plugin, une ligne dans `CATALOGUE.md`. Seules les licences qui permettent la
copie sont reprises (MIT, Apache 2.0, AGPL dans un plugin à part). Un dépôt sans licence est seulement référencé.

## Licences

Chaque skill garde la licence de son dépôt d'origine ; le texte est dans `licences/<source>.txt` et le champ `license`
du `plugin.json` les cite. Les scripts de ce dépôt (`scripts/`) sont sous licence MIT.
