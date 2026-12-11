# Bitig fonts

**Version 1.1.0 — released 11 December 2026.** Official website: https://bitigfonts.github.io/

Bitig is an original type superfamily inspired by the carved geometry of Old Turkic (Orkhon) inscriptions,
drawn for contemporary Kazakh, Russian and English. Every glyph is made only of straight segments, as if cut
into stone.

| Family | Styles | Use |
|---|---|---|
| Bitig Orkhon | Light, Regular, Medium, Semibold, Bold | text |
| Bitig UI | Regular, Medium, Bold | interfaces |
| Bitig Monument | Medium, Bold, Black | display |

504 characters per style: Latin and Cyrillic including the full Kazakh alphabet, extended diacritics with
mark positioning, proportional and tabular figures; 351 languages per Hyperglot. Static TrueType and WOFF2, unhinted.

The fonts in `fonts/` are the official 1.1.0 release files, identical to the downloads on the website.

## Repository layout

```
sources/          UFO 3 sources (one per style) and the build recipe (config.yaml, build.sh, add_stat.py)
fonts/ttf         TrueType fonts
fonts/webfonts    WOFF2 fonts
documentation/    family descriptions
scripts/          checks (check_outlines.py)
```

## Building

See [BUILD.md](BUILD.md). In short: `pip install -r requirements.txt`, then `sh sources/build.sh`.

## Design rule: Stone Carving

All outlines consist of straight segments only (on-curve points, no curves). Contributions must keep this rule;
`python scripts/check_outlines.py` verifies it.

## Known limitations

See [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md). Changes: [CHANGELOG.md](CHANGELOG.md).

## License

Copyright (c) 2026, Zhalel Nurushev.

| Files | License |
|---|---|
| Fonts (`fonts/ttf`, `fonts/webfonts`) and font sources (`sources/*.ufo`) | SIL Open Font License, Version 1.1, with Reserved Font Name "Bitig" — [OFL.txt](OFL.txt) |
| Build and check scripts and build configuration (`sources/build.sh`, `sources/config.yaml`, `sources/add_stat.py`, `scripts/check_outlines.py`) | MIT License — [LICENSE-MIT.txt](LICENSE-MIT.txt) |
| Documentation (`*.md`, `documentation/`) | Creative Commons Attribution 4.0 International (CC BY 4.0) — [LICENSE-DOCS.txt](LICENSE-DOCS.txt) |

The build tools installed from `requirements.txt` are third-party software under their own licenses and are not
part of this repository.
