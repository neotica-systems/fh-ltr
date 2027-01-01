#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Compile FH-LTR 2016 canonical stroke specification into a static,
FreeType 2.3 / Android 1.6-compatible TrueType font (FHLTR-Regular.ttf).

Design properties:
  - Pure TrueType quadratic simple contours (glyf, zero composites, no variable
    or color tables) so Android 1.6-2.3 FreeType 2.3 + Skia renders cleanly.
  - Only 36 glyphs (.notdef + space + 34 FH-LTR PUA codepoints U+E000..U+E041),
    consuming minimal Skia 16-bit glyph ID budget on NeoticaOS.
  - Combining vowel diacritics (U+E030..U+E034) use zero advance width with
    negative left sidebearing centered over the preceding consonant's advance,
    so combining marks stack centered above consonants without requiring GPOS
    or HarfBuzz shaping.

Requires: python3-fonttools, python3-shapely
"""

import argparse
import json
import os
import sys
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from shapely.geometry import LineString, Point, Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

UNITS_PER_EM = 1000
ASCENT = 900
DESCENT = -200
SCALE = 10.0  # 100x100 SVG viewBox -> 1000 UPM
BASELINE_Y = 86.0
BASE_ADVANCE = 660
PUNCT_ADVANCE = 460
DIACRITIC_Y_LIFT = 35.0


def build_stroke_geometry(strokes, stroke_radius):
    parts = []
    for stroke in strokes:
        if not stroke:
            continue
        pts = [(float(p[0]), float(p[1])) for p in stroke]
        if len(pts) == 1:
            parts.append(Point(pts[0]).buffer(stroke_radius, quad_segs=8))
            continue
        # Deduplicate consecutive identical points
        cleaned = [pts[0]]
        for p in pts[1:]:
            if abs(p[0] - cleaned[-1][0]) > 1e-4 or abs(p[1] - cleaned[-1][1]) > 1e-4:
                cleaned.append(p)
        if len(cleaned) == 1:
            parts.append(Point(cleaned[0]).buffer(stroke_radius, quad_segs=8))
        else:
            line = LineString(cleaned)
            if line.length < 1.5:
                # Dot-like stroke (e.g. v_i)
                mid = line.interpolate(0.5, normalized=True)
                parts.append(mid.buffer(stroke_radius * 1.15, quad_segs=8))
            else:
                parts.append(
                    line.buffer(
                        stroke_radius,
                        cap_style="round",
                        join_style="round",
                        quad_segs=6,
                    )
                )
    if not parts:
        return None
    merged = unary_union(parts).simplify(0.25, preserve_topology=True)
    return merged


def iter_polygons(geom):
    if geom is None or geom.is_empty:
        return
    if geom.geom_type == "Polygon":
        yield geom
    elif geom.geom_type in ("MultiPolygon", "GeometryCollection"):
        for sub in geom.geoms:
            for poly in iter_polygons(sub):
                yield poly


def map_ring_to_font(coords, x_offset, y_lift):
    """Map SVG (Y-down) ring coordinates to TrueType (Y-up) integer coordinates."""
    pts = []
    for x, y in coords[:-1]:  # Drop duplicated closing vertex
        fx = int(round((x - 50.0) * SCALE + x_offset))
        fy = int(round((BASELINE_Y - y) * SCALE + y_lift))
        if not pts or pts[-1] != (fx, fy):
            pts.append((fx, fy))
    if len(pts) >= 2 and pts[0] == pts[-1]:
        pts.pop()
    return pts


def geom_to_tt_glyph(geom, x_offset, y_lift):
    pen = TTGlyphPen(None)
    for raw_poly in iter_polygons(geom):
        # Map exterior & interiors into Y-up space, then enforce TrueType winding:
        # outer contour clockwise (sign=-1.0), interior holes counter-clockwise.
        ext = map_ring_to_font(list(raw_poly.exterior.coords), x_offset, y_lift)
        if len(ext) < 3:
            continue
        holes = []
        for interior in raw_poly.interiors:
            ring = map_ring_to_font(list(interior.coords), x_offset, y_lift)
            if len(ring) >= 3:
                holes.append(ring)
        up_poly = Polygon(ext, holes)
        if not up_poly.is_valid:
            up_poly = up_poly.buffer(0)
        for clean_poly in iter_polygons(up_poly):
            oriented = orient(clean_poly, sign=-1.0)
            rings = [list(oriented.exterior.coords)[:-1]] + [
                list(h.coords)[:-1] for h in oriented.interiors
            ]
            for ring in rings:
                if len(ring) < 3:
                    continue
                pen.moveTo((int(round(ring[0][0])), int(round(ring[0][1]))))
                for vx, vy in ring[1:]:
                    pen.lineTo((int(round(vx)), int(round(vy))))
                pen.closePath()
    return pen.glyph()


def build_notdef_glyph():
    pen = TTGlyphPen(None)
    # Outer clockwise rectangle
    pen.moveTo((80, 0))
    pen.lineTo((80, 680))
    pen.lineTo((540, 680))
    pen.lineTo((540, 0))
    pen.closePath()
    # Inner counter-clockwise hole
    pen.moveTo((140, 60))
    pen.lineTo((480, 60))
    pen.lineTo((480, 620))
    pen.lineTo((140, 620))
    pen.closePath()
    return pen.glyph()


def build_font(spec_path, out_path):
    with open(spec_path, "r", encoding="utf-8") as fh:
        spec = json.load(fh)

    stroke_width = float(spec.get("coordinate_system", {}).get("stroke_width", 6.0))
    stroke_radius = stroke_width / 2.0
    glyph_entries = spec["glyphs"]

    glyph_order = [".notdef", "space"]
    cmap = {0x0020: "space"}
    glyf_table = {
        ".notdef": build_notdef_glyph(),
        "space": TTGlyphPen(None).glyph(),
    }
    metrics = {
        ".notdef": (620, 80),
        "space": (320, 0),
    }

    for entry in glyph_entries:
        gid = entry["id"]
        cp_str = entry["codepoint"]
        if not cp_str.startswith("U+"):
            raise ValueError(f"Invalid codepoint {cp_str!r} for {gid}")
        cp = int(cp_str[2:], 16)
        combining = bool(entry.get("combining", False))
        is_punct = entry.get("group") == "punct" and gid.startswith("p_")

        if combining:
            advance = 0
            x_offset = -BASE_ADVANCE / 2.0
            y_lift = DIACRITIC_Y_LIFT
        elif is_punct:
            advance = PUNCT_ADVANCE
            x_offset = PUNCT_ADVANCE / 2.0
            y_lift = 0.0
        else:
            advance = BASE_ADVANCE
            x_offset = BASE_ADVANCE / 2.0
            y_lift = 0.0

        geom = build_stroke_geometry(entry["strokes"], stroke_radius)
        tt_glyph = geom_to_tt_glyph(geom, x_offset, y_lift)
        tt_glyph.recalcBounds(None)
        lsb = tt_glyph.xMin if tt_glyph.numberOfContours > 0 else 0

        glyph_order.append(gid)
        cmap[cp] = gid
        glyf_table[gid] = tt_glyph
        metrics[gid] = (advance, lsb)

    fb = FontBuilder(UNITS_PER_EM, isTTF=True)
    fb.setupGlyphOrder(glyph_order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyf_table)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=0)
    fb.setupNameTable(
        {
            "familyName": "FH-LTR",
            "styleName": "Regular",
            "uniqueFontIdentifier": "NeoticaSystems:FH-LTR-Regular:2016:2.0",
            "fullName": "FH-LTR Regular",
            "version": "Version 2.000",
            "psName": "FHLTR-Regular",
            "manufacturer": "Neotica Systems",
            "description": "FH-LTR 2016 canonical abugida script font (PUA U+E000..U+E041)",
        }
    )
    fb.setupOS2(
        sTypoAscender=ASCENT,
        sTypoDescender=DESCENT,
        sTypoLineGap=0,
        usWinAscent=ASCENT,
        usWinDescent=abs(DESCENT),
        sxHeight=520,
        sCapHeight=520,
    )
    fb.setupPost()
    fb.setupHead(unitsPerEm=UNITS_PER_EM)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    fb.save(out_path)

    # Validate output font
    verify = TTFont(out_path)
    try:
        num_glyphs = verify["maxp"].numGlyphs
        best_cmap = verify.getBestCmap() or {}
        assert num_glyphs == len(glyph_entries) + 2, f"Unexpected glyph count: {num_glyphs}"
        assert len(best_cmap) == len(glyph_entries) + 1, f"Unexpected cmap size: {len(best_cmap)}"
        for gname in verify.getGlyphOrder():
            assert not verify["glyf"][gname].isComposite(), f"Composite glyph found: {gname}"
        print(
            f"Built {out_path} ({os.path.getsize(out_path)} bytes) | "
            f"{num_glyphs} simple glyf outlines | {len(best_cmap)} PUA codepoints"
        )
    finally:
        verify.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--spec",
        default=os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "fh_ltr_2016_spec.json"
        ),
        help="Path to fh_ltr_2016_spec.json",
    )
    parser.add_argument(
        "--out",
        default=os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "dist", "FHLTR-Regular.ttf"
        ),
        help="Output TrueType font path",
    )
    args = parser.parse_args()
    build_font(args.spec, args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
