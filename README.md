# FH-LTR 2016 (`neotica-systems/fh-ltr`)

Canonical script specification, SVG glyphs, and FreeType 2.3 / OpenType font builder for **FH-LTR 2016** — a left-to-right abugida script (consonant base + combining vowel diacritic above, plus full-size word-initial vowel glyphs) mapped to Unicode PUA `U+E000`–`U+E041`.

Consumed across the **Neotica Retro Ecosystem**:
- **`neotica-systems/NeoticaUI`** — installs `FHLTR-Regular.ttf` into `/system/fonts/` on NeoticaOS (with zero PUA overlap against `OpenMoji-Black.ttf`).
- **`neotica-systems/NeoticaKeyboard`** — generates vector keycap strokes and smart abugida composition rules from `fh_ltr_2016_spec.json`.

---

## Contents

- [`FH_LTR_2016_SPEC.md`](FH_LTR_2016_SPEC.md) — Human-readable glyph registry (`U+E000`–`U+E041`) and grid rules.
- [`docs/KIRSH_SPEC.md`](docs/KIRSH_SPEC.md) — Kirsh language specification (Kulakirsh & Nukirsh registers) for FH-LTR 2016 `v0.2.1`.
- [`fh_ltr_2016_spec.json`](fh_ltr_2016_spec.json) — Machine-readable stroke polylines, composition rules (`ng -> c_ng`, combining vowels above consonants only, full-size word-initial vowel glyphs, no vowel stacking, punctuation map), and PUA mappings.
- `glyphs/*.svg` — 34 canonical `100×100` SVG glyph files.
- `scripts/build-font.py` — Compiles `fh_ltr_2016_spec.json` into a static, non-composite `glyf` TrueType font (`dist/FHLTR-Regular.ttf`) compatible with Android 1.6 Donut / FreeType 2.3 through modern Android, Linux, macOS, and Windows.

### v0.2.0 glyph revision

- Adds full-size word-initial vowel glyphs `s_a_init`, `s_i_init`, `s_e_init`, `s_o_init` alongside `s_u_init` (A, I, E, O, U at the start of a word).
- Removes legacy `s_carrier` and `s_e_full` glyphs (superseded by the five initial-vowel glyphs).

### v0.2.1 spec revision

- **No vowel stacking:** a vowel can combine only directly after a consonant base. A vowel following any vowel (combining mark or full-size initial-vowel glyph) cannot stack and uses its full-size initial-vowel glyph instead.
  - `b + a + i` → `c_b + v_a + s_i_init`
  - `a + i` → `s_a_init + s_i_init`
  - `i + a` → `s_i_init + s_a_init`
- `fh_ltr_2016_spec.json` composition rules updated: `vowel_attachment_context: "after_consonant_only"`, `vowel_stacking: "disallowed"`, `vowel_after_vowel_mode: "full_initial_vowel_glyph"`, `mid_word_hiatus_mode: "full_initial_vowel_glyph"`; the `init_vowel_second_vowel_position` rule was removed. Glyphs and the built font are unchanged from v0.2.0.

---

## Kirsh

[`docs/KIRSH_SPEC.md`](docs/KIRSH_SPEC.md) documents **Kirsh** (*Kirsa*) — a constructed Nusantaran language family written in FH-LTR 2016 (`v0.2.1`) with two mutually intelligible living registers: **Kulakirsh** (*Kulakirsa* — classic, rural, archival) and **Nukirsh** (*Nukirsa* — urban, digital, speed-focused). It covers the mythic shark ancestry and three-stage lineage, phonology and FH-LTR orthography, grammar contrasts, shared core vocabulary, the full dialect lexicon, calendar system, and parallel example sentences/dialogue typable with `NeoticaKeyboard`.

---

## Building the Font Locally

Requires Python 3 with `fonttools` and `shapely`:

```bash
python3 scripts/build-font.py --spec fh_ltr_2016_spec.json --out dist/FHLTR-Regular.ttf
```

---

## License

FH-LTR 2016 — the specification (`FH_LTR_2016_SPEC.md`, `docs/KIRSH_SPEC.md`, `fh_ltr_2016_spec.json`), SVG glyph
artwork (`glyphs/*.svg`), font build script (`scripts/build-font.py`), and generated
`FHLTR-Regular.ttf` font — are original works by Neotica Systems licensed under the
**GNU General Public License v2.0 only (GPL-2.0-only)**. See [`LICENSE`](LICENSE).

You may use, modify, and redistribute them under GPL-2.0 terms. Redistributions (including
custom ROMs bundling `FHLTR-Regular.ttf`) must keep the license notice and provide
corresponding source (linking to this repository is sufficient if unmodified); modified
versions must remain under GPL-2.0-only.
