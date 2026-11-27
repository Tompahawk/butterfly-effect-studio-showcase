# Sprite Builder — optional BKM workflow

This **Best Known Method (BKM)** is a tiny, independent artwork assembly utility, **not** a mandatory graphics authoring tool and **not** part of the Studio runtime.

```text
sprite_builder/
  build.py
  def_pack.png          # shipped fallback, always available in this package
  backgrounds/          # packaged color variants, optional via -bg
    back_sage.png
    back_sky.png
    ...                 # 24 ready-made fixed hex backgrounds
  input/
    back.png            # optional fixed 2D hex background
    frames/
      1.png             # optional transparent foreground for rank 1
      2.png             # optional; any remaining numbered frames may be supplied
      4.png             # gaps are allowed
  result/
    temple_city_ranks.png
```

## Usage

```bash
python -m pip install -r requirements.txt
python build.py -n temple_city
python build.py -n temple_city -bg sky
```

The script outputs `result/temple_city_ranks.png`, suitable for copying to the appropriate `assets/<category>/` directory, provided its frame dimensions are compatible with the current Studio renderer.

If `-bg` is used, the script copies the selected packaged background into `input/back.png` first. This keeps the workflow simple for artists: choose a color by name, then build.

## Packaged background keys

`sage`, `mint`, `meadow`, `olive`, `forest`, `jade`, `teal`, `aqua`, `sky`, `azure`, `indigo`, `lilac`, `plum`, `rose`, `coral`, `peach`, `sand`, `amber`, `gold`, `terracotta`, `brick`, `steel`, `slate`, `ice`

## Defaults: missing input is not an error

1. `input/back.png` takes priority; alternatively `input/frames/back.png` is accepted. If neither exists, the **bundled `def_pack.png`** is used.
2. If `-bg <name>` is given and a packaged `backgrounds/back_<name>.png` exists, it is copied to `input/back.png` before assembly. If the name is unknown, the script keeps running and falls back to the normal background lookup.
3. At least **six frames** are always produced. With only `1.png`, it is used for all six ranks. With `1.png` through `4.png`, the fourth image fills ranks 5 and 6. If there are gaps (for example `1.png` and `4.png`), ranks 2–3 repeat `1.png`, and ranks 5–6 repeat `4.png`.
4. If the first supplied number is greater than 1, the earliest existing frame is used for the missing initial ranks. If no numbered files are supplied, six background-only frames are generated.
5. If a frame numbered above 6 exists, the output includes those extra frames too, and any missing numbers are filled as above.
6. Other filenames are ignored. Existing files with unreadable PNG data or incompatible dimensions still produce a clear error: those are invalid inputs, not missing ones.

The builder does **not** scale, crop, reposition, paint or repair supplied art. Every frame is composited over the same 2D hex background, then joined horizontally into **one PNG per tile type**. The Studio renders maps from this finished asset; it never renders or edits tile artwork.

**Current renderer limitation:** the v0.6.8 Studio expects **50×60 px per frame and six rank frames** (with a special seventh frame for defeated units). The builder can create larger or longer strips, but that does **not** mean the current renderer can display them correctly.
