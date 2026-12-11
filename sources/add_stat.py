"""Copyright (c) 2026 Zhalel Nurushev. MIT License (see LICENSE-MIT.txt).

Post-build step: STAT for the static fonts, from each UFO's lib key com.bitigfonts.STAT.
fontmake/ufo2ft write STAT only for variable/designspace builds, so this restores the approved
one-axis-value STAT (wght + ital "Roman", elided fallback "Regular") in fonts/ttf and fonts/webfonts."""
from pathlib import Path
import ufoLib2
from fontTools.ttLib import TTFont
from fontTools.otlLib.builder import buildStatTable

HERE = Path(__file__).resolve().parent
for ufo in sorted(HERE.glob('*.ufo')):
    u = ufoLib2.Font.open(ufo, lazy=True)
    st = u.lib['com.bitigfonts.STAT']
    axes = [{'tag': a['tag'], 'name': a['name'], 'ordering': a['ordering'], 'values': []} for a in st['axes']]
    for v in st['values']:
        d = {'value': v['value'], 'name': v['name'], 'flags': v['flags']}
        if 'linkedValue' in v: d['linkedValue'] = v['linkedValue']
        axes[v['axis']]['values'].append(d)
    ttf = HERE.parent / 'fonts' / 'ttf' / f'{u.info.postscriptFontName}.ttf'
    f = TTFont(ttf)
    buildStatTable(f, axes, elidedFallbackName=st['elidedFallbackName'])
    f.save(ttf)
    w = TTFont(ttf); w.flavor = 'woff2'; w.save(HERE.parent / 'fonts' / 'webfonts' / f'{ttf.stem}.woff2')
    print('STAT', ttf.name)
