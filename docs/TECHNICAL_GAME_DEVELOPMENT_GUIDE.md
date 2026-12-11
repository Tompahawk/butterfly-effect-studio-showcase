> **Documentation version:** This English guide describes an earlier engineering milestone. See [current Iteration 34 features](SHOWCASE.md) and [extension direction](EXTENSION_MODEL.md) for the latest public status.

> **Current note:** This guide remains useful as a broad technical onboarding document, but the most up-to-date public overview of the current Studio state is now split across [`SHOWCASE.md`](SHOWCASE.md), [`EXTENSION_MODEL.md`](EXTENSION_MODEL.md), [`06-graphics-and-rendering.md`](06-graphics-and-rendering.md) and [`09-architecture-and-development.md`](09-architecture-and-development.md). When this guide and those pages differ, prefer the newer pages for Iteration 34 status wording.

# Technical Game Development Guide

**Butterfly Effect Studio · Engineering and source-code onboarding**  
**Baseline:** v0.6.8 (November 2026) · **Language:** English · **Audience:** source-code contributors and developers extending the authoring tool, game logic, graphics integration, or deployment architecture.

> **Primary principle:** One engine. One operation. Infinite interpretations. The Studio **authors, tests and exports** games; finished player runtimes must remain **independent of the Studio**.

This is the consolidated technical documentation for developers who need enough context to read and modify the project's source code. Sections marked **Implemented** describe the v0.6.8 package; **Worked example** denotes rule configurations demonstrated against its engine and not necessarily shipped in a default game; **Planned** denotes unimplemented architecture.

## Contents

