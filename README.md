# FH-LTR 2016 (`neotica-systems/fh-ltr`)

Canonical script specification, SVG glyphs, and FreeType 2.3 / OpenType font builder for **FH-LTR 2016** — a left-to-right abugida script (consonant base + combining vowel diacritic above) mapped to Unicode PUA `U+E000`–`U+E041`.

Consumed across the **Neotica Retro Ecosystem**:
- **`neotica-systems/NeoticaUI`** — installs `FHLTR-Regular.ttf` into `/system/fonts/` on NeoticaOS (with zero PUA overlap against `OpenMoji-Black.ttf`).
- **`neotica-systems/NeoticaKeyboard`** — generates vector keycap strokes and smart abugida composition rules from `fh_ltr_2016_spec.json`.

---

## Contents

- [`FH_LTR_2016_SPEC.md`](FH_LTR_2016_SPEC.md) — Human-readable glyph registry (`U+E000`–`U+E041`) and grid rules.
- [`fh_ltr_2016_spec.json`](fh_ltr_2016_spec.json) — Machine-readable stroke polylines, composition rules (`ng -> c_ng`, combining above vowels, punctuation map), and PUA mappings.
- `glyphs/*.svg` — 32 canonical `100×100` SVG glyph files.
- `scripts/build-font.py` — Compiles `fh_ltr_2016_spec.json` into a static, non-composite `glyf` TrueType font (`dist/FHLTR-Regular.ttf`) compatible with Android 1.6 Donut / FreeType 2.3 through modern Android, Linux, macOS, and Windows.

---

## Building the Font Locally

Requires Python 3 with `fonttools` and `shapely`:

```bash
python3 scripts/build-font.py --spec fh_ltr_2016_spec.json --out dist/FHLTR-Regular.ttf
```
