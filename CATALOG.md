# Catalog of reviewed repositories

Every third-party repository reviewed for this collection: what it does, its license, and what was done with it. "Taken" means copied into a plugin of this repository (version pinned in `sources.json`, license in `licenses/`). "Referenced" means useful, but installed or read at its author's.

## Taken into the plugins

| Repository | What it does | License | Where |
|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | Development method: brainstorming, plans, execution, debugging, verification, review | MIT | `method` |
| [dev-toolings/superpowers-symfony](https://github.com/dev-toolings/superpowers-symfony) | 44 skills for Symfony, Doctrine, API Platform, Messenger, tests, architecture | MIT | `symfony` (41; three duplicates of `method` left out) |
| [efficience-it/claude-skills-php](https://github.com/efficience-it/claude-skills-php) | 22 PHP and Symfony skills, written in French: review, tests, PHPStan, CRUD, DTO, Messenger, API Platform, upgrades | MIT (stated in the README, no LICENSE file) | `php` |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 54 kinds of diagrams in HTML and SVG, in the look of a site | MIT | `writing` |
| [Dodaios/ste80-humanizer](https://github.com/Dodaios/ste80-humanizer) | Simplified Technical English (ASD-STE100 at 80%), without AI tells | MIT | `writing` |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | Turns a book or documentation into a skill. A malicious copy exists under another account (Leutenegger/book-to-skill) | MIT | `writing` |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | Blender from the command line | MIT | `blender` |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | Explanatory isometric figures in SVG | MIT | `interface` |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | Animation and interface polish (copied from CopilotKit/OpenBot) | MIT | `interface` |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | Accessibility, colour, typography, layout, screen review (copied from CopilotKit/OpenBot) | MIT | `interface` |
| [soumatheusgomes/editonny](https://github.com/soumatheusgomes/editonny) | Local video editing through conversation (FFmpeg, captions, reframing) | MIT | `video` (without the clip library, which its installer fetches) |
| [aicodeking/leanrea](https://github.com/aicodeking/leanrea) | Reverse engineering of an app or an API in one skill | MIT | `reverse-engineering` |
| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | Learning step by step: measure, plan, lessons, practice | AGPL-3.0 | `learning` (a plugin of its own, because of the license) |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Work skills by Anthropic: sales, marketing, legal, HR, finance, data, operations… | Apache 2.0 | `work-*` (14 plugins; partner and biology plugins left out) |
| [cbrock84/headcount](https://github.com/cbrock84/headcount) | A company in 16 departments and 2 sectors | MIT | `company-*` (18 plugins) |
| [adobe/skills](https://github.com/adobe/skills) | Official Adobe skills (AEM, Analytics, Commerce, Creative Cloud, Workfront…) | Apache 2.0 | `adobe-*` (11 plugins) |
| [TerminalSkills/skills](https://github.com/TerminalSkills/skills) | 1,146 tool skills (development, data, DevOps, content…) | Apache 2.0 | `tools-*` (10 plugins by category) |

## Project templates

| Repository | What it does | License | Where |
|---|---|---|---|
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | A whole game studio (78 skills, agents, rules, hooks): describe a game, get a playable prototype | MIT | `templates/game-studios`: copy it to the root of a game project, its skills depend on its structure |

## Referenced

| Repository | What it does | License | Why it is not copied |
|---|---|---|---|
| [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | Open alternative to NotebookLM: notebooks, sources, notes, chat, podcasts | MIT | An application, not a skill |
| [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot) | Self-hosted workspace of AI coworkers | MIT | An application. Its interface skills are taken (Emil, Jakub) |
| [thesysdev/openui](https://github.com/thesysdev/openui) | Generative UI: interfaces written by the model, streaming language | MIT | A library |
| [BunsDev/perplexica-search-engine-ai](https://github.com/BunsDev/perplexica-search-engine-ai) | Answer engine on SearXNG | MIT | An application |
| [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) | Self-hosted chat interface for many models | MIT | An application |
| [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | Open video editor in the browser | MIT | An application |
| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | Fast browser agent, now part of Browser Use | MIT | A finished experiment: see browser-use |
| [morluto/rea](https://github.com/morluto/rea) | Reverse engineering through an MCP server (207 tools) | MIT | Heavy. Its light version, leanrea, is taken |
| [microsoft/skill-recorder](https://github.com/microsoft/skill-recorder) | Record a task on screen and turn it into a skill | MIT | A desktop application that needs GitHub Copilot CLI |
| [storytold/craft-anything](https://github.com/storytold/craft-anything) | Study a site, an app or a game and build your own version | Apache 2.0 | A Rust application, no skill |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Short films made in code, in named styles | MIT for the code, other licenses for the styles | Install it as its own plugin; see its REUSE.toml |
| [cporter202/agentic-ai-apis](https://github.com/cporter202/agentic-ai-apis) | List of agent and model APIs | none | A list to read |
| [cporter202/scraping-apis-for-devs](https://github.com/cporter202/scraping-apis-for-devs) | 2,622 scraping APIs | none | A list to read |
| [KalyanKS-NLP/llm-engineer-toolkit](https://github.com/KalyanKS-NLP/llm-engineer-toolkit) | List of libraries for LLM work | — | A list to read |
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | AI engineering course | — | A course to read |
| [Arindam200/awesome-ai-apps](https://github.com/Arindam200/awesome-ai-apps) | Example AI applications | — | Examples to read |

## Left out

| Repository | Reason |
|---|---|
| [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) | Real-time face swap (deepfake): impersonation risk, no legitimate use in these projects |
| [D3voz/openjutsu](https://github.com/D3voz/openjutsu) | Character and object swap in video: same risk |
