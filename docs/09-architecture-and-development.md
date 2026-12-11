# Architecture and development principles

[← Home](../README.md)

Butterfly Effect Studio is growing by **small iterations**. The project tries to protect clarity while gradually adding capability.

## Current architectural idea

The Studio core owns:

- projects,
- scenes,
- tile definitions,
- rendering assignments,
- editor workflows,
- test and validation infrastructure.

Game-specific interpretation should remain as separate as possible.

## A few working principles

1. **Authoring is separate from player-facing runtime.**
2. **Rendering does not decide rules.**
3. **Reuse resources before inventing new ones.**
4. **A scene may choose whether the native Butterfly Effect rule owns rank progression.**
5. **Behavior markers describe where something matters, not automatically how it resolves.**
6. **New features should ideally arrive as integration work, not as invasive rewrites.**
7. **Dependencies should remain one-directional.**

## Why that matters

The Studio is not trying to solve every kind of game with one monolithic engine. Instead, it aims to stay:

- understandable,
- adaptable,
- testable,
- friendly to experimentation.

That is why the architecture is deliberately cautious about introducing new central responsibilities.

## Current implemented building blocks

- **native Butterfly Effect rank engine**
- **Ground / Object / Behavior scene layers**
- **Game Master inbox and trace prototype**
- **scene-specific rank painting when native calculation is disabled**
- **shared spritesheet asset workflow**

## Current development style

The project has benefitted from very small design-and-build loops:

- define the next behavior clearly,
- isolate the responsibility,
- implement the smallest useful version,
- validate it,
- only then move further.

This makes it easier to keep the system coherent even while the long-term direction is still opening up.
