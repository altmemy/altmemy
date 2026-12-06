"""Render the profile header as two SVGs (light, dark) with every glyph as a path.

GitHub serves README images through a proxy and SVGs can't load web fonts, so text is
shaped with HarfBuzz (correct Arabic joining and marks) and drawn as outlines.

Usage: python make-header.py <fonts-dir> <out-dir>   (needs uharfbuzz and fonttools)
"""
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(sys.argv[1])  # IBM Plex Sans (static 400/600), IBM Plex Sans Arabic, Amiri
OUT = Path(sys.argv[2])

FACES = {
    "latin-600": "plex-latin-600.ttf",
    "latin-400": "plex-latin-400.ttf",
    "arabic-600": "font-arabic-600-normal-arabic-a1d4c6636a9f8161.ttf",
    "arabic-400": "font-arabic-400-normal-arabic-f5a2d681e1d55986.ttf",
    "amiri": "font-wordmark-400-normal-a428853bad9a5594.ttf",
}
_cache = {}


def face(key):
    if key not in _cache:
        path = FONTS / FACES[key]
        blob = hb.Blob.from_file_path(str(path))
        _cache[key] = (hb.Font(hb.Face(blob)), TTFont(path))
    return _cache[key]


def shape(text, key, size, rtl=False):
    """Return (path_d, width) for text at size, origin at the baseline start."""
    hbfont, tt = face(key)
    upem = tt["head"].unitsPerEm
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    if rtl:
        buf.direction, buf.script, buf.language = "rtl", "Arab", "ar"
    hb.shape(hbfont, buf, {"kern": True, "liga": True})
    glyphs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gx = (x + pos.x_offset) * scale
        gy = pos.y_offset * scale
        # Font units are y-up; SVG is y-down.
        tp = TransformPen(pen, (scale, 0, 0, -scale, gx, -gy))
        glyphs[order[info.codepoint]].draw(tp)
        x += pos.x_advance
    return pen.getCommands(), x * scale


W, H = 1280, 300
PAD = 8

# (text, face, size, baseline y, align, colour role)
ROWS = [
    ("Mushtak Altmemy", "latin-600", 70, 104, "start", "text"),
    ("مشتاق التميمي", "arabic-600", 64, 104, "end", "text"),
    ("Software developer", "latin-400", 30, 158, "start", "muted"),
    ("مطور برمجيات", "arabic-400", 30, 158, "end", "muted"),
    ("Backend · Mobile apps · Developer tools", "latin-400", 23, 262, "start", "muted"),
    (["الأنظمة الخلفية", "تطبيقات الجوال", "أدوات للمطورين"], "arabic-400", 23, 262, "end", "muted"),
]
RULE_Y = 212

THEMES = {
    "light": {"text": "#1b1b1a", "muted": "#696966", "line": "#e2e1dc", "accent": "#a8853f"},
    "dark": {"text": "#e9e8e4", "muted": "#9c9b96", "line": "#3a3a37", "accent": "#c9a45c"},
}


def shape_items(items, key, size):
    """An RTL list joined by middle dots. The Arabic subset has no U+00B7, so the dots
    come from the Latin face; items are laid out right to left in reading order."""
    dot, dot_w = shape(" · ", "latin-400", size)
    runs = []
    for i, item in enumerate(reversed(items)):
        if i:
            runs.append((dot, dot_w))
        runs.append(shape(item, key, size, rtl=True))
    return runs


def build(theme):
    c = THEMES[theme]
    parts = []
    for text, key, size, y, align, role in ROWS:
        if isinstance(text, list):
            runs = shape_items(text, key, size)
        else:
            runs = [shape(text, key, size, rtl=key.startswith("arabic"))]
        w = sum(rw for _, rw in runs)
        x = PAD if align == "start" else W - PAD - w
        for d, rw in runs:
            parts.append(f'<path transform="translate({x:.1f} {y})" fill="{c[role]}" d="{d}"/>')
            x += rw
    # Hairline with a short accent at each end: one per language.
    parts.append(f'<rect x="{PAD}" y="{RULE_Y}" width="{W - 2 * PAD}" height="1.5" fill="{c["line"]}"/>')
    parts.append(f'<rect x="{PAD}" y="{RULE_Y - 0.75}" width="56" height="3" fill="{c["accent"]}"/>')
    parts.append(f'<rect x="{W - PAD - 56}" y="{RULE_Y - 0.75}" width="56" height="3" fill="{c["accent"]}"/>')
    body = "\n  ".join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="t">\n  <title id="t">Mushtak Altmemy · مشتاق التميمي — '
        f"Software developer · مطور برمجيات</title>\n  {body}\n</svg>\n"
    )


OUT.mkdir(parents=True, exist_ok=True)
for theme in THEMES:
    (OUT / f"header-{theme}.svg").write_text(build(theme), encoding="utf-8")
    print(theme, (OUT / f"header-{theme}.svg").stat().st_size, "bytes")
