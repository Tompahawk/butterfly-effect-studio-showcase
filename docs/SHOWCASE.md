# Studio showcase — Iteration 34

[← Home](../README.md) · [Extension model](EXTENSION_MODEL.md)

Butterfly Effect Studio is an evolving **hex-grid game authoring environment**. The project values reusable resources, scene editing, incremental testing and small integration surfaces more than genre-specific hardcoding.

## What works today

### Project, scene and test workflow

The current Studio can:

- create and open projects,
- manage scenes and scene order,
- edit scene content,
- enter a playable test view,
- export project data.

### Living hex maps

Scenes can use:

- a **Ground** layer,
- an **Object** layer,
- a sprite-free **Behavior** layer.

The Behavior layer currently supports markers such as `start`, `exit`, `encounter` and `event`. These markers define **where something may matter**; they do not themselves resolve events or encounters.

In Battlefield-oriented scenes, a formation-start mask derived from the Player Camp dimensions can be shown to guide scene design.

### Rank-aware graphics

A tile type can have six rank-linked visuals.

Two usage modes matter today:

1. **Butterfly Effect enabled** – ranks are calculated by the native rule system.
2. **Butterfly Effect disabled** – the editor can paint visual rank variants directly by repeated placement of the same tile type.

This makes the same sprite resource usable in more than one context.

### Game Master trace prototype

The Test Game includes a **Game Master** panel with a rule inbox, state/status indicators and a readable trace/report area. This is already useful for observing flow, but it is not yet a full external plugin runtime.

### Graphics pipeline

The Studio already works with real project spritesheets and a small optional external sprite composer. Asset creation remains outside the core Studio: the Studio consumes finished graphics.

## What is still being developed

| Topic | Status |
| --- | --- |
| Game Master inbox and text trace | Implemented prototype |
| Behavior-layer editing | Implemented |
| Rank painting in non-Butterfly scenes | Implemented |
| Independent third-party rule loading | Planned |
| Public `data_skin` tile property | Proposed |
| Encounter / event catalogs and dedicated editors | Planned |
| Full browser-playable runtime | Not yet implemented |

## Why this separation matters

The Studio should be able to remain useful both when:

- someone wants a **simple game** with a limited native ruleset, and
- someone wants to explore a more ambitious extension package.

That is why the repository emphasizes boundaries and responsibilities rather than grand promises.

## Learning materials

The showcase also contains a [71-page Hungarian project textbook (PDF)](../downloads/Butterfly_Effect_Project_Textbook_HU.pdf), an [English technical guide (PDF)](../downloads/Technical_Game_Development_Guide.pdf) and [real sprite asset samples](../images/spritesheet-forest.png). For a suggested path, see [Learning and downloads](LEARNING_AND_DOWNLOADS.md).
