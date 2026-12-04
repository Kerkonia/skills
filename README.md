# Kerkonia Skills

English · [Français](README.fr.md)

Public skills for Claude Code, by Kerkonia: more than 1,700 skills taken from open repositories (licenses kept), security-scanned, and sorted into plugins by theme. **A project installs only the plugins it needs.** Each installed skill adds its description to the context of every session, so installing everything would cost tokens and blur the choice of skills.

- What each plugin holds: [INVENTORY.md](INVENTORY.md)
- Where each skill comes from, and why it was taken or not: [CATALOG.md](CATALOG.md)
- Security scan of every skill: [SCAN.md](SCAN.md)

## Install

In Claude Code, once:

```
/plugin marketplace add Kerkonia/skills
```

Then, in each project, the plugins you need:

```
/plugin install symfony@kerkonia
/plugin install method@kerkonia
```

For a team, declare the marketplace and the plugins in the `.claude/settings.json` of the project (committed):

```json
{
  "extraKnownMarketplaces": { "kerkonia": { "source": { "source": "github", "repo": "Kerkonia/skills" } } },
  "enabledPlugins": { "symfony@kerkonia": true, "method@kerkonia": true }
}
```

Call a skill with `/<plugin>:<skill>` (for example `/symfony:doctrine-migrations`), or let Claude pick it from its description.

## Which plugins for which project

| Project | Plugins |
|---|---|
| Symfony | `symfony`, `php`, `method`, `interface` |
| React, Vue or any web app | `interface`, `method`, `writing` |
| Docs in English, README files | `writing` (ste80-humanizer, diagram-design) |
| Video, tutorials, social media | `video`, `blender`, `company-marketing` |
| Business assistant, deliverables | `work-sales`, `work-data`, `work-legal`, `work-marketing`, `work-operations` |
| Starting a company or a product | `company-*` (executive, finance, product, revenue…), `work-small-business` |
| One tool (Stripe, Kubernetes, n8n…) | the `tools-*` plugin of its category |
| A game | copy `templates/game-studios/` to the root of the project |

## The plugins

| Plugins | Skills | From |
|---|---|---|
| `method` | development method: plans, debugging, verification, reviews | obra/superpowers |
| `symfony`, `php` | Symfony, Doctrine, API Platform, Messenger, tests; everyday PHP | superpowers-symfony, efficience-it |
| `writing` | diagrams, Simplified Technical English, book to skill | diagram-design, ste80-humanizer, book-to-skill |
| `interface` | animation, layout, colour, type, accessibility, isometric figures | Emil Kowalski, Jakub Krehel, anatomy |
| `video`, `blender` | video editing by conversation, Blender from the command line | editonny, blender-skills |
| `reverse-engineering`, `learning` | how an app works; learning step by step | leanrea, learnharness (AGPL) |
| `work-*` (14) | sales, marketing, legal, HR, finance, data, operations, product… | anthropics/knowledge-work-plugins |
| `company-*` (18) | a company in 16 departments and 2 sectors | headcount |
| `adobe-*` (11) | official Adobe skills | adobe/skills |
| `tools-*` (10) | 1,100 tool skills by category | TerminalSkills |

## Security

Every skill is scanned with [SkillSpector](https://github.com/NVIDIA/skillspector) (static analysis). A skill flagged CRITICAL or HIGH is read by hand before it is kept, and the reason is written in `scripts/reviewed.json`. A flagged skill that nobody has read yet stays in quarantine: it is listed in [SCAN.md](SCAN.md) and is **not** in the plugins. A scan is not a guarantee. Read a skill before you give it access to something that matters.

## Update

Skills are not edited here: they come from their own repository, at a commit pinned in `sources.json`.

1. Clone each repository of `sources.json` into one folder (`owner_repo`), at the commit you want.
2. Change the commit in `sources.json`.
3. `python3 scripts/import.py <folder of clones>` copies the skills again and rewrites each `plugin.json`, the marketplace and `INVENTORY.md`.
4. `scripts/scan.sh` scans every skill, then writes `SCAN.md` and `quarantine.json`. Read every new CRITICAL or HIGH finding before you publish.

To add a source: one entry in `sources.json` (repository, commit, license, plugins), a description in `scripts/plugins.json` for each new plugin, and a line in `CATALOG.md`. Only licenses that allow copying are taken (MIT, Apache 2.0, AGPL in a plugin of its own). A repository with no license is only referenced.

## Licenses

Each skill keeps the license of its own repository. The text is in `licenses/<source>.txt`, and the `license` field of each `plugin.json` names it. The scripts of this repository (`scripts/`) are under the MIT license.
