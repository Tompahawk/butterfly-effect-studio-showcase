# Butterfly Effect Studio

**Build games, not just one game.**

Butterfly Effect Studio is a lightweight, Python-based creation environment for hex-tile games. It focuses on simple data, reusable mechanics, editable scenes, and rapid experimentation — not on building one fixed game.

The project is built around a deliberately simple stack:

- **Python code**
- **JSON and text-based data files**
- **2D sprite graphics and spritesheets**
- **desktop Studio tools**
- **web export as a product direction**

The goal is to stay understandable, flexible, and easy to extend.

---

## A small teaser: hex tiles, sprites, rules

![Butterfly Effect Studio teaser](images/hex-teaser.png)

This illustration is meant as a restrained technical teaser. It highlights the core building blocks of the project — **hex grids, tile graphics, sprite progression, and editor tooling** — without implying a finished single-game product.

---

## What the Studio is about

Butterfly Effect Studio is not a farming game, a city builder, or a battlefield game by itself.

Instead, it is a **shared framework and editor workflow** for building multiple kinds of tile-based experiences with a common ruleset philosophy:

- reusable tile definitions
- rank-based interactions
- editable scenes
- testable gameplay loops
- simple exportable project structure

Possible directions include:

- nature / exploration
- farming and growth systems
- city building and adjacency scoring
- battlefield-style unit interactions

These are **examples of what the Studio can support**, not separate promises of finished standalone games.

---

## Studio workflow

The Studio is organized around a clear authoring loop:

**Define → Build → Test → Export**

### 1. Story Editor

![Story Editor](images/story-editor.png)

The Story Editor is the high-level planning workspace.

Here you can:

- choose and order scenes
- define scene metadata
- set gameplay mode intentions
- edit starting conditions such as budget or other scene-start values
- define transitions and next-scene flow

This is where the project structure becomes visible at a glance.

### 2. Scene Editor

![Scene Editor](images/scene-editor.png)

The Scene Editor is where the map and tile setup are built.

It provides a practical workspace for:

- editing hex maps
- placing tiles and objects
- inspecting tile ranks
- browsing the Tile Library
- working with the project’s own sprite assets

The system is deliberately based on **2D sprites and simple scene files**, not on a full 3D engine.

### 3. Test Game

![Test Game](images/test-game.png)

The Test Game makes the current scene playable inside the Studio.

This is important because the project is designed for **fast iteration**:

- edit a scene
- test the current rules
- inspect interactions
- adjust the content again

Current and evolving ideas include builder-style testing, battlefield testing, and additional scene-specific gameplay modes.

---

## Technical philosophy

Butterfly Effect Studio intentionally avoids unnecessary complexity.

### Core principles

- **Simple data** instead of heavy custom formats
- **Simple rules** instead of overly specialized engines
- **Shared behavior** across different game variants
- **Different views** on the same underlying content
- **No unnecessary platform lock-in**

In practical terms, that means:

- no real 3D engine
- no mandatory platform-specific launcher flow
- no oversized dependency chain
- no hard separation between “one game” and “another game” when the same shared mechanics can support both

A central design idea is:

> Render what is available. Report what is missing. Never block gameplay because artwork is incomplete.

---

## Current direction

The project currently combines:

- a **Python desktop Studio**
- editable **scene and tile definitions**
- a **rank-based interaction model**
- a **Tile Library and custom tile workflow**
- **Test Game** iteration support
- **web export direction** as part of the long-term product goal

Some UI images in this repository are **design-oriented previews / mockups** used to communicate the product direction more clearly. They are intended to reflect the actual Studio philosophy and asset language, but not every visible detail should be read as a fully finished feature.

---

## Why this repository exists

This showcase repository exists to present the Studio in a way that is easier to understand than raw source code alone.

It is meant to help:

- explain the project vision
- show the editor workflow
- document the technical direction
- make collaboration easier

The private development repository remains the main implementation workspace.

---

## Collaboration

If you are interested in the project, collaboration is welcome — especially around:

- Python tooling
- scene and rules design
- lightweight web presentation/export
- sprite and asset production workflows
- editor usability and simplification

For collaboration or questions, you can provide your preferred contact details in this section of the repository.

---

## Summary

Butterfly Effect Studio is best understood as a **small, flexible game creation environment** for hex-tile projects.

It is not trying to be a general-purpose AAA engine.
It is trying to stay:

- understandable
- hackable
- data-driven
- visually testable
- easy to grow in small iterations

**Build games, not just one game.**
