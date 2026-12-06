"""Render the profile header as two SVGs (light, dark) with every glyph as a path.

GitHub serves README images through a proxy and SVGs can't load web fonts, so text is
shaped with HarfBuzz and drawn as outlines.

Usage: python make-header.py <fonts-dir> <out-dir>   (needs uharfbuzz and fonttools)
The fonts dir holds static IBM Plex Sans instances: plex-latin-400.ttf and plex-latin-600.ttf.
"""
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])

FACES = {"600": "plex-latin-600.ttf", "400": "plex-latin-400.ttf"}
_cache = {}


def face(key):
    if key not in _cache:
        path = FONTS / FACES[key]
        _cache[key] = (hb.Font(hb.Face(hb.Blob.from_file_path(str(path)))), TTFont(path))
    return _cache[key]


def shape(text, key, size):
    """Return (path_d, width) for text at size, origin at the baseline start."""
    hbfont, tt = face(key)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": True})
    glyphs, order = tt.getGlyphSet(), tt.getGlyphOrder()
    scale = size / tt["head"].unitsPerEm
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        # Font units are y-up; SVG is y-down.
        tp = TransformPen(pen, (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale))
        glyphs[order[info.codepoint]].draw(tp)
        x += pos.x_advance
    return pen.getCommands(), x * scale


W, H = 1280, 224
PAD = 8
RULE_Y = 194

# (text, weight, size, baseline y, align, colour role)
ROWS = [
    ("Mushtak Altmemy", "600", 70, 96, "start", "text"),
    ("Software developer", "400", 30, 150, "start", "muted"),
    ("Backend · Mobile apps · Developer tools", "400", 24, 150, "end", "muted"),
]

THEMES = {
    "light": {"text": "#1b1b1a", "muted": "#696966", "line": "#e2e1dc", "accent": "#a8853f"},
    "dark": {"text": "#e9e8e4", "muted": "#9c9b96", "line": "#3a3a37", "accent": "#c9a45c"},
}


def build(theme):
    c = THEMES[theme]
    parts = []
    for text, weight, size, y, align, role in ROWS:
        d, w = shape(text, weight, size)
        x = PAD if align == "start" else W - PAD - w
        parts.append(f'<path transform="translate({x:.1f} {y})" fill="{c[role]}" d="{d}"/>')
    parts.append(f'<rect x="{PAD}" y="{RULE_Y}" width="{W - 2 * PAD}" height="1.5" fill="{c["line"]}"/>')
    parts.append(f'<rect x="{PAD}" y="{RULE_Y - 0.75}" width="56" height="3" fill="{c["accent"]}"/>')
    body = "\n  ".join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="t">\n  <title id="t">Mushtak Altmemy, software developer</title>\n'
        f"  {body}\n</svg>\n"
    )


OUT.mkdir(parents=True, exist_ok=True)
for theme in THEMES:
    (OUT / f"header-{theme}.svg").write_text(build(theme), encoding="utf-8")
    print(theme, (OUT / f"header-{theme}.svg").stat().st_size, "bytes")
