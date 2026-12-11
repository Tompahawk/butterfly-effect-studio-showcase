# Learning material and downloads

[← Home](../README.md) · [Current capabilities](SHOWCASE.md) · [Extension model](EXTENSION_MODEL.md)

Butterfly Effect Studio is developed in small, testable iterations. Its documentation is intended not only to list features but to explain *why* some abstractions are kept small and how different game ideas can share a common workspace.

## 1. Start with the project textbook

### Butterfly Effect — *A dobókockától a futtatható játékig*

**Language:** Hungarian · **Length:** 71 pages · **Status:** illustrated review / trial edition, December 2026

[**Download the project textbook (PDF)**](../downloads/Butterfly_Effect_Project_Textbook_HU.pdf)

This book follows the design thinking behind a hex-grid game-making environment, including map rules, sprite work, a six-rank system, rendering, and the developing Game Master idea. It is an educational narrative, not a claim that all described proposals are fully implemented in the current Studio.

The textbook is written to be approachable without requiring prior programming experience. Technical digressions and figures add depth for readers who want to examine the engineering decisions.

## 2. Explore the real graphics workflow

The public repository includes actual example sheets from the Studio's sprite asset catalog:

- [Forest six-rank sheet](../images/spritesheet-forest.png)
- [Knight/player six-rank sheet](../images/spritesheet-knight-player.png)
- [Current Studio screenshot](../images/studio-iter34-overview.png)

The [Sprite Composer helper](../tools/sprite_composer/README.md) is a small standalone tool for making similar sheets using a common hex background and numbered transparent frames. It does not replace an art editor.

## 3. Read the technical background

### Technical Game Development Guide

**Language:** English · **Format:** PDF / Markdown · **Status:** earlier technical baseline, retained as background documentation

- [Download PDF](../downloads/Technical_Game_Development_Guide.pdf)
- [Download ZIP](../downloads/Technical_Game_Development_Guide.zip)
- [Read in repository](TECHNICAL_GAME_DEVELOPMENT_GUIDE.md)

The technical guide reflects an earlier development milestone. Some data formats and workflows have since changed. For the current feature boundaries, start with [SHOWCASE.md](SHOWCASE.md) and [EXTENSION_MODEL.md](EXTENSION_MODEL.md).

## 4. Understand the extension direction

An important project goal is to make independently developed rule implementations and their package-owned data easier to integrate.

The guiding principle is **one-way dependency**: an optional RPG or wargame package should depend on general Studio interfaces, not require the Studio core to import RPG-specific code.

The current Studio already offers useful groundwork such as scene Behavior markers and a Game Master inbox/trace prototype. A public third-party plugin API and `data_skin` storage/loader are **not yet released**.

## 5. Contribute or discuss

- [Collaboration areas](../COLLABORATE.md)
- [Contribution guidance](../CONTRIBUTING.md)

Contributions can remain small: a sprite sheet, a tested example scene, UI feedback, documentation improvements, or a bounded engineering task. The project is intended to remain understandable and adaptable rather than require one large, fixed feature set.
