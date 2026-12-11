# 🦋 Butterfly Effect Studio

**An open-sided environment for designing hex-grid games.**

Butterfly Effect Studio is a Python/PySide6 desktop authoring environment for **building, testing and iterating** on hex-grid scenes and turn-based gameplay ideas. It can stay small — a map, a few tiles and one simple rule — or become the shared workspace for richer experiments.

This showcase repository is the **public presentation** of the project. It is meant to show the Studio’s current state, its asset workflow and its architectural direction without overselling unfinished parts.

> **Current baseline:** Iteration 34 (December 2026). [Download the illustrated project textbook](downloads/Butterfly_Effect_Project_Textbook_HU.pdf) · [Browse learning resources](docs/LEARNING_AND_DOWNLOADS.md).

![Current Studio screenshot](images/studio-iter34-overview.png)

## What the Studio already offers

| Area | Current state |
| --- | --- |
| **Project / Story workspace** | Create projects, organize scenes, edit scene metadata and switch quickly into map editing or testing. |
| **Hex-map editing** | Edit **Ground** and **Object** layers independently, use brush-like placement and inspect scenes visually. |
| **Behavior layer** | Add scene-specific markers such as `start`, `exit`, `encounter` and `event` without changing the tile graphics underneath. |
| **Rank-based graphics** | One tile type can provide six visual states. In native Butterfly Effect scenes these ranks are calculated; in non-Butterfly scenes they can be painted directly. |
| **Graphics pipeline** | Use shared spritesheets, a consistent tile-art contract and an optional external sprite-composer helper. |
| **Test Game / Game Master** | Test scenes, inspect rule flow, and read a human-readable trace/report prototype. |
| **Validation / packaging** | Run tests, validate data and export source projects or a metadata-only web catalog. |

## A few current strengths

### 1. A growing but still understandable editor

The Studio is becoming more capable without collapsing under its own complexity. Project-level editing, scene editing, testing and export remain separate enough that new features are usually **integration work**, not a full redesign.

### 2. Reusable graphics

Sprites are treated as reusable resources. A single tile type can have six rank-linked visuals, and those visuals can serve different scene contexts.

- In a **native Butterfly Effect** scene, ranks are calculated by the rule.
- In a **painted** scene, ranks can become direct visual variation.

### 3. Room for independent gameplay thinking

The architecture is moving toward a model where **rule modules** and their own **data skins** can evolve outside the Studio core. That direction is real and important, but it is still partly architectural rather than fully implemented.

See [docs/EXTENSION_MODEL.md](docs/EXTENSION_MODEL.md).

## Current Studio view

The screenshot above is a real Studio state from the current development line. It shows the project’s practical character better than a polished promo image: the tool is already useful, even while some workspaces are still evolving.

## Real sprites from the project

The project already has a growing internal asset base. Here are two real example sheets from the Studio package.

### Terrain example

![Forest spritesheet](images/spritesheet-forest.png)

### Unit example

![Knight player spritesheet](images/spritesheet-knight-player.png)

These are not mockups. They are actual project spritesheets following the current visual contract.

## Optional sprite composer helper

The public showcase now includes a tiny standalone helper under [`tools/sprite_composer/`](tools/sprite_composer/).

It is **not** the Studio runtime and **not** a mandatory authoring tool. Its purpose is simple:

- take one fixed hex background,
- place numbered transparent foreground frames on top,
- output one finished spritesheet.

This supports a lightweight art pipeline in which the graphics can be created in any external tool and assembled into the format expected by the Studio.

See [tools/sprite_composer/README.md](tools/sprite_composer/README.md).

## What this project is aiming for

Butterfly Effect Studio is not presented here as a finished all-purpose engine. It is better described as an **open-sided environment**:

- with the right integration, it can support surprisingly rich game ideas;
- with a modest scope, it can also remain a simple game tool.

That balance matters to the project. The goal is not to promise everything, but to keep the core flexible enough that different ideas can plug into it over time.

## Learn, experiment, contribute

The project includes **free-to-download learning material** alongside the editor showcase. Start with the visuals, try the optional sprite composer, or read how the architecture and design decisions developed over time.

| Resource | What it offers |
| --- | --- |
| 📖 **[Butterfly Effect — From Dice to a Runnable Game](downloads/Butterfly_Effect_Project_Textbook_HU.pdf)** | 71-page **Hungarian** illustrated project textbook (review edition). A design-led introduction to hex-grid systems, sprites, rendering, Game Master ideas and the Studio's development journey. |
| 🛠️ **[Technical Game Development Guide (PDF)](downloads/Technical_Game_Development_Guide.pdf)** | **English** technical guide for developers. Written for an earlier implementation baseline; useful as background, not the current Iteration 34 API contract. |
| 🧩 **[Sprite Composer](tools/sprite_composer/README.md)** | Small, standalone Python/Pillow helper for combining numbered transparent frames with a common hex background. |
| 🗺️ **[Current feature status](docs/SHOWCASE.md)** | What already works, what is a prototype, and what remains a design direction. |
| 🔌 **[Extension model](docs/EXTENSION_MODEL.md)** | The one-way dependency principle and the proposed rule-module / `data_skin` model. |

See the [learning and downloads index](docs/LEARNING_AND_DOWNLOADS.md) for a suggested reading path and all downloadable files.

## Extend without rebuilding the world

The long-term value of the Studio is in **integration boundaries**: scene data, graphics and general editor tools should not have to change whenever a new game-specific idea appears.

The native Butterfly Effect rank engine can already be enabled or omitted at scene level; Behavior Layer markers separate special map locations from their eventual game logic; the Game Master inbox and trace demonstrate a small reporting/notification surface.

The intended next step is independently developed **rule packages** with package-owned **data skins** (such as RPG profiles, items or encounter catalogs). The Studio would only need a generic attachment point and a stable contract. **Third-party loading, a finalized `data_skin` property and hot replacement are goals, not current delivered features.**

That separation should make it possible to build a simple game with few dependencies or to assemble richer sets of components as they become available. For now, this is a project inviting experimentation and collaboration, not a finished all-purpose engine.

## More documentation

- [Graphics and rendering notes](docs/06-graphics-and-rendering.md)
- [Architecture and development principles](docs/09-architecture-and-development.md)
- [Technical guide (historical development baseline)](docs/TECHNICAL_GAME_DEVELOPMENT_GUIDE.md)
- [Collaboration notes](COLLABORATE.md)

## Related repositories

- **Public showcase:** this repository
- **Private / development source repository:** maintained separately by the project owner

## Collaboration

If you are interested in the project, the most useful contributions currently include:

- Python / PySide6 Studio engineering
- editor usability improvements
- spritesheet production and graphics workflow support
- example scene and rule design
- documentation and testing

See [COLLABORATE.md](COLLABORATE.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
