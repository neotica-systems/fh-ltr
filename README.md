# FH-LTR 2016 (`neotica-systems/fh-ltr`)

Canonical script specification, SVG glyphs, and FreeType 2.3 / OpenType font builder for **FH-LTR 2016** — a left-to-right abugida script (consonant base + combining vowel diacritic above, plus full-size word-initial vowel glyphs) mapped to Unicode PUA `U+E000`–`U+E041`.

Consumed across the **Neotica Retro Ecosystem**:
- **`neotica-systems/NeoticaUI`** — installs `FHLTR-Regular.ttf` into `/system/fonts/` on NeoticaOS (with zero PUA overlap against `OpenMoji-Black.ttf`).
- **`neotica-systems/NeoticaKeyboard`** — generates vector keycap strokes and smart abugida composition rules from `fh_ltr_2016_spec.json`.

---

## Contents

- [`FH_LTR_2016_SPEC.md`](FH_LTR_2016_SPEC.md) — Human-readable glyph registry (`U+E000`–`U+E041`) and grid rules.
- [`fh_ltr_2016_spec.json`](fh_ltr_2016_spec.json) — Machine-readable stroke polylines, composition rules (`ng -> c_ng`, combining above vowels, full-size word-initial vowel glyphs with the `s_i_init` top-right second-vowel rule, punctuation map), and PUA mappings.
- `glyphs/*.svg` — 34 canonical `100×100` SVG glyph files.
- `scripts/build-font.py` — Compiles `fh_ltr_2016_spec.json` into a static, non-composite `glyf` TrueType font (`dist/FHLTR-Regular.ttf`) compatible with Android 1.6 Donut / FreeType 2.3 through modern Android, Linux, macOS, and Windows.

### v0.2.0 glyph revision

- Adds full-size word-initial vowel glyphs `s_a_init`, `s_i_init`, `s_e_init`, `s_o_init` alongside `s_u_init` (A, I, E, O, U at the start of a word).
- Removes legacy `s_carrier` and `s_e_full` glyphs (superseded by the five initial-vowel glyphs).
- A vowel following initial `s_i_init` sits top-right in the next floating mark slot; other second vowels after an initial vowel stack directly above it.

---

## Building the Font Locally

Requires Python 3 with `fonttools` and `shapely`:

```bash
python3 scripts/build-font.py --spec fh_ltr_2016_spec.json --out dist/FHLTR-Regular.ttf
```