- [Orientation and first run](#orientation-and-first-run)
- [Architecture and engineering principles](#architecture-and-engineering-principles)
- [Workspace 1 — Project and Story](#workspace-1--project-and-story)
- [Workspace 2 — Scene Editor and tile definitions](#workspace-2--scene-editor-and-tile-definitions)
  - [The Butterfly Effect algorithm](#the-butterfly-effect-algorithm)
  - [Worked example — Farming adjacency](#worked-example--farming-adjacency)
  - [Worked example — Battlefield positional combat](#worked-example--battlefield-positional-combat)
  - [Graphics assignment and map rendering](#graphics-assignment-and-map-rendering)
  - [External art production and sprite contract](#external-art-production-and-sprite-contract)
- [Workspace 3 — Test Game and validation](#workspace-3--test-game-and-validation)
- [Workspace 4 — Game build and deployment](#workspace-4--game-build-and-deployment)
- [Contributor development checklist](#contributor-development-checklist)

## Orientation and first run

The **Studio** is a Python/PySide6 authoring application. `studio.py` is its entry point; `main.py` is the older standalone editor and retains the current shared Qt map-canvas implementation. The active rank engine is **`butterfly/engine.py`**, while historical C++ sources remain under `internal/` for reference. Do not assume old C++ build instructions describe the active Studio.

```bash
python -m pip install -r requirements.txt
python studio.py
python -m pytest -q
python docs/examples_rule_scenarios.py
```

**Repository landmarks**

| Path | Role |
|---|---|
| `studio.py` | Four-tab editing application and project/export shell |
| `butterfly/` | Rank engine, scene/domain behavior, renderer helpers, assets and exporter |
| `main.py` | Qt canvas and current draw order |
| `studio_projects/` | Mutable authoring projects |
| `games/` | Read-only game reference definitions: do not edit in place |
| `assets/` | Finished one-file-per-tile-type sprite strips |
| `tile_library/` | Reusable authoring definitions |
| `tests/` | Regression suite |
| `tools/sprite_builder/` | **Optional** external art composition BKM, not Studio runtime |
| `docs/examples_rule_scenarios.py` | Reproducible rule demonstrations |

The documentation below keeps the four Studio workspaces as the central reading path. Diagrams are preserved as adjacent static illustration assets rather than independent Markdown documentation files.



---

<a id="architecture-and-engineering-principles"></a>

## Architecture and engineering principles

**One engine. One operation. Infinite interpretations.** Expand gameplay by composing rule data and Python game-domain behavior, rather than extending the underlying rank engine for every new mechanic.

### Current Python module map

![Selected actual source modules and dependencies](classes.svg)

| Location | Responsibility |
|---|---|
| `studio.py` | Four-tab authoring shell, project/story editor, validation and export |
| `butterfly/scene_files.py` | Scene manifest naming and safe migration |
| `butterfly/scene_tile_sets.py`, `tile_library.py`, `custom_tiles.py`, `rank_matrix.py` | Tile definition ownership, validation, per-rank authoring |
| `butterfly/engine.py` | Pure-Python DAT parser, rank activations, neighbour evaluation, stable/cycle/limit statuses |
| `butterfly/batch.py` | Stage single-layer candidate, evaluate and commit only if stable |
| `butterfly/battlefield.py`, `combat.py`, `active_objects.py` | Two-layer changes, movement, positional aura calculation, unit IDs and casualties |
| `main.py`, `butterfly/studio_map_editor.py`, `rendering.py` | Qt canvas, layer rendering, sprite selection, previews and overlays |
| `butterfly/asset_catalog.py` | Shared graphic asset key discovery |
| `butterfly/rewards.py` | Interpretation of calculated ranks into currency, units or unlocks |
| `butterfly/web_export.py`, `web_runtime_template/` | Standalone exported metadata-only Python/HTML/Docker artifact |

### Development rules

1. **Studio is authoring, the player runtime is a separate product.** Never make a playable deployment depend on the Qt editor.
2. **Game semantics live in data and domain modules.** Each variant reuses the rank engine; code such as Battlefield movement remains an adjacent domain service.
3. **Transactions are all-or-nothing.** A cycle or invalid result rejects the candidate, preserving the previous stable scene.
4. **Composition beats special cases.** Rank-based adjacency applies to ecosystems, farming, structures and tactical formation.
5. **Rendering never changes rules.** Assets, zoom, elevation, highlight colors and transparency are not inputs to rank calculation.
6. **Preserve stable identifiers and file manifests.** DAT tile indices, project slugs and `game.json` paths are data contracts.
7. **Make examples reproducible.** If the current shipped game data is a stress-test stub, label novel rule demonstrations as examples, not implemented default content.
8. **Design for deployment without prematurely building multiplayer.** Names like `Game Session`, `Player` and `Game Action` can define a stable future API without requiring today's runtime to support them.

### Data, code and artwork boundaries

```mermaid
flowchart LR
    A[Tile DAT and scene layout] --> E[Python rank engine]
    E --> R[Computed ranks]
    R --> G[Rewards and game-domain behavior]
    R --> V[Qt renderer or future browser Canvas]
    S[Scene graphics assignments] --> V
    P[Shared PNG sprite library] --> V
    W[Studio export] --> D[Independent web runtime]
    A --> W
    S --> W
    P --> W
```

### Pull request checklist

- State whether the change affects definitions, engine semantics, visuals or packaging.
- Provide a minimal candidate scenario and expected `STABLE`/`CYCLE_DETECTED` result if rules changed.
- Run all unit tests and compile checks; UI smoke-test separately when editing Qt components.
- Keep exports deterministic where possible; ensure source projects and reference games are untouched.
- Update the **relevant current documentation page**, not a new change-log page.
- Do not silently promote planned features to implemented status.

### Diagrams

The **class diagram** above documents current Python responsibilities, replacing an obsolete C++ UML as the primary diagram. The [engine flowchart](engine_flow.svg) describes the active algorithm. The [system architecture](architecture.svg) distinguishes deployed metadata features from future gameplay.

### External graphics boundary

Graphics production belongs to an independent artist workflow. The Studio and the published runtime are **consumers of ready-made per-type spritesheets**; they do not render 3D models or compose their PNG frames. The fixed 2D hex is distinct from any rendered 3D building. See the [one-file sprite contract and artist hand-off](#external-art-production-and-sprite-contract) and the [verified rendering order](#graphics-assignment-and-map-rendering).


---

<a id="workspace-1--project-and-story"></a>

## Workspace 1 — Project and Story

The Studio's first tab owns the **authoring project**, its name, story order, and scene metadata. Use **Create New / Open Project**; work is saved under `studio_projects/<slug>/`. The sample `games/` are source references, **not** the mutable output of a Studio editing session.

### File contract

```text
studio_projects/<game_id>/
  project.json             identity, name, ordered scene IDs
  story.json               optional narrative/progression metadata
  scenes/
    scene_01/
      scene.json           scene name, mode, map dimensions, intro
      game.json            relative resource manifest
      <project>_<scene>_tiles.dat
      <project>_<scene>_layout.dat
      <project>_<scene>_object_tiles.dat   when applicable
      <project>_<scene>_object_layout.dat  when applicable
      tile_graphics.json  rank-sprite keys for this scene
      rewards.json        if configured
      active_objects.dat  Battlefield identities, side and rank
    player_camp/            special persistent authoring scene
```

**The `game.json` manifest is authoritative for resource names.** Older names such as `tiles.dat` remain supported; never invent a path by string concatenation when an existing manifest identifies it. `butterfly/scene_files.py` provides the canonical naming helper and migration operation.

A project contains an ordered list of scene IDs (`project.json`); the `player_camp` scene is a special authoring location rather than an ordinary linear story step. Camp-to-battle transfer, progression and persistent recruitment/casualty rules are **not fully implemented**: do not promise them from the presence of a camp file alone.

### Core editing flow

1. Create or open a project; verify its source and destination are distinct.
2. Edit title, metadata, story sequence and selected scene.
3. Enter **Scene Editor** to modify tiles, layouts and graphics assignments.
4. Test, validate, then export; the exported player runtime **must not include Studio**.

### Responsibility boundary

- **Game Definition**: saved, reusable descriptions of the world, rules, scenes and assets.
- **Game Session**: a particular play-through and its runtime state (**future web runtime concept**).
- **Player**: runtime identity/ownership (**future networked-runtime concept**).
- **Game Action**: validated intent to make a move (**future runtime/API concept**).

This separation is essential for multiplayer without entangling editors and player-facing deployment.


---

<a id="workspace-2--scene-editor-and-tile-definitions"></a>

## Workspace 2 — Scene Editor and tile definitions

A scene combines two independent authorable layers in games that support objects: **Ground** (`tiles` + `layout`) and **Objects** (`object_tiles` + `object_layout`). Battlefield uses both. Other games may use only Ground.

### What a tile definition contains

DAT declarations are ordered; **tile ID = one-based position in `tiles.dat`**, not a separately persisted UUID. `layout.dat` contains `(x, y, tile_id)` positions. Renaming or reordering an already-placed definition is protected by `butterfly/scene_tile_sets.py` because it could reinterpret existing maps.

```text
===>
Name: Wheat;
Description: Wheat field;
Color: wheat;
Value: 100;
Bonuses:
#Level_1
+Tile.NeighboursInGroup(corn).RankUp,
#Level_2
#Level_3
#Level_4
#Level_5
#Level_6
;
<===
```

- `Name`: identifier displayed in the Studio.
- `Color`: **logical neighbour group** (not necessarily visible pixel color).
- `Bonuses`: level-triggered rank effects, levels 1–6; cumulative while the source qualifies.
- `AllNeighbours` affects any immediate hex neighbour; `NeighboursInGroup(name)` filters by the target's `Color` group.
- `RankUp` and `RankDown` are the engine's essential operations; rewards and graphical elevation are separate.

A tile can have **six visual rank frames** without having a bonus on every rank. DAT bonus declarations must use the syntax accepted by `butterfly/engine.py`; `NeighboursOfType` is currently skipped by that implementation, so use supported group targeting.

### Editing the scene

1. Select Ground/Objects layer and a tile from the palette.
2. Inspect its complete six-rank matrix in **Selected tile**.
3. Use **Ground tile definitions / Object tile definitions** to edit DAT text, or the Tile Library/custom tile creation controls.
4. Save the definitions. `Save tile definitions` validates, synchronizes reward placeholders and writes backups.
5. Select a cell with left click; right click selects or attempts placement depending on **Activate placement**.
6. On attempted placement, calculate the full candidate state; commit only if stable. A rejected transaction leaves the original map untouched.

The Tile Library is a reusable authoring catalog, not a runtime dependency. Imports produce local scene definitions. The per-scene `tile_graphics.json` owns graphics selections; **importing DAT does not mean importing a separate engine**. It selects a **finished** spritesheet key, not separate per-rank images. The Studio draws the resulting **map**; artwork creation and spritesheet assembly are external processes (see [asset workflow](#external-art-production-and-sprite-contract)).

### Coordinates and operations

The map uses odd-row horizontal offset hex positions. Immediate neighbours depend on row parity. A brush stroke is one staged transaction, not a sequence of independently committed partial placements (`butterfly/batch.py`). The engine saves tile identities, not computed ranks; ranks are recomputed on load.

### Reader's next steps

- Understand why an apparently valid Road placement can be refused: [Algorithm and cycle](#the-butterfly-effect-algorithm).
- Explore stable, useful adjacency: [Farming example](#worked-example--farming-adjacency).
- Explore movement-only positional combat: [Battlefield example](#worked-example--battlefield-positional-combat).


---

<a id="the-butterfly-effect-algorithm"></a>

## The Butterfly Effect algorithm

**Core principle: one engine, one essential operation (`RankUp`/`RankDown`), many game interpretations.** The same finite rule system represents growing crops, improving cities and shifting positional advantages.

![Engine status flow](engine_flow.svg)

### Verified execution contract

`butterfly/engine.py::calculate_layer(tiles_file, layout_file)` reads DAT definitions and a proposed map. It initializes each tile to **rank 1**, with a maximum of **rank 6**. Each tile contributes rank effects when the tile's rank qualifies for an effect level. Changes can activate/deactivate effects, and **deactivation reverses the previous effect**. The engine processes queued neighbour adjustments, then re-evaluates until no effects remain to apply or an unstable outcome is detected.

Engine results distinguish:

| Engine outcome | Meaning | Editor behavior |
|---|---|---|
| `STABLE` | No more effect activations/deactivations are pending | Commit the proposed layout as one transaction |
| `CYCLE_DETECTED` | The **complete engine key** (ranks **and** active bonus flags) repeats | Reject and retain the original layout |
| `LIMIT_REACHED` | Pass/operation safety cap reached | Reject, without claiming a proven mathematical cycle |
| Error | Invalid or unreadable definition/layout | Reject; diagnose and preserve the original |

The current engine has a 10,000-pass guard and a 1,000,000-operation guard. Its state key contains **both rank values and each bonus's active/inactive status**. Therefore **rank pairs alone are not enough to prove a repeated complete state**.

The term *Butterfly Effect* is the game's design metaphor for sometimes extensive downstream consequences of local interactions; a cascade is not on its own proof of formal mathematical chaos.

### Step-by-step: why a Road tile cannot be placed

The following small **reproducible demonstration** uses **two adjacent tiles** and a deliberately unstable rule set. It is **not** a claim that the current shipped Road definition has these exact effects.

Both tile types have identical effect templates:

```text
#Level_1
+Tile.AllNeighbours.RankUp,
#Level_2
+Tile.AllNeighbours.RankDown,
#Level_3
#Level_4
#Level_5
#Level_6
```

**Step 0 — stable starting world.** One tile (`Field`) sits at `(1,0)`, alone, at rank 1. Its neighbour effects have no target. The map is stable.

**Step 1 — try to place Road.** The candidate adds Road at `(0,0)`. Both are adjacent: rank-1 `RankUp` effects become active and raise the other tile.

**Step 2 — the pair reaches rank 2.** Each source now qualifies for its rank-2 `RankDown` bonus. Applying these effects lowers both neighbours to rank 1.

**Step 3 — rank-2 effects deactivate.** Their previous downward effects are reversed; the ranks rise again. The alternating activation state creates an unstable two-pass cycle.

**Step 4 — cycle detection stops the calculation.** The engine reports `CYCLE_DETECTED` (`cycle_length=2` on this test), and `commit_batch()` refuses the candidate. **The Road was never written into the live layout.**

![Road placement cycle illustrated](road_steps.svg)

> **Important:** The diagram shows rank transitions for readability. The actual engine checks the combined *ranks + active flags* state; two visually identical rank snapshots can have different pending transitions.

#### Reproduce the unstable state

Save the following **two** DAT blocks to a temporary `tiles.dat`; start with `Field` alone, then attempt to insert adjacent Road. The snippets for the two tile types use the same levels shown above.

```python
from pathlib import Path
from butterfly.engine import calculate_layer

result = calculate_layer(Path('tiles.dat'), Path('candidate_layout.dat'))
assert result['status'] == 'CYCLE_DETECTED'
```

In this repository the production path for safe editing is `butterfly/batch.py::commit_batch()`, not a direct write to `layout.dat`. Its candidate evaluation, validation and `os.replace` keep the live single-layer layout intact on rejection. Battlefield two-layer commits use staged files and backups, but **are not crash-atomic across multiple files**.

### Stable ≠ high-ranked

A desired tile may remain rank 1; a map with rank-6 tiles may still become unstable under the chosen rules. Rank is an output of the interactions, **not** a success/failure indicator. For a stable positive cascade see [Farming](#worked-example--farming-adjacency). For unit-removal cascades see [Battlefield](#worked-example--battlefield-positional-combat).

### Reproducible implementation check

Run [`docs/examples_rule_scenarios.py`](examples_rule_scenarios.py) from the repository root:

```bash
python docs/examples_rule_scenarios.py
```

The script uses temporary DAT files or in-memory unit state; it never changes reference games or Studio projects.


---

<a id="worked-example--farming-adjacency"></a>

## Worked example — Farming adjacency

**Status: verified demonstration, not shipped default Farming rules.** The current `games/farming/tiles.dat` defines 12 tile types, but all of its rank bonus level sections are empty. Its seed scene is primarily a **100×100 map / batch-editing stress test**. The following meaningful crop synergy is deliberately added as an authoring example and was tested against `calculate_layer()`.

### Design two compatible crops

| Crop | Group (`Color`) | New bonus | Meaning |
|---|---|---|---|
| Wheat | `wheat` | `#Level_1 +Tile.NeighboursInGroup(corn).RankUp,` | Every adjacent Wheat improves Corn |
| Corn | `corn` | `#Level_2 +Tile.NeighboursInGroup(wheat).RankUp,` | Corn that reaches rank 2 improves adjacent Wheat |

These effects operate on immediate neighbours only, but the **second activation depends on the first**. A more distant tile can therefore benefit indirectly.

![Causal steps of crop synergy](farming_steps.svg)

### Three tested configurations

**Step 1 — Wheat alone** at `(0,0)`: no matching target. Wheat remains **rank 1**.

**Step 2 — add Corn** at `(1,0)`: Wheat's rank-1 bonus raises Corn to **rank 2**; the newly activated Corn rank-2 bonus raises Wheat to **rank 2**. Stable result: `[Wheat R2] — [Corn R2]`.

**Step 3 — add second Wheat** at `(2,0)`: both Wheat tiles are neighbours of Corn in the same even row. Both boost Corn, which reaches **rank 3**; Corn's rank-2 bonus boosts both Wheat tiles to **rank 2**. Stable result: `[Wheat R2] — [Corn R3] — [Wheat R2]`.

The final ranks are **computed**, not hard-coded in the layout. Removing a Wheat can reduce Corn's rank again: this is **reversible interaction**, not XP accumulation.

### How to author and inspect this in Studio

1. Create a test scene or copy the Farming project, never edit `games/farming` as your working project.
2. Select **Ground tile definitions**, locate Wheat and Corn, add the two bonus lines above to the respective levels, and save definitions.
3. Place Wheat, then Corn, then Wheat at adjacent coordinates. Observe the six-rank inspection matrix and the ranks after each stable commit.
4. Remove one Wheat, re-evaluate and observe the reversal.
5. If a rule variation oscillates, the editor should reject that stroke and leave the previous world intact.

**Rendering:** Farming sprite assignments are independent of these rules (`tile_graphics.json`: `farming/wheat`, `farming/corn`). The sprite frame changes with the rank calculated by the engine, **not** with the specific neighbour combination.

![Real sprite frames from the shared assets library](images/real_sprite_samples.png)

### Test evidence

This rule pair was evaluated with the repository's Python engine and the three layouts above, producing `STABLE` ranks `(1)`, `(2,2)`, `(2,3,2)` respectively. This is an illustrative **new** rule set; do not copy the expected outputs into documentation about the shipped default Farming DAT.

### Reproducible implementation check

Run [`docs/examples_rule_scenarios.py`](examples_rule_scenarios.py) from the repository root:

```bash
python docs/examples_rule_scenarios.py
```

The script uses temporary DAT files or in-memory unit state; it never changes reference games or Studio projects.


---

<a id="worked-example--battlefield-positional-combat"></a>

## Worked example — Battlefield positional combat

Battlefield is a strong illustration of Butterfly Effect mechanics because **a unit moves; its relative position changes the rank bonuses that it receives and projects**. The current system does not need an attack button, per-turn damage accumulation, hit points, or a projectile simulator to resolve the combat.

#### Implemented rules (`butterfly/combat.py`)

- Units have a fixed movement allowance from their DAT `Movement` field. Distance is calculated on the odd-row hex grid.
- Each living unit's initial rank is **1** whenever a formation is recalculated. Rank depends on the **currently adjacent aura sources**, not on an accumulated XP bar.
- Aura effects are `RankUp` or `RankDown` against ally/enemy/faction groups at distance **1**.
- A unit at computed rank **0 or below is eliminated**. After removal, all remaining units' ranks and auras are recalculated; this can create additional casualties.
- **Entry lethality:** on movement, hostile incoming auras are checked **before the moving unit emits its aura**. An immediately fatal move does not allow a final attack.
- Previewing a destination runs the same move evaluator on copies and marks fatal moves; it must not mutate real game state.
- A non-lethal repeating aura cycle is resolved conservatively by the combat evaluator; this is **not identical** to `engine.calculate_layer` returning `CYCLE_DETECTED` for a DAT layout.

### Stepwise causality (illustrative placement)

![Three-stage positional combat](combat_steps.svg)

**Step 1 — protected line.** A blue unit next to a friendly Medic receives **+1**. A nearby hostile Soldier supplies **−1**. The blue unit's rank is `1 + 1 − 1 = 1`: alive.

**Step 2 — move the Medic.** The Medic moves beyond aura distance; the blue unit loses its protection while remaining next to the hostile Soldier. Its rank becomes `1 + 0 − 1 = 0`: eliminated.

**Step 3 — remove and recalculate.** The fallen unit no longer occupies the Object layer or projects its own aura. If it previously strengthened another friendly unit, that other unit may also become vulnerable; keep removing casualties and recalculating to stability.

**The attack is the resulting *positional relationship*, not a separately invoked attack action.** This example illustrates the algorithm, not a fixed setup in the shipped sample Battlefield scene.

### Authoring auras

The newer rule syntax is embedded in the unit's DAT block:

```text
#Level_1
+Tile.NeighboursInGroup(Friendly).RankUp,
#Level_2
+Tile.NeighboursInGroup(Enemy).RankDown,
```

`butterfly/combat.py::definitions()` also interprets older `Effect:` declarations as **rank-1 immediate-neighbour** compatibility auras. Old `Effect: TARGETED ...` / wider range numbers in sample files must **not** be interpreted as ranged attacks by the current combat implementation. This distinction matters especially in `games/battlefield/object_tiles.dat`.

### State and rendering

The Object layer is stored in `object_layout.dat`; `active_objects.dat` tracks each unit's unique identity, faction and calculated rank. Ownership selects blue/player or red/enemy sprite variants. Destroyed units may leave **presentation-only remains** drawn below living units, never as extra occupying objects. Scene ground and object data remain separate.

Read `butterfly/combat.py`, `butterfly/battlefield.py`, `butterfly/active_objects.py`, `butterfly/unit_remains.py` and `butterfly/game_test_ui.py` together when changing combat.

### Reproducible implementation check

Run [`docs/examples_rule_scenarios.py`](examples_rule_scenarios.py) from the repository root:

```bash
python docs/examples_rule_scenarios.py
```

The script uses temporary DAT files or in-memory unit state; it never changes reference games or Studio projects.


---

<a id="graphics-assignment-and-map-rendering"></a>

## Graphics assignment and map rendering

**Graphics boundary:** The Studio renders **maps**, never individual pieces of tile artwork. It reads completed spritesheets as-is; it does not model, paint, retouch, resize, re-export or assemble their frames. Artwork is produced independently and copied into the shared `assets/` catalog. The game runtime consumes the same finished graphic contract.

**Artwork is a presentation resource, not a rule.** A DAT tile type can change its assigned artwork without changing rank propagation. Conversely a graphic frame is selected **by computed rank**, never used to calculate rank.

### Source art vs. runtime assets

The logical hex is a **fixed, regular, two-dimensional background/grid cell**. It is not a 3D platform, not part of a Blockbench building model, and does **not rotate when a model or virtual camera rotates**. An object is rendered separately with transparent pixels; the map renderer composites it over the fixed hex. This is an **architectural target** for the high-resolution art pipeline; the current 50×60 Qt renderer remains the implementation baseline described below.

The artist’s editable source (`.bbmodel`, `.blend`, layered image, etc.) is **not** a Studio input. Only a completed horizontal PNG strip is a Studio/runtime asset. Keep temporary per-state renders outside the shared assets directory.

### Where sprites live

```text
assets/
  terrain/forest_ranks.png
  farming/wheat_ranks.png
  city/<tile>_ranks.png
  units/soldier_player_ranks.png
  units/soldier_enemy_ranks.png
...
studio_projects/<project>/scenes/<scene>/
  <...>_tiles.dat       logical tile names and rank effects
  tile_graphics.json    maps tile name → shared sprite key
```

`butterfly/asset_catalog.py::load_sprite_paths()` recursively discovers `*_ranks.png` below the shared root and turns a relative path such as `terrain/forest_ranks.png` into the **qualified key** `terrain/forest`. It ignores `archive` directories and rejects duplicate qualified keys. A sprite belongs to the shared library; a scene references its key, not the contents of another game's DAT.

Typical `tile_graphics.json` assignment:

```json
{
  "ground": {"Wheat": "farming/wheat", "Corn": "farming/corn"},
  "objects": {"Soldier": "units/soldier"}
}
```

Use `butterfly/custom_tiles.py::set_graphic` to persist the per-scene mapping, and `sprite_for` to look it up. The running renderer in `main.py::LayoutImage.sprite_key` resolves scene overrides, then legacy group aliases, then `terrain/default`. Qualified keys prevent accidental collisions between similarly named graphics.

### Current sprite contract (do not confuse with prototype art)

- Production renderer constants in `main.py`: `TILE_W=50`, `TILE_H=60`, `STEP_Y=45`, `ODD_OFFSET=25`.
- One tile type uses **one `*_ranks.png` file**; the six normal rank frames are laid out **horizontally**: source rectangle `((rank−1)*50, 0, 50, 60)`.
- The Qt loader currently accepts images **60 px high and 300 or 350 px wide**. The optional seventh frame (if present) is used for defeated unit remains in Battlefield. **Do not claim arbitrary frame counts or named extra states are implemented:** those need explicit schema/loader/renderer changes. The six logical ranks remain unchanged.
- The larger **3× Temple prototype** is an art direction experiment, **not wired into this 50×60 production renderer**. It would require deliberate renderer/anchor/sprite-contract changes.
- An editor setting can render rank elevation at **0.0–3.0 px per rank**; this affects drawing only, not terrain geometry or rank results.

![Actual existing source sprites — never concept art](images/real_sprite_samples.png)

### Draw order — verified in `main.py::LayoutImage.redraw()`

1. Render the prebuilt map/grid background and base coordinate layer.
2. Sort **ground tiles by `(y, x)`** and draw the computed rank's sprite frame; optional elevation creates shaded front sidewalls and raises the sprite visually.
3. Draw Battlefield **casualty remains** below living units, using the optional seventh frame.
4. Draw ground placement previews (visually elevated where applicable).
5. Sort **object tiles by `(y, x)`** and draw their sprite frames at the ground's displayed top surface. Active unit identity/faction can choose player/enemy variants; transparent pixels are composited naturally.
6. Draw object placement previews.
7. Draw tactical overlays **last** (movement destinations, dangerous targets, active unit, selected target), then the ordinary cell-selection outline if applicable.
8. Apply zoom to the composed bitmap; **zoom does not re-run the rules engine**.

`butterfly/rendering.py` contains helper functions for faction sprite selection and an object render-mode classifier. Do not assume every declared helper is used as an explicit draw branch: inspect `main.py::redraw()` for the actual render behavior.

### Model ↔ pixel geometry

The logical hex grid is an **odd-row offset arrangement**, with `(x, y)` origin `x*50 + (y%2)*25, y*45`. The current 50×60 artwork approximates a point-top hex grid; a mathematically exact higher-resolution hex/perspective system is a **future renderer migration**, not an already completed asset upgrade.

Keep the **logical tile footprint fixed** for every rank. The ground image is an independent 2D layer; changing the building perspective must not rotate or reshape the hex. Buildings may eventually extend above the logical hex in separate transparent image space, but that implies new anchor and occlusion logic. Never silently drop a 150×240 prototype into a 50×60 production atlas.

### Changes to make together

When editing the asset pipeline, check all of `asset_catalog.py`, `custom_tiles.py`, `main.py` (loader, `sprite_key`, `redraw`), `studio_map_editor.py` (preview crop), `rendering.py`, `unit_remains.py`, and related tests. Validate the alpha channel, crop order, identical footprint, empty-cell overlays, and player/enemy faction variants.

### External production workflow (not a Studio feature)

The **implemented stand-alone builder** lives at [`tools/sprite_builder/`](../tools/sprite_builder/README.md). Its input is `input/back.png` (one fixed 2D hex) plus `input/frames/1.png` through `6.png` (six transparent foreground frames, identically sized). An optional `7.png` may be produced, but renderer support for its meaning is specialized. Run `python build.py -n temple_city` within the helper directory, then copy `result/temple_city_ranks.png` into the existing `assets/<category>/` library and assign its qualified key.

The helper composites the same 2D hex below **each** object PNG before joining the frames. Thus the source 3D model never includes the hex, although the **final one-file runtime spritesheet contains the composited background**. The Studio does not compose or edit tile art; it consumes completed PNG strips and renders maps. Do not double-render the hex beneath the finished frame.

For v0.6.8, keep each output frame 50×60 and use six frames (or the seventh special case for unit remains). Large/tall art and arbitrary semantic extra frames await renderer upgrades. See [External art production & sprite contract](#external-art-production-and-sprite-contract).


---

<a id="external-art-production-and-sprite-contract"></a>

## External art production and sprite contract

> **Contract:** **One tile type → one finished PNG spritesheet.** The **Studio renders maps, not tile art**. The game runtime and the Studio both consume the same ready-made assets. Graphics creation, 3D modelling, texturing, frame rendering and strip composition are **outside** the Studio.

This is a **tool-independent hand-off**: a new artist can recreate the entire `assets/` library in Blockbench, Blender, Krita, Aseprite or another application without changing game rules or the Studio. The only requirement is to meet the exported sprite contract.

### Ownership and boundaries

| Responsibility | Owner | Output / input |
|---|---|---|
| Build 3D or 2D artwork, choose style and camera | External artist/tool | Editable model or layered sources |
| Render each rank and optional visual state | External art pipeline | Temporary transparent PNG frames |
| Check alignment and combine frames | Optional stand-alone helper or image editor | **One horizontal PNG** per tile type |
| Maintain final graphics library | Asset maintainer | `assets/<category>/<name>_ranks.png` |
| Assign graphics to logical tile definitions | Studio Scene Editor | `scenes/<scene>/tile_graphics.json`: `tile name → sprite key` |
| Calculate ranks / interactions | Python Butterfly engine | Logical game state; **no artwork modification** |
| Composite a game map from finished PNGs | Studio map renderer / future web runtime | Rendered scene, overlays and units |

```mermaid
flowchart LR
    A[Artist's choice of tool] --> B[Aligned transparent state renders]
    B --> C[External spritesheet helper]
    C --> D[One finished PNG per tile type]
    D --> E[Shared assets directory]
    E --> F[Studio: choose sprite key]
    E --> G[Published game package]
    F --> H[Studio renders maps]
    G --> I[Browser runtime renders maps]
```

### The hex and the building are independent

- **Ground:** a fixed, regular **2D hexagonal cell/background**. It belongs to the art-composition stage and logical map footprint, **not** the 3D object. Its footprint and orientation do not change with rank, building style, model rotation or camera angle.
- **Object:** a building, unit or decorative graphic with a transparent background. Model and render it **without** the hex; keep a common contact/anchor point across ranks.
- **Composite:** the external helper layers the hex and the object into each final spritesheet frame. The current map renderer consumes that finished composited frame, then draws appropriate highlights/cursors/interaction overlays. Tall structures may extend above the ground cell, subject to renderer anchor/overlap support.

An artist does **not** need to reproduce the ground hex in Blockbench; supply it once as `input/back.png` instead. A camera rotation affects the 3D building render only; it must never rotate the background hex.

### Production sprite strip

The **existing** production convention is a single horizontal `*_ranks.png` file per tile type, with six ordered rank frames:

```text
assets/city_builder/temple_ranks.png
┌────────┬────────┬────────┬────────┬────────┬────────┐
│ rank 1 │ rank 2 │ rank 3 │ rank 4 │ rank 5 │ rank 6 │
└────────┴────────┴────────┴────────┴────────┴────────┘
```

**The current code contract is narrower than the long-term design:**

| Feature | Current v0.6.8 implementation | Direction / planned work |
|---|---|---|
| Asset files | One `*_ranks.png` per sprite key, shared `assets/` | **Retain one file per tile type** |
| Source frame size | 50 × 60 px | High-resolution frames (for example 150 × 240 px), requiring explicit renderer and anchor migration |
| Strip layout | 6 horizontal rank frames; image width 300 px | Same ordered strip |
| Extra frame | Optional 7th 50 × 60 frame in a 350 × 60 strip, used for Battlefield defeated-unit remains | Named states such as `destroyed` for more tile classes, and further visual states; **not yet general-purpose** |
| General frame mapping | Frame choice by numeric rank; special-case unit remains | Explicit state-to-frame metadata, validation and renderer support **not implemented yet** |
| Background | Current Qt renderer uses fixed 50×60 tile graphics | Strict mathematical 2D hex ground with separate, potentially taller object sprites; **requires further integration** |

**Compatibility warning:** Do not put a 150×240-per-frame sheet directly into the current `assets/` folder and assume it will work. The production loader and crop logic currently expect a 60-pixel-high image that is 300 or 350 pixels wide. Larger experimental Temple renders remain outside the production format until an intentional code migration.

**Important distinction:** The logical rank system can remain six-level even when the sprite contains a `destroyed` frame (or further purely visual states). Extra art frames do not add rank levels or change the engine algorithm.

### Minimal external spritesheet builder (implemented, optional BKM)

The repository includes a **small independent utility** under `tools/sprite_builder/`. This script is outside Studio and optional: an artist using any other tool may deliver the same one-file output. It makes no changes to game rules or graphics.

```text
tools/sprite_builder/
  build.py
  requirements.txt
  input/
    back.png                  # optional fixed 2D hex background
    frames/
      1.png                   # rank 1 transparent foreground; may be the only supplied frame
      2.png                   # rank 2
      3.png
      4.png
      5.png
      6.png                   # rank 6
      7.png                   # optional only where the renderer supports it
  def_pack.png                # bundled default hex background
  result/
    temple_city_ranks.png
```

The artist may supply a fixed hex image as `back.png` and any subset of numbered transparent frame images. Missing images are filled using the most recent available frame; absent `back.png` falls back to the bundled `def_pack.png`. This is an optional **BKM (Best Known Method)**, not a required art pipeline. The builder composites `back.png` below **every** numbered image and joins the finished frames horizontally. The hex remains a 2D constant: the Blockbench/Blender model contains **no hex** and changing the camera cannot rotate it.

```bash
cd tools/sprite_builder
python -m pip install -r requirements.txt
python build.py -n temple_city
```

Output: `result/temple_city_ranks.png`. The suffix `_ranks.png` is deliberate: the current asset discovery code requires it. Place the compatible finished file in the existing `assets/<category>/` folder and assign the corresponding qualified key from Scene Editor. **No intermediate images or external art dependencies belong in the distributed game or Studio.**

#### Builder rules — forgiving defaults

- The builder produces **at least six frames**. `1.png` alone is repeated across all six rank slots; `1.png`–`4.png` produces `1,2,3,4,4,4`. Nonconsecutive frames such as `1.png` and `4.png` are accepted and expanded to `1,1,1,4,4,4`. If the first frame is missing, the earliest numbered frame fills initial slots. If **none exist**, all six frames contain only the background.
- `input/back.png` is optional; `input/frames/back.png` is accepted as an alternative. The supplied **`def_pack.png`** is the permanent fallback when neither is present.
- Additional numbered frames (7, 8, …) are preserved in order with the same gap-filling rule, but their semantic meanings are defined only by runtime support.
- All actual foreground images must match the selected background's dimensions. Corrupt images or incompatible dimensions are still errors; missing files are **not**.
- The builder never trims, scales, rotates, changes colors or adjusts anchor positions. It composites the selected background under each frame, and writes a single `result/<name>_ranks.png` file.
- **Current renderer compatibility:** 50×60 images, six normal frames; the seventh frame is only handled in the existing Battlefield defeated-unit case. Larger images and arbitrary special states remain future work.
- The final spritesheet already contains the same 2D ground hex in each frame; the map renderer must not independently draw a second complete background hex over it.

This utility is deliberately a **BKM**, not a mandatory tool. Any artist and any image editor may produce the same conforming spritesheet. See [`tools/sprite_builder/README.md`](../tools/sprite_builder/README.md).

### How Studio discovers and assigns the finished file

Actual v0.6.8 code:

- `butterfly/asset_catalog.py::load_sprite_paths()` recursively discovers `assets/**/*_ranks.png` and derives a qualified key by removing `_ranks.png`. For example, `assets/city_builder/temple_ranks.png` becomes `city_builder/temple`.
- `butterfly/custom_tiles.py::set_graphic()` writes the mapping into a scene-owned `tile_graphics.json` (`ground` / `objects` sections). The key refers to the **shared graphic only**, never to another game's DAT or to a source model.
- `main.py::LayoutImage` resolves the mapping and crops the appropriate frame from the final PNG. **It does not generate, improve or change the source image.** See [Graphics & current draw order](#graphics-assignment-and-map-rendering).
- The web game runtime should honor the same definition/asset boundary; the **currently exported web package is metadata-only**, not yet a playable renderer.

Example assignment:

```json
{
  "ground": {"Temple": "city_builder/temple"},
  "objects": {}
}
```

### Future extensible state contract (proposal, not current schema)

To support an open-ended set of frames without changing the **one PNG per tile type** rule, the renderer could eventually understand a manifest describing frame width/height, a fixed anchor and mappings from semantic states to frame indices. Such a manifest **is not currently consumed by the Studio**; do not add a required `.meta.json` file to production assets until code/schema support is agreed and implemented. Keep optional metadata at catalog or package level rather than requiring another file per tile type.

A possible future state mapping would contain `rank_1`…`rank_6`, optionally `destroyed`, followed by any new named states. Exactly how those mappings are stored remains an open implementation decision.

### Acceptance checklist for an asset replacement

- [ ] Exactly one runtime sprite PNG for each qualified tile-type key.
- [ ] Six normal rank frames appear in the defined order; extra frames only where the **running renderer** supports them.
- [ ] Each frame uses the same size, camera, alignment and ground contact point.
- [ ] Transparent areas remain transparent; artwork never contains the independent ground hex.
- [ ] The logical hex footprint does not rotate or change when the 3D model changes.
- [ ] Alpha, pixel dimensions, file path and `_ranks.png` naming meet the **current** loader's requirements.
- [ ] The scene's graphic key resolves in `assets/` and all ranks are checked on a real map.
- [ ] The source tool, intermediates and assembly utility are **not** imported into or required by Studio/runtime.

**Design rule:** *Any artist, any tool. Optional `back.png` + any numbered object PNGs (with `def_pack.png` and frame repetition as defaults) → one finished spritesheet per tile type. The Studio renders maps, not artwork.*


---

<a id="workspace-3--test-game-and-validation"></a>

## Workspace 3 — Test Game and validation

The Studio's **Test Game** workspace executes local play/test actions against the same game definitions and shows the resulting rank values. Battlefield additionally supports turn order, movement preview, enemy danger destinations and positional aura elimination. The Test Game is **not** the exported browser game.

### Test a rank-dependent rule

1. Prepare a **copy** of a game definition in `studio_projects/`.
2. Define effects in the Scene Editor and save them.
3. Test a single stable tile placement; record the initial and resulting ranks.
4. Test the interaction with a second tile and a third that triggers a downstream activation.
5. Test **reversal**: remove one of the contributing tiles and ensure formerly granted ranks are reduced accordingly.
6. Test instability: a deliberately oscillating rule must return `CYCLE_DETECTED` and leave the previous map unchanged.
7. Test rejection with a brush stroke: any failure rejects **the whole batch**, never part of it.

### Regression and verification

```bash
python -m pytest -q
python -m compileall -q butterfly studio.py main.py
```

Relevant modules and test families: `test_python_engine.py`, `test_batch.py`, `test_farming.py`, `test_combat_v066.py`, `test_rendering_v058.py`, `test_shared_assets_v060.py`, `test_web_export_v068.py`. Some Qt tests require PySide6 and a display/offscreen platform; a unit test pass is not a substitute for a real OS/UI smoke test.

**Status distinctions:**

- Engine `STABLE`: acceptable candidate calculation.
- Engine `CYCLE_DETECTED`: bad interaction under current rules; preserve original.
- Engine `LIMIT_REACHED`: unresolved within bounded evaluation; preserve original.
- Battlefield `resolve`: recompute auras, remove casualties, repeat; it has its own cycle handling.

### Invariants worth protecting

- `games/` remains read-only reference material.
- One atomic candidate means one complete calculation, not per-cell commits during painting.
- Graphics and rewards do not modify rank propagation.
- The Object layer remains logically independent of the Ground layer, even when rendered on top of it.
- Computed ranks are outputs; DAT layout stores IDs and coordinates, not permanent rank counters.


---

<a id="workspace-4--game-build-and-deployment"></a>

## Workspace 4 — Game build and deployment

**Key boundary:** The Studio **produces** a game. It is **not part of the player's runtime**. The fourth Studio tab offers **Validate project**, **Export source ZIP**, and the current **Standalone Web Export** workflow.

![Authoring → output → browser](architecture.svg)

### Two export artifacts — do not confuse them

| Artifact | Contents | Intended audience |
|---|---|---|
| **Source project ZIP** | Editable Studio project/source material | Another designer/developer |
| **Standalone Docker/Web ZIP** | Selected project definitions, shared artwork, Python metadata server and static frontend | Deployment operator / future player |

The current web-export module is `butterfly/web_export.py`. It selects **one or more** Studio projects, extracts metadata from `project.json`, `scene.json` and `game.json`, copies the selected projects as inert data, copies the shared asset library, and stages a standalone `butterfly-web/` directory.

### What the v0.6.8 exported bundle contains

```text
butterfly-web/
  Dockerfile             python:3.12-slim, non-root user
  compose.yaml           localhost-bound host port by default
  .env.example           host / port values
  server.py              Python standard-library HTTP server
  web/
    index.html           game metadata cards / launch placeholders
    style.css
    app.js
    assets/               copied shared graphics
  data/
    catalog.json         site info + game and scene metadata
    games/<game_id>/      copied selected game/project definitions
```

> **Implementation correction:** the deployed v0.6.8 skeleton uses Python's **`http.server.ThreadingHTTPServer`**, **not FastAPI**. FastAPI/WebSockets were discussed as possible future technologies but are not part of this export.

### Quick start

From the extracted `butterfly-web/` directory:

```bash
docker compose up --build
## browser: http://localhost:8000  (or the configured export port)
```

Without Docker:

```bash
python server.py
```

Provided routes: `GET /` (HTML), `GET /api/catalog` (JSON metadata), `GET /health` (status). `POST` returns **405**; launching games is **deliberately disabled**. The `target_server` field is metadata only; **no remote connection or deployment is performed**.

Docker is a **server distribution** mechanism; a remote end user needs only a supported browser. `compose.yaml` binds `127.0.0.1` by default. Public hosting would require explicit networking, a TLS reverse proxy, security review and deployment configuration. No currently implemented gameplay session engine is included in the web ZIP.

### Proposed playable runtime (not implemented yet)

```mermaid
sequenceDiagram
    participant Browser as Browser / JS Canvas
    participant API as Python game runtime
    participant Rules as Butterfly engine
    Browser->>API: POST /api/sessions {game_id}
    API-->>Browser: session_id + initial state
    Browser->>API: POST /api/sessions/{id}/actions
    API->>Rules: validate and evaluate candidate
    Rules-->>API: stable state / rejected action
    API-->>Browser: updated authoritative state
    Note over Browser,API: Future WebSocket push for remote opponents
```

**Future model:** `Game Definition` ≠ `Game Session` ≠ `Player` ≠ `Game Action`. The server is **authoritative** and checks moves; the browser renders sprites and sends input. Support local play and optional online server hosting with the same player-facing frontend. Multiplayer, lobbies, authentication, persistent sessions and WebSocket synchronization are **open options, not current requirements**.

### Packaging rules

- **Never ship** `studio.py`, PySide6 or editing controls in the end-user runtime.
- Copy **only selected games**, their declared dependencies and the runtime/frontend resources.
- Do not pretend metadata pages implement actual game launching.
- Keep deployment secrets out of game manifest files and ZIP archives.
- Preserve a stable frontend ↔ backend action/state contract before adding multiplayer.


---

<a id="contributor-development-checklist"></a>

## Contributor development checklist

When joining the project, begin by running the tests and reproducing the three documented scenarios. Then identify whether a proposed change affects (a) DAT tile semantics, (b) map/transaction rules, (c) current Qt rendering, (d) external art assets, or (e) exported player runtime. Keep changes within their owning component; test boundary contracts and do not silently turn a planned feature into a claimed production feature.

**External tooling is intentionally decoupled:** A network topology / Docker Compose lab is a separate test-tool project, only temporarily co-located with the Studio repository during early development. It is not part of the Studio application or its public game runtime. The simple sprite builder is likewise optional; it does not manage or clean an artist's `input/frames/` files, which may intentionally mix artwork from different tools. Its inputs remain after every run.

**Version/context note (27 November 2026):** Later discussions propose numbered `-bg 1`…`24` and custom `-bg myback.png` selection for the external tile builder, and optional named visual frames beyond the six ranks. Those are not evidence that the v0.6.8 Studio itself already supports these options; verify the external helper's own version separately. In this source bundle, the included helper and renderer remain governed by their actual code.

**Design maxim:** *Author once. Package independently. Play anywhere.*
