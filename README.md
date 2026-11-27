# 🦋 Butterfly Effect Studio

**Create worlds where every change matters.**

Butterfly Effect Studio is an independent, evolving authoring environment for hex-based strategy games. The goal is to make **a capable game-creation tool and a small collection of beautiful, playable games**—with game logic, scenes, assets, testing and standalone delivery kept clearly separated.

![Illustration of fixed 2D hex ground tiles and independently rendered object sprites](assets/hex-layer-artwork.svg)

> **Project status:** Active development; not a finished product or public software release. Illustrations in this public showcase are **schematic/concept art**, not screenshots or production-ready sprites. Source code and playable builds are not published here.

## Explore

- [What we're building](#what-were-building)
- [Game worlds](#game-worlds)
- [How to get involved](#how-to-get-involved)
- [What collaboration offers today](#what-collaboration-offers-today)
- [Project boundaries](#project-boundaries)
- [Contribution process and safeguards](CONTRIBUTING.md)
- [Detailed opportunities and expectations](COLLABORATE.md)
- [Project status and repository information](ABOUT.md)
- [Technical Game Development Guide](#technical-game-development-guide)

## What we're building

| Studio responsibility | Approach |
| --- | --- |
| Project and story authoring | Organize games, scenes, objectives, tile definitions and rules |
| Scene editing | Edit hex maps, ground/object layers and placement constraints |
| Simulation and testing | Rank-based Butterfly Effect interactions, positional effects and playtesting |
| Graphics integration | Use externally authored spritesheets; the Studio renders maps, **not tile artwork** |
| Game export | Bundle selected game content separately from the Studio |

**Core principle:** One engine operation, many game interpretations. Tile ranks and neighboring effects drive a shared interaction model; individual games supply their own data and rule sets.

The current Python-based Studio uses PySide6 and includes project/story workflows, map editing, game testing and an initial standalone web-export skeleton. The web export currently serves a game catalog and metadata; **a fully playable browser runtime is future work**. Earlier C++ engine work exists as historical context, not a promise of a separate current public C++ development track.

### Game worlds

Original concept illustrations (not current playable screenshots). The hero illustration above reflects the current graphical principle: a fixed 2D hex background with independently rendered object sprites:

| Nature | Farming | Battlefield |
| --- | --- | --- |
| ![Nature concept](assets/nature-concept.jpg) | ![Farming concept](assets/farming-concept.jpg) | ![Battlefield concept](assets/battlefield-concept.jpg) |
| Ecological tile interactions | Crops, adjacency and production | Unit movement and positional bonuses |

Other internal development variants include City Builder, Warlord and Default. None of these examples should be understood as a released standalone game.

## Technical Game Development Guide

For developers interested in understanding and extending the private Studio source code, we provide a consolidated **Technical Game Development Guide** (English). It documents the actual Python/PySide6 implementation baseline, Studio workspaces, data/scene formats, Butterfly Effect algorithm and worked road-cycle, Farming and Battlefield examples, graphics pipeline and rendering order, tests, and the Docker/web-export concept.

**Download:** [Technical Game Development Guide — complete ZIP (Markdown, diagrams, examples)](downloads/Technical_Game_Development_Guide.zip)  
**Read online:** [Technical Game Development Guide (Markdown)](docs/TECHNICAL_GAME_DEVELOPMENT_GUIDE.md)  
**PDF edition:** [Technical Game Development Guide (PDF)](downloads/Technical_Game_Development_Guide.pdf)

The guide is provided for technical evaluation and contributor onboarding. It **does not include** the private Studio source code, grant source-repository access, or grant a software license. Access to the private development repository is subject to a separate agreement.

## How to get involved

We welcome conversations in four areas:

1. **Graphics and visual production** — design original tile art, buildings, units, UI and consistent rank-state spritesheets. Artists may use Blockbench, Blender, pixel-art software or any suitable workflow. The Studio consumes completed assets, not working art files.
2. **Game content, balancing and game development** — create rules, scenarios, missions, tile combinations, tests and polished games using the Studio's data-driven model.
3. **Studio engineering** — improve the Python/PySide6 authoring experience, test infrastructure, map rendering, standalone-game export and future web gameplay runtime.
4. **Promotion, marketing and project management** — communicate the project, gather feedback, coordinate development, find artists and collaborators, and develop future partnerships.

Find practical examples and expectations in **[COLLABORATE.md](COLLABORATE.md)**. An initial message, portfolio, feedback or small scoped idea is welcome; no long-term commitment is presumed.

## What collaboration offers today

My present ambition is to build a **tool for developing visually appealing games** and use it to create **a few beautiful games**. The project currently has **no settled monetization plan, commercial launch schedule or business strategy**.

I am open to discussing **a share of revenue if the project is eventually commercialized**, reflecting documented participation and the nature of each contribution. **This is a possibility for future negotiation, not an automatic entitlement, fixed percentage, promise of payment, equity grant or binding offer.** Any rights, compensation or future share require a separate written agreement before they can be relied upon. There may never be revenue.

Selected collaborators may be offered access to the **private development repository** after appropriate confidentiality, intellectual-property and collaboration terms are agreed. Access is permission to work on the agreed scope, **not a transfer of ownership or a public software license**.

## Project boundaries

The proposed **Docker Network Lab** is a separate network-simulation/testing project. It may initially be developed alongside the Studio in the private repository, but is intended to move into its own repository and development lifecycle. This showcase does not imply that the Network Lab is part of the Studio or a released feature.

## Contact

**[hawktompa@gmail.com](mailto:hawktompa@gmail.com?subject=Butterfly%20Effect%20Studio%20-%20Collaboration)** — introduce yourself, the role that interests you, relevant examples and the level of involvement you have in mind.

## Repository and rights

This is a **public showcase only**. It deliberately contains no private Studio source code, unpublished game projects, credentials or development secrets. Concept illustrations are presented solely as project promotional visuals. No source-code license or permission to reuse project trademarks, designs or artwork is granted merely by viewing this repository. See [CONTRIBUTING.md](CONTRIBUTING.md) for the suggested onboarding process.
