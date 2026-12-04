# Catalogue des dépôts examinés

Tous les dépôts tiers proposés par Ali depuis le 30 octobre 2026, relevés dans les sessions Claude Code. Pour chacun :
ce qu'il fait, sa licence, et ce qu'on en a fait. « Repris » = copié dans un plugin de ce dépôt (version figée dans
`sources.json`, licence dans `licences/`). « Référencé » = utile, mais on l'installe ou on le lit chez son auteur.

## Repris dans les plugins

| Dépôt | Ce qu'il fait | Licence | Où | Pour |
|---|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | Méthode de développement : remue-méninges, plans, exécution, débogage, vérification, relecture | MIT | `methode` | tous les projets |
| [dev-toolings/superpowers-symfony](https://github.com/dev-toolings/superpowers-symfony) | 44 skills Symfony, Doctrine, API Platform, Messenger, tests, architecture | MIT | `symfony` (41, trois doublons de `methode` écartés) | OrpiHub, Pepprio, Pignelle |
| [efficience-it/claude-skills-php](https://github.com/efficience-it/claude-skills-php) | 22 skills PHP et Symfony en français : revue, tests, PHPStan, CRUD, DTO, Messenger, API Platform, montée de version | MIT (déclarée dans le README, pas de fichier LICENSE) | `php` | OrpiHub, Pepprio, Pignelle |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 54 types de schémas en HTML et SVG, à la charte d'un site | MIT | `redaction` | docs, livrables |
| [Dodaios/ste80-humanizer](https://github.com/Dodaios/ste80-humanizer) | Anglais technique simplifié (ASD-STE100 à 80 %), sans tics d'IA | MIT | `redaction` | nervure, docs en anglais |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | Transforme un livre ou une doc en skill | MIT | `redaction` | tous. Attention : une copie malveillante circule sous un autre compte (Leutenegger/book-to-skill) |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | Blender en ligne de commande | MIT | `blender` | 3D, vidéo |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | Figures isométriques explicatives en SVG | MIT | `interface` | docs, sites |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) (copie d'OpenBot) | Animation et finition d'interface | MIT | `interface` | nervure, Pepprio, Pignelle |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) (copie d'OpenBot) | Accessibilité, couleurs, typographie, mise en page, relecture d'écran | MIT | `interface` | idem |
| [soumatheusgomes/editonny](https://github.com/soumatheusgomes/editonny) | Montage vidéo local par la conversation (FFmpeg, sous-titres, recadrage) | MIT | `video` (sans la bibliothèque de clips, que l'installateur va chercher) | vidéos Pepprio, Pignelle, tutoriels |
| [aicodeking/leanrea](https://github.com/aicodeking/leanrea) | Rétro-ingénierie d'une appli ou d'une API en un seul skill | MIT | `retro-ingenierie` | audits, intégrations |
| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | Apprendre pas à pas : mesure, plan, leçons, exercices | **AGPL-3.0** | `apprentissage` (plugin à part à cause de la licence) | formation |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Skills métier d'Anthropic : ventes, marketing, juridique, RH, finance, données, opérations… | Apache 2.0 | `metier-*` (14 plugins, 172 skills ; partenaires et biologie écartés) | OrpiHub (Ariane), Pepprio, Pignelle |
| [cbrock84/headcount](https://github.com/cbrock84/headcount) | Une entreprise en 16 services et 2 secteurs | MIT | `entreprise-*` (18 plugins, 173 skills) | Pepprio, Pignelle |
| [adobe/skills](https://github.com/adobe/skills) | Skills officiels Adobe (AEM, Analytics, Commerce, Creative Cloud, Workfront…) | Apache 2.0 | `adobe-*` (11 plugins) | seulement si un projet utilise Adobe |
| [TerminalSkills/skills](https://github.com/TerminalSkills/skills) | 1 146 skills d'outils (développement, données, DevOps, contenu…) | Apache 2.0 | `outils-*` (10 plugins par catégorie) | à la carte |

## Modèles de projet

| Dépôt | Ce qu'il fait | Licence | Où |
|---|---|---|---|
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | Un studio de jeu complet (78 skills, agents, règles, crochets) : décrire un jeu, obtenir un prototype jouable | MIT | `modeles/game-studios` : à copier à la racine d'un projet de jeu, ses skills dépendent de sa structure |

## Référencés (à installer ou lire chez l'auteur)

| Dépôt | Ce qu'il fait | Licence | Pourquoi pas copié |
|---|---|---|---|
| [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | Équivalent libre de NotebookLM : carnets, sources, notes, discussion, podcasts | MIT | C'est une application, pas un skill. Ses idées servent aux carnets d'Ariane (OrpiHub) |
| [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot) | Espace de travail d'agents d'IA pour l'entreprise, auto-hébergé | MIT | Application. Ses skills d'interface sont repris (Emil, Jakub) |
| [thesysdev/openui](https://github.com/thesysdev/openui) | Interfaces générées par le modèle, langage OpenUI Lang en flux | MIT | Bibliothèque. Piste pour les cartes d'Ariane |
| [BunsDev/perplexica-search-engine-ai](https://github.com/BunsDev/perplexica-search-engine-ai) | Moteur de recherche à réponses, sur SearXNG | MIT | Application. OrpiHub a déjà `web_search` sur SearXNG |
| [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) | Interface de discussion multi-modèles auto-hébergée | MIT | Application. Ses skills `codebase-design` sont déjà dans OrpiHub (mattpocock) |
| [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | Montage vidéo libre dans le navigateur | MIT | Application. Piste pour un éditeur vidéo du studio |
| [D3voz/openjutsu](https://github.com/D3voz/openjutsu) | Remplacer un personnage ou un objet dans une vidéo | MIT | Application, et risque d'hypertrucage : pas pour les projets |
| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | Agent de navigation rapide (intégré depuis à Browser Use) | MIT | Expérience terminée, voir browser-use |
| [morluto/rea](https://github.com/morluto/rea) | Rétro-ingénierie par serveur MCP (207 outils) | MIT | Lourd. Sa version légère, leanrea, est reprise |
| [microsoft/skill-recorder](https://github.com/microsoft/skill-recorder) | Enregistrer une tâche à l'écran et en faire un skill | MIT | Application de bureau, dépend de GitHub Copilot CLI |
| [storytold/craft-anything](https://github.com/storytold/craft-anything) | Étudier un site, une appli ou un jeu et en construire sa version | Apache 2.0 | Application en Rust, sans skill |
| [cporter202/agentic-ai-apis](https://github.com/cporter202/agentic-ai-apis) | Liste d'API d'agents et de modèles | aucune | Liste à lire |
| [cporter202/scraping-apis-for-devs](https://github.com/cporter202/scraping-apis-for-devs) | 2 622 API de collecte de données | aucune | Liste à lire |
| [KalyanKS-NLP/llm-engineer-toolkit](https://github.com/KalyanKS-NLP/llm-engineer-toolkit) | Liste de bibliothèques pour les LLM | — | Liste à lire |
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | Cours d'ingénierie de l'IA | — | Cours à lire |
| [Arindam200/awesome-ai-apps](https://github.com/Arindam200/awesome-ai-apps) | Exemples d'applications d'IA | — | Exemples à lire |
| [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | Vidéos faites avec Claude Opus 5.5 | — | Liste à regarder |
| [stablyai/orca](https://github.com/stablyai/orca) | Outil lié à un produit (Stably) | — | Pas de skill réutilisable |
| [google-gemini/demolab](https://github.com/google-gemini/demolab) | Démonstrations Gemini | — | Lié à Gemini |
| [neilsonnn/image-blaster](https://github.com/neilsonnn/image-blaster) | Génération d'images en masse | — | Lié à un service tiers |
| [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) | Économie de jetons | — | Lié à un outil Microsoft |
| [cathrynlavery/cli-printing-press](https://github.com/cathrynlavery/cli-printing-press) | Outil en ligne de commande, très jeune (4 étoiles) | — | À revoir quand il aura mûri |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Courts métrages en code, dans des styles (aquarelle, ukiyo-e…) | MIT pour le code, autres licences pour les styles | Installé comme plugin à part ; licences mêlées, voir son `REUSE.toml` |
| [l0ng-ai/openidea](https://github.com/l0ng-ai/openidea) | Atelier d'idées par IA | — | Étudié pour une version web, sans skill |
| [DhvanilPatel/swarm-cursors](https://github.com/DhvanilPatel/swarm-cursors) | Plusieurs curseurs d'agents à l'écran | — | Curiosité |
| [martinmunozhr/pixel-agents](https://github.com/martinmunozhr/pixel-agents), [waynedev9598/PixelHQ-bridge](https://github.com/waynedev9598/PixelHQ-bridge) | Agents affichés en pixel art | — | Curiosité |
| [fangpenlin/avataaars-generator](https://github.com/fangpenlin/avataaars-generator) | Générateur d'avatars | MIT | Utilisé comme source d'inspiration |
| [cyberpandino/cluster](https://github.com/cyberpandino/cluster) | Grappe de serveurs | — | Étudié pour c4-cactus |
| [ccmbenchmark/ting](https://github.com/ccmbenchmark/ting), [caddyserver/caddy](https://github.com/caddyserver/caddy), [api-platform/core](https://github.com/api-platform/core), [symfony/ai](https://github.com/symfony/ai) | Projets auxquels Ali contribue (PR) | — | Contributions, pas des skills |

## Écartés

| Dépôt | Raison |
|---|---|
| [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) | Remplacement de visage en direct (hypertrucage) : risque d'usurpation, aucun usage légitime dans les projets |
