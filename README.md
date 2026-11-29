# 🦋 Butterfly Effect Studio

### Build games, not just one game.

**A lightweight, data-driven creation environment for hex-tile games.**

Butterfly Effect Studio is a Python-based authoring tool for designing scenes, combining reusable tiles, editing rank-based interactions, and testing how local changes reshape an entire map. It is **not a farming game, a city builder, or a battlefield game**: those are examples of what can be built using the same core ideas.

![Story Editor design preview featuring original Butterfly Effect sprite assets](images/story-editor-preview.png)

*Story Editor design preview using the project's own sprite assets. This is an illustrative UI mockup, not a screenshot of a fully finished product.*

## The idea

**Small local changes can have larger consequences.**

Each tile has up to six ranks. Its current rank can influence neighboring tile groups, triggering upgrades, downgrades, or chains of changes. Rules are expressed in editable tile definitions rather than hard-coded separately for each game genre.

The emphasis is on:

- **Simple inputs:** scene layouts, text-based tile definitions, JSON settings, and PNG spritesheets.
- **Reusable rules:** rank interactions and adjacency effects shared across game variants.
- **Fast experimentation:** edit a scene, try a placement, inspect the result, repeat.
- **Creative flexibility:** mix tiles and visual assets without forcing them into one predetermined genre.
- **Safe iteration:** invalid or cyclic state changes are rejected rather than corrupting a stable scene.

## Meet the Studio

| Workspace | What it does |
| --- | --- |
| **Project / Story** | Organize scenes and edit their setup, narrative, goals, and transitions. |
| **Scene Editor** | Edit hex maps, tile definitions, graphics assignments, and reusable tile sets. |
| **Test Game** | Experiment with a scene in an isolated copy, without modifying the source scene. |
| **Validate / Web Export** | Validate projects and package a separate web-oriented artifact. |

The Story Editor is evolving toward a clearer workflow for **scene order → starting conditions → gameplay mode → goals → next scene**. Budget, progression, fixed-sequence, and random-sequence builder modes are part of this direction; their runtime behavior is **not yet complete**.

## One mechanic, different kinds of games

A tile can make several neighboring groups stronger or weaker, with different effects activating at different ranks. For example, a library might benefit nearby schools, temples, and universities; a railway might support industry and logistics. These are **configurable rule examples**, not separate engines.

The same approach can be explored through different prototypes:

- **Nature:** local ecosystem interactions and evolving terrain.
- **Farming:** crops, growth, irrigation, and adjacency choices.
- **City Builder:** urban planning and score based on the *current tile formation*, rather than accumulated points.
- **Battlefield:** unit positioning and rank-driven tactical effects.

These are **example directions**, not four finished commercial games. Their role is to demonstrate the flexibility of the Studio.

## A small, understandable architecture

![Architecture: Python Studio, data files, engine, and independent export](images/architecture.svg)

The current project uses:

- **Python + PySide6** for the desktop Studio.
- **Text/DAT and JSON** for scenes, tile definitions, and metadata.
- A **Python rank engine** for rule evaluation.
- **2D PNG spritesheets** for graphics; no real-time 3D engine is required.
- A **separate Python/HTML web-export template**. The current exported browser package exposes metadata; it is **not yet a fully playable web game**.

A first-person *sprite-based* exploration view is also being prototyped. Its purpose is to offer another view of the same game state, not to turn the project into a 3D engine.

## Art is optional; rules are not

Tiles should remain usable when dedicated artwork is incomplete. The intended graphics behavior is simple: **render available assets, fall back to an existing sprite frame when needed, and report missing artwork without blocking gameplay**. Rendering choices must not change tile ranks, movement rules, or other gameplay semantics.

Artists can create sprite frames in their preferred tools. The independent Sprite Builder combines numbered PNG frames with a shared hex background into a spritesheet suitable for the Studio.

## Project status

**Active prototype / work in progress — November 2026.**

| Area | Status |
| --- | --- |
| Python desktop Studio and scene authoring | Implemented, actively evolving |
| Reusable tile library and rank-based effects | Implemented |
| Isolated Test Game environment | Implemented |
| City Builder's richer adjacency interactions | Implemented in the prototype tile set |
| Redesigned Story Editor | Initial UI iteration |
| Sprite-based first-person exploration | Experimental |
| Budget / progression / sequence gameplay rules | Planned / being developed |
| Browser-playable exported games | Planned; current export is metadata-oriented |

Screenshots and design previews on this page are used to explain the **authoring workflow**. They should not be taken as promises of completed gameplay, graphics fidelity, or deployment support.

## Collaboration

We welcome people interested in **small, understandable game systems**: Python developers, UI/UX contributors, designers of tile interactions, pixel artists, testers, and documentation writers.

Especially interesting contributions include:

- simpler and more intuitive editor workflows;
- new reusable rank-interaction examples;
- practical 2D sprite-production techniques;
- tests for stability, compatibility, and export behavior;
- clear documentation and approachable examples.

**Development principles:** keep the system understandable, preserve working behavior, prefer editable data over unnecessary framework code, and avoid platform-specific dependencies when possible.

For collaboration inquiries: **hawktompa@gmail.com**.

---

**Butterfly Effect Studio** · *Simple data. Reusable mechanics. Different games.*
