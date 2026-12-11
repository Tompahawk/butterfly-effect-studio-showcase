# Sprite Composer — optional helper

The Sprite Composer is a **tiny external utility** for preparing Studio-compatible spritesheets.

It is intentionally separate from the Studio runtime. Its role is simple:

1. take one fixed hex background,
2. combine it with numbered transparent foreground frames,
3. output one finished spritesheet.

## Folder structure

```text
sprite_composer/
  build.py
  def_pack.png
  input/
    back.png
    frames/
      1.png
      2.png
      ...
  result/
```

## Usage

```bash
python -m pip install -r requirements.txt
python build.py -n forest_variant
```

The result is written as `result/<name>_ranks.png`.

## Notes

- Missing numbered frames are filled by repeating the nearest earlier one.
- The helper is optional. Artists may use any external toolchain.
- The current script expects 128×128 input frames and produces a Sprite Standard v2 compatible sheet.
