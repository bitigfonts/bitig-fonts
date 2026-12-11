# Building Bitig

The UFO files in `sources/` are the only editable sources. The fonts in `fonts/` are built from them with
the standard Google Fonts toolchain (gftools builder → fontmake → ufo2ft).

## Requirements

- Python 3.13 (tested with 3.13.15)
- the pinned packages in `requirements.txt`

```
python -m venv venv
venv/bin/pip install -r requirements.txt        # Windows: venv\Scripts\pip install -r requirements.txt
```

## Build

```
sh sources/build.sh
```

This runs `gftools builder sources/config.yaml` and then `sources/add_stat.py`, which adds the STAT table to
the static fonts (fontmake writes STAT only for variable builds). Output: `fonts/ttf/*.ttf`, `fonts/webfonts/*.woff2`.

Build settings (`sources/config.yaml`):

- no autohinting — the fonts are distributed unhinted;
- no overlap removal and no component flattening — outlines are final straight-segment geometry;
- static TrueType and WOFF2 only.

## Reproducibility

`build.sh` sets `SOURCE_DATE_EPOCH` (unless already set), so repeated builds with the pinned
environment produce byte-identical files.

## Checks

Before a release:

```
python scripts/check_outlines.py                 # Stone Carving: on-curve points only; same 504 code points in every UFO and font
fontspector --profile googlefonts fonts/ttf/*.ttf
```

`fontspector` is not in `requirements.txt`; install it separately (https://github.com/fonttools/fontspector).
