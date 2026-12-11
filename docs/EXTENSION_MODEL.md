# Extension model — rule modules and data skins

[← Home](../README.md) · [Feature status](SHOWCASE.md)

This page describes the **architectural direction** for independent rule modules and data skins.

It is intentionally presented as direction, not as a finished plugin SDK.

## Basic idea

A tile already has its own native definition:

- a type,
- graphics,
- six rank states,
- the native data required by the built-in Butterfly Effect style rules.

Some future gameplay packages will need more than that. For example, an RPG-oriented package might need:

- character sheets,
- items,
- stats,
- encounter tables,
- its own combat logic.

The Studio core should **not** hard-code those fields into every tile.

## Proposed `data_skin` role

The current direction is that a tile may eventually carry an **optional** `data_skin` reference.

That reference would be:

- stored by the Studio,
- passed through the common data model,
- interpreted only by the rule package that understands it.

The Studio should not need to know whether a given data skin points to an RPG character, a sci-fi unit profile or a dialogue script.

Illustrative example only:

```json
{
  "tile": "Knight",
  "data_skin": "example_rpg/knight"
}
```

This is **not yet the finalized schema**.

## Dependency direction

```text
External package
    ├── rule modules
    └── package-owned data skins
                 │
                 ▼
       Stable Studio interfaces
                 │
                 ▼
        Shared scene / game state
```

The key principle is simple:

> **Dependencies should point inward.**

A third-party package may depend on stable Studio interfaces. The Studio core must not depend on an RPG package, a wargame package or another game-specific domain model.

## Current implemented seams

Two current Studio features already support this direction conceptually:

1. **Game Master rule inbox / trace** – a prototype orchestration and reporting seam.
2. **Behavior layer** – scene coordinates can declare where special behavior matters without specifying the full logic.

These are useful building blocks, but they are not yet the complete external package system.

## What is not finished yet

Before the project can claim a complete extension API, it still needs clear answers for:

- package discovery and loading,
- namespacing and identity,
- compatibility checks,
- state ownership,
- reload points,
- error isolation,
- tests for independently delivered packages.

So the correct wording today is:

- **direction:** real;
- **architecture seam:** emerging;
- **finished plugin system:** not yet.
