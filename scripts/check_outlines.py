"""Bitig source and font checks (Stone Carving rule and character set consistency).

Copyright (c) 2026 Zhalel Nurushev. MIT License (see LICENSE-MIT.txt).

    python scripts/check_outlines.py            # check sources/*.ufo and fonts/ttf, fonts/webfonts

Checks:
  1. UFO: every contour point is on-curve (no curve/qcurve/offcurve points); straight segments only.
  2. TTF and WOFF2: every glyf point is on-curve; component references exist.
  3. All styles of all families map the same set of Unicode code points (cmap), and UFO = binary.
Exit code 0 when everything passes, 1 otherwise.
"""
import sys
from pathlib import Path

import ufoLib2
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check_ufo(path):
    font = ufoLib2.Font.open(path)
    bad = sorted(g.name for g in font if any(p.type != 'line' and p.type != 'move' for c in g.contours for p in c.points))
    if bad:
        errors.append(f'{path.name}: {len(bad)} glyphs with curve points: {", ".join(bad[:10])}')
    for g in font:
        for comp in g.components:
            if comp.baseGlyph not in font:
                errors.append(f'{path.name}: {g.name} references missing glyph {comp.baseGlyph}')
    return {cp for g in font for cp in g.unicodes}


def check_binary(path):
    font = TTFont(path)
    glyf = font['glyf']
    bad = []
    for name in font.getGlyphOrder():
        g = glyf[name]
        if g.isComposite():
            missing = [c.glyphName for c in g.components if c.glyphName not in glyf]
            if missing:
                errors.append(f'{path.name}: {name} references missing {missing}')
        elif g.numberOfContours > 0 and not all(flag & 1 for flag in g.flags):
            bad.append(name)
    if bad:
        errors.append(f'{path.name}: {len(bad)} glyphs with off-curve points: {", ".join(bad[:10])}')
    return set(font.getBestCmap())


def main():
    ufos = sorted((ROOT / 'sources').glob('*.ufo'))
    bins = sorted((ROOT / 'fonts' / 'ttf').glob('*.ttf')) + sorted((ROOT / 'fonts' / 'webfonts').glob('*.woff2'))
    sets = {}
    for p in ufos:
        sets[p.name] = check_ufo(p)
    for p in bins:
        sets[p.name] = check_binary(p)
    if len(set(map(frozenset, sets.values()))) > 1:
        ref = next(iter(sets.values()))
        for name, s in sets.items():
            if s != ref:
                errors.append(f'{name}: character set differs ({len(s)} vs {len(ref)} code points)')
    n = len(next(iter(sets.values()))) if sets else 0
    print(f'{len(ufos)} UFO, {len(bins)} fonts, {n} code points each')
    for e in errors:
        print('FAIL', e)
    print('OK' if not errors else f'{len(errors)} problem(s)')
    return 0 if not errors and ufos and bins else 1


if __name__ == '__main__':
    sys.exit(main())
