# Graphics and rendering

[← Home](../README.md)

## Current asset philosophy

Butterfly Effect Studio consumes **finished graphics**. It does not try to replace external art tools.

The Studio’s job is to:

- assign spritesheets to tile definitions,
- render scenes with those graphics,
- let the editor and test view use them consistently.

The Studio’s job is **not** to paint, model or repair the source artwork.

## Current spritesheet contract

The current project baseline uses **Sprite Standard v2**:

- **one file per tile type**,
- **768×256 RGBA PNG**,
- **six 128×128 rank frames** in the first row,
- optional additional role cells (such as floor / wall / roof) in the second row,
- separate remains images where relevant.

This allows a single tile type to express six visual states while keeping the runtime contract small and regular.

## Why six ranks are useful

The same six-rank resource can serve multiple purposes.

### Native Butterfly Effect scene

The rank is owned by the native rule system and starts from rank 1. The calculated rank selects the graphic.

### Painted scene

When the Butterfly Effect is disabled for the scene editor workflow, the same six frames become a direct visual palette. Repeated placement of the same tile can cycle through the six variants.

This is especially useful for terrain variation, denser forests, richer structure variants and hand-painted worldbuilding.

## Real examples in this repository

- [Forest example](../images/spritesheet-forest.png)
- [Knight example](../images/spritesheet-knight-player.png)

## Optional external sprite composer

This repository includes a small helper in [`../tools/sprite_composer/`](../tools/sprite_composer/).

It is intentionally tiny and independent:

- supply one hex background,
- supply numbered transparent PNG overlays,
- generate a finished spritesheet strip.

That workflow supports artists who want to use their own preferred graphics software but still hand over finished Studio-compatible spritesheets.
