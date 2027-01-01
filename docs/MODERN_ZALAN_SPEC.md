# Modern Zalan — Language Specification (Clazan & Metrazan)

**Script:** FH-LTR 2016 Abugida (`v0.2.1`)

**Scope:** Canonical reference for the two living registers of Modern Zalan, engineered for `FHLTR-Regular.ttf` and `NeoticaKeyboard` (Clazan uses the 18 core consonants; Metrazan also brings `f` and `w` into active use via `fes` and `wer`).

> This is a language/register reference for the FH-LTR 2016 script; the script and glyph
> specification lives in [`../FH_LTR_2016_SPEC.md`](../FH_LTR_2016_SPEC.md). Part of
> `neotica-systems/fh-ltr`, licensed GPL-2.0-only.

## 1. Overview & Alternate-History Split

Modern Zalan descends from an Austronesian (Proto-Malayo-Polynesian) branch that retained the angular FH-LTR abugida into the modern era. Over centuries of maritime trade, religious scholarship, and urbanization, it diverged into two mutually intelligible sociolects:

- **Clazan (*Classic Modern Zalan*):** Spoken in the countryside, traditional towns, conservative communities, and archival or literary settings. Grounded in Nusantara and Arabic vocabulary, preserving verbal voice prefixes (`ma-` / `ni-`) and head-initial noun phrases.
- **Metrazan (*Metropolitan Zalan*):** Spoken in bustling urban centers, transit hubs, and fast-paced digital chat. Prioritizes typing and speaking speed by dropping prefixes, compressing words to 1–2 FH-LTR glyph blocks, adopting adjective-first order, and borrowing the most efficient roots from English, Dutch, Malay, and Arabic.

## 2. Phonology & FH-LTR Orthography

- **Consonants (18 core + 2 Metrazan):** `b c d g h j k l m n ng p r s t v y z` (+ `f`, `w` in Metrazan loans)
- **Vowels (5):** `a e i o u`
- **Syllable Structure:** `(C)V(C)` — bare consonants serve cleanly as syllable-final codas without a vowel-killer mark.
- **FH-LTR `v0.2.1` Rules:**
  - `n + g` composes automatically into the dedicated `c_ng` (`U+E015`) digraph (`ngazan`, `bintang`, `langit`, `madengar`, `ting`).
  - Combining vowel marks (`U+E030`–`U+E034`) attach above consonants; word-initial and hiatus vowels (`air`, `taun`, `saat`, `sampai`, `az`, `al`, `ol`, `arsip`) render as full-size independent vowel glyphs (`s_a_init`–`s_u_init`) with no diacritic stacking.
  - Spoken distinction: keep `v` cleanly voiced (`[v]`) so the minimal pair `vir` ("river") and `sir` ("sea") stay distinct.

### Historical Sound Shifts (PMP → Zalan)

| PMP Source | Zalan Reflex | Example |
| --- | --- | --- |
| `*q` | `∅` (dropped) | `*qajaw` → `azo` → `az` ("sun/day"); `*taqun` → `taun` ("year"); `*Rumaq` → `ruma` ("house") |
| `*w` | `v` | `*wahiR` → `vair` → `vir` ("river") |
| `*j`, `*z` | `z` | `*ŋajan` → `ngazan` ("name"); `*laju` → `lazu` ("fast"); `*tujuq` → `tuzu` ("seven") |
| `*ŋ` | `ng` | `*laŋit` → `langit` ("sky"); `*baŋun` → `mabangun` ("build") |
| `*-aw` | `-o` | `*lakaw` → `malako` ("walk/go"); `*qajaw` → `azo` → `az` |

## 3. Grammar Contrast: Clazan vs. Metrazan

| Grammatical Feature | Clazan (`c`) | Metrazan (`m`) |
| --- | --- | --- |
| **Modifier order** | Noun + Adjective (`ngazan baru`, `taun tua`, `bandar tua`) | Adjective + Noun (`nu nem`, `ol taun`, `ol ton`) |
| **Active voice** | Prefix `ma-` (`manulis`, `madengar`, `maliat`, `malako`) | Bare verb stem (`tulis`, `hir`, `si`, `go`) |
| **Passive voice** | Prefix `ni-` (`nitulis`) | Prefix `di-` (`ditulis`) |
| **Locative prepositions** | `di` ("in/at"), `kat` ("at/in" — avoids double `di`), `dalam` ("inside/deep") | `di` ("in/at"), often omitted in rapid phrases (`bintang langit`, `za ni`) |
| **Possession** | Noun + Pronoun (`ruma ku`, `kitab ko`) | Pronoun + Noun (`ku hom`, `ko buk`) |
| **Word order** | SVO | SVO |

## 4. Shared Modern Zalan Core

Both dialects share these core anchors, keeping countryside and city speech mutually intelligible:

### Time & Depth Triad

| Word | Meaning | Origin / Note |
| --- | --- | --- |
| `az` | sun, day | Clipped from `azo` (< PMP `*qajaw`) |
| `za` | midday | From Arabic *zawāl* (zenith/midday); visual mirror of `az` |
| `lam` | night, dark | Convergence of Malay/PMP *malam* + Arabic *ẓalām* ("darkness") |
| `dalam` | inside, deep | Derived from `lam` ("into the dark/deep") |

### Water Triad

| Word | Meaning | Origin / Note |
| --- | --- | --- |
| `air` | water (general) | Malay contact form; showcases `a-i` hiatus (`s_a_init` + `s_i_init`) |
| `vir` | river | Native Zalan reflex of PMP `*wahiR` (`vair` → `vir`) |
| `sir` | sea | Aligned onto the `-ir` water paradigm (echoing *pesisir*, "coast") |

### Pronouns, Particles & Shared Nouns

| Word | Meaning | Notes |
| --- | --- | --- |
| `ku` / `ko` / `sa` | I / you / they, it | Single-block pronouns (`CV`) |
| `di` | in, at | Core locative particle |
| `ya` | yes | Shared affirmative |
| `bintang` / `langit` | star / sky | Shared celestial roots |
| `taun` | year, era | `a-u` hiatus (`s_u_init`) |
| `tepi` | edge, bank | Used with `vir` and `sir` |
| `zau` | far | Malay *jauh* with `*j → z` (`a-u` hiatus) |

## 5. Dialect Lexicon (Clazan vs. Metrazan)

### Core Nouns, People & Places

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| name | `ngazan` | `nem` | PMP `*ŋajan` vs. English *name* |
| book | `kitab` | `buk` | Arabic *kitāb* vs. English *book* |
| archive | `kitab` / `patulisan` | `arsip` | Native/Arabic vs. Dutch *archief* |
| town | `bandar` | `ton` | Malay/Persian port-town vs. English *town* |
| city | `kota` | `siti` | Malay/Sanskrit vs. English *city* |
| house / home | `ruma` | `hom` | PMP `*Rumaq` vs. English *home* |
| road / path | `zalan` | `rod` | PMP `*zalan` vs. English *road* |
| market / shop | `pasar` | `mart` | Malay/Persian vs. urban *mart* |
| person / human | `insan` | `man` | Arabic *insān* vs. English *man* |
| friend | `sobat` | `pal` | Arabic *ṣuḥbah* vs. English *pal* |
| news / message | `kabar` | `ping` | Arabic *khabar* vs. tech *ping* (uses `c_ng`) |
| tool / device | `alat` | `tul` | Arabic *ālah* vs. English *tool* |
| thing / matter | `hal` | `ting` | Arabic *ḥāl* vs. English *thing* (uses `c_ng`) |
| everything | `kul hal` | `al ting` | Compound quantifier + noun |

### Everyday Verbs

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| write (active) | `manulis` | `tulis` | `ma-` prefix vs. bare stem |
| write (passive) | `nitulis` | `ditulis` | Older `ni-` vs. modern `di-` |
| hear | `madengar` | `hir` | PMP `*dənəR` vs. English *hear* |
| see | `maliat` | `si` | PMP `*liqat` vs. English *see* (1 block) |
| go / walk | `malako` | `go` | PMP `*lakaw` vs. English *go* (1 block) |
| come | `madatang` | `kam` | Malay *datang* (uses `c_ng`) vs. English *come* |
| say / speak | `makata` | `se` | Malay *kata* vs. English *say* (1 block) |
| make / build | `mabangun` | `mek` | PMP `*baŋun` (uses `c_ng`) vs. English *make* |
| know | `matau` | `tau` | PMP `*taqu` (`a-u` hiatus) vs. bare stem |
| give | `maberi` | `giv` | Malay *beri* vs. English *give* (uses `c_v`) |
| take / get | `maambil` | `get` | Malay *ambil* (`a-a` hiatus) vs. English *get* |
| eat | `mamakan` | `it` | Malay *makan* vs. English *eat* (`s_i_init` + `c_t`) |
| drink | `maminum` | `sip` | Malay *minum* vs. English *sip* |
| sleep / rest | `matidur` | `nap` | Malay *tidur* vs. English *nap* |
| work | `makarja` | `jop` | Malay/Sanskrit *kerja* vs. urban *jop* |
| like / love | `masuka` | `suka` / `lav` | Malay *suka* (like) vs. English *love* (uses `c_v`) |
| wait | `mananti` | `hol` | Malay *nanti* vs. English *hold* |
| stop | `mahenti` | `holap` | Malay *henti* vs. English *hold up* |

### Modifiers & Quantifiers

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| new | `baru` | `nu` | Malay *baru* vs. English *new* |
| old | `tua` | `ol` | PMP `*tuqa` vs. English *old* (`ol ton`, `ol taun`) |
| all / every | `kul` | `al` | Arabic *kull* vs. English *all* (`[al]` distinct from `ol`) |
| big | `besar` | `big` | Malay *besar* vs. English *big* |
| small / child | `kecil` | `cil` | Malay *kecil* vs. clipped *cil* (also used for "child") |
| good | `baik` | `gud` | Malay *baik* (`a-i` hiatus) vs. English *good* |
| bad | `ruk` | `ruk` / `bad` | Clipped *buruk* (in Clazan, `buruk` is stronger — closer to "evil") |
| fast | `lazu` | `fes` | PMP `*laju` (`*j → z`) vs. English *fast* (uses `c_f`) |
| slow | `lambat` | `slo` | Malay *lambat* vs. English *slow* |
| hot | `panas` | `hot` | Malay *panas* vs. English *hot* |
| cold | `dingin` | `kol` | Malay *dingin* (uses `c_ng`) vs. English *cold* |
| near | `kat` / `dekat` | `nir` | Malay *dekat* / clipped *kat* vs. English *near* |
| bright / lit | `terang` | `lit` | Malay *terang* (uses `c_ng`) vs. English *lit* |
| true / real | `benar` | `ril` | Malay *benar* vs. English *real* |

### Function Words, Connectors & Time

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| and | `da` | `ye` | Clazan *dan* clip vs. Metrazan *ye* (1 block) |
| but | `tapi` | `bat` | Malay *tapi* vs. English *but* |
| or | `atau` | `or` | Malay *atau* (`a-u` hiatus) vs. English *or* |
| because | `sabab` | `koz` | Arabic *sabab* vs. English *'cause* (uses `c_z`) |
| no / not | `tak` | `no` | Malay *tak* vs. English *no* (1 block) |
| at / in (alt.) | `kat` | `di` / `∅` | Malayic *dekat* → `kat` |
| from | `dari` | `from` | Malay *dari* vs. English *from* (uses `c_f`) |
| to / for | `ke` / `untuk` | `ke` / `for` | Shared `ke` ("to"); English *for* (uses `c_f`) |
| with | `dengan` | `wit` | Malay *dengan* (`c_ng`) vs. English *with* (`c_w`) |
| before / after | `sabelum` / `sasuda` | `blum` / `suda` | Clipped Malay *belum* / *sudah* |
| until | `sampai` | `til` | Malay *sampai* (`a-i` hiatus) vs. English *till* |
| this / that | `ini` / `itu` | `ni` / `tu` | Clipped *ini* / *itu* (`tu` disambiguated from "2" by context) |
| here / there | `sini` / `sana` | `di ni` / `der` | `di ni` avoids `hir` ("hear"); English *there* |
| moment / time | `saat` | `ni` ("this") | Arabic *sā'ah* (`a-a` hiatus) vs. clipped *ini* |
| now | `kini` | `nau` | Malay *kini* vs. English *now* (`a-u` hiatus) |
| later | `nanti` | `let` | Malay *nanti* vs. English *later* |
| what / who | `apa` / `siapa` | `apa`, `wat` / `hu` | Shared `apa`; English *what* / *who* |
| where | `di mana` | `diman` / `wer` | Compressed *di mana* or English *where* (`c_w`) |
| when | `bila` | `wen` | Malay *bila* vs. English *when* (`c_w`) |
| why | `mangapa` | `ngapa` / `wai` | Clipped *mengapa* (`c_ng`) or English *why* (`c_w`) |
| how | `bagimana` | `giman` / `hau` | Clipped *bagaimana* or English *how* (`a-u` hiatus) |

### Plural Pronouns, Helpers & Greetings (Conversational Glue)

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| we (incl. / excl.) | `kita` / `kami` | `ku al` | PMP `*kita`/`*kami` vs. Metrazan "I + all" (mirrors `ko al`) |
| you (plural) | `kalian` | `ko al` | Malay *kalian* vs. Metrazan "you all" |
| they | `mereka` | `de` | Malay *mereka* vs. English *they* (1 block) |
| want | `mau` | `wan` / `mau` | Malay *mau* (`a-u` hiatus) vs. English *want* (`c_w`) |
| can / able | `bisa` | `ken` | Malay *bisa* vs. English *can* |
| must / have to | `vazib` | `mas` | Arabic *wājib* (`*w → v`, `*j → z`) vs. English *must* |
| need | `perlu` | `nid` | Malay *perlu* vs. English *need* |
| will (future) | `akan` | `wil` | Malay *akan* vs. English *will* (`c_w`) |
| already (past) | `suda` | `uda` | Malay *sudah* vs. clipped urban *uda* |
| still (ongoing) | `masi` | `stil` | Malay *masih* vs. English *still* |
| hello / hi | `salam` | `hai` / `halo` | Arabic *salām* vs. English *hi/hello* |
| thank you | `sukur` | `tengs` | Arabic *shukr* vs. English *thanks* (`c_ng`) |
| sorry | `maap` | `sori` | Arabic *ma'āf* vs. English *sorry* |
| please | `sila` | `plis` / `tolong` | Malay *sila* vs. English *please* |
| goodbye | `salama` | `siya` | Clipped *selamat* vs. *si + ya* ("see ya") |
| okay / fine | `baik` | `ok` / `kay` | Malay *baik* vs. urban *ok* / *kay* |

### Nature & Weather

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| fire | `api` | `fay` / `api` | PMP `*hapuy` vs. English *fire* (uses `c_f`) |
| wind | `angin` | `win` | Malay *angin* (uses `c_ng`) vs. English *wind* (uses `c_w`) |
| rain | `uzan` | `ren` | PMP `*quzan` (`*q → ∅`) vs. English *rain* |
| earth / land | `tana` | `geo` / `lan` | PMP `*tanaq` vs. Greek *geo* / English *land* |
| mountain / hill | `gunung` | `gunung` / `hill` | Malay *gunung* (shared) / English *hill* |
| tree | `kayu` | `pon` | PMP `*kayu` vs. clipped *pohon* (avoids `tri` = 3) |
| moon | `bulan` | `mun` | PMP `*bulan` vs. English *moon* |
| cloud | `avan` | `klod` | PMP `*awan` (`*w → v`) vs. English *cloud* |
| stone / rock | `batu` | `rok` | PMP `*batu` vs. English *rock* |

### Body, Mind & Family

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| head | `kapala` | `hed` | Malay/Sanskrit *kepala* vs. English *head* |
| eye | `mata` | `mata` / `ay` | PMP `*mata` (shared) / English *eye* |
| hand | `tangan` | `tangan` | Shared Malay *tangan* (uses `c_ng`) |
| foot | `kaki` | `fut` | Malay *kaki* vs. English *foot* (uses `c_f`) |
| heart | `ati` | `hart` | PMP `*qatay` vs. English *heart* |
| feel | `marasa` | `fil` | Malay *rasa* vs. English *feel* (uses `c_f`) |
| mind | `akal` | `akal` | Shared Arabic *'aql* |
| voice / sound | `suara` | `vois` / `son` | Malay/Sanskrit *suara* vs. English *voice* / *sound* |
| mother | `uma` | `ma` | Arabic/Nusantara *uma* vs. clipped *ma* (1 block) |
| father | `aba` | `pa` | Arabic/Nusantara *aba* vs. clipped *pa* (1 block) |
| child | `anak` | `cil` | Malay *anak* vs. Metrazan *cil* (shared with "small") |
| leader / boss | `imam` | `bos` | Arabic *imām* vs. English *boss* |
| teacher / expert | `guru` | `pro` | Sanskrit/Malay *guru* vs. urban *pro* |

### Urban, Tech & Daily Life

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| money | `uang` | `kes` | Malay *uang* (`u-a` hiatus, `c_ng`) vs. English *cash* |
| door / gate | `pintu` | `dor` | Malay *pintu* vs. English *door* |
| room | `bilik` | `rum` | Malay *bilik* vs. English *room* |
| glyph / letter | `hurup` | `glip` | Arabic *ḥurūf* vs. English *glyph* |
| paper / screen | `kertas` | `skrin` | Arabic *qirṭās* vs. English *screen* |
| signal / network | `isyarat` | `net` | Arabic *ishārah* vs. English *net* |
| memory | `ingat` | `mem` | Malay *ingat* (uses `c_ng`) vs. urban *mem* |
| power / energy | `daya` | `pau` | Malay *daya* vs. clipped *power* (`a-u` hiatus) |

### Additional Verbs & Directions

| Concept | Clazan (`c`) | Metrazan (`m`) | Notes / Etymology |
| --- | --- | --- | --- |
| open / close | `mabuka` / `matutup` | `open` / `klos` | Malay *buka/tutup* vs. English *open/close* |
| start / finish | `mamula` / `matamat` | `stat` / `fin` | Malay/Arabic *mula/tamat* vs. English *start/finish* |
| ask / answer | `matanya` / `mazavab` | `tanya` / `jawab`, `ans` | Malay *tanya* / Arabic *jawāb* vs. English *ans* |
| find / lose | `macari` / `mahilang` | `fen` / `los` | Malay *cari/hilang* vs. Metrazan *fen* / *los* (uses `c_f`) |
| help | `matolong` | `tolong` | Malay *tolong* (`ma-` dropped in Metrazan; uses `c_ng`) |
| buy / sell | `mabeli` / `mazual` | `bai` / `sel` | Malay *beli/jual* (`*j → z`) vs. English *buy/sell* |
| up / down | `atas` / `bava` | `ap` / `daun` | PMP `*bawah` (`*w → v`) vs. English *up/down* |
| left / right | `kiri` / `kanan` | `lef` / `rait` | Malay *kiri/kanan* vs. English *left/right* (uses `c_f`) |
| ahead / front | `depan` | `ahed` | Malay *depan* vs. English *ahead* |

### Numbers (0–10)

| Value | Clazan (`c`) | Metrazan (`m`) |
| --- | --- | --- |
| 0 | `kosong` | `nol` |
| 1 | `satu` | `van` |
| 2 | `dua` | `tu` |
| 3 | `tiga` | `tri` |
| 4 | `ampat` | `por` |
| 5 | `lima` | `lim` |
| 6 | `anam` | `sik` |
| 7 | `tuzu` | `sev` |
| 8 | `lapan` | `et` |
| 9 | `sembilan` | `nain` |
| 10 | `sepulu` | `ten` |

## 6. Canonical Parallel Sentences

All sentences below are 100% typable in `NeoticaKeyboard` and `FH-LTR 2016 Glyph Studio` (`v0.2.1`):

1. **Writing a new name in the archive / book**
   - **Clazan:** `ku manulis ngazan baru dalam kitab.`
   - **Metrazan:** `ku tulis nu nem di arsip.`
2. **Stars in the sky written in the old era**
   - **Clazan:** `bintang di langit nitulis kat taun tua.`
   - **Metrazan:** `bintang langit ditulis ol taun.`
3. **Hearing the sea, seeing a new day**
   - **Clazan:** `ko madengar sir, da ku maliat az baru.`
   - **Metrazan:** `ko hir sir, ye ku si nu az.`
4. **Walking by the river from midday until dark**
   - **Clazan:** `di saat za, ku malako tepi vir sampai lam.`
   - **Metrazan:** `za ni, ku go tepi vir til lam.`
5. **Seeing everything in the old town**
   - **Clazan:** `ku maliat kul hal kat bandar tua.`
   - **Metrazan:** `ku si al ting di ol ton.`
6. **Waiting for a friend at the market because night is coming**
   - **Clazan:** `ku mananti sobat kat pasar, sabab lam madatang.`
   - **Metrazan:** `ku hol pal di mart, koz lam kam.`
7. **Building a good house near the river, not far from town**
   - **Clazan:** `sa mabangun ruma baik dekat vir, tak zau kat bandar.`
   - **Metrazan:** `sa mek gud hom nir vir, no zau di ton.`
8. **Rain coming to the city; open the door and come inside**
   - **Clazan:** `uzan madatang kat kota, mabuka pintu da madatang dalam ruma.`
   - **Metrazan:** `ren kam di siti, open dor ye kam dalam hom.`
9. **The voice of the wind and the light of the moon in the dark**
   - **Clazan:** `suara angin da terang bulan dalam lam.`
   - **Metrazan:** `vois win ye lit mun dalam lam.`

### Everyday Dialogue Sample

- **A:** *"Hi, where are you going now?"*
  - **Clazan:** `salam, ko mau malako di mana kini.`
  - **Metrazan:** `hai, ko wan go wer nau.`
- **B:** *"I want to go to the market with my friend, after that eat."*
  - **Clazan:** `ku mau malako ke pasar dengan sobat ku, sasuda itu mamakan.`
  - **Metrazan:** `ku wan go ke mart wit ku pal, suda tu it.`
- **A:** *"Okay, hold on, I want to come."*
  - **Clazan:** `baik, mananti saat, ku mau madatang.`
  - **Metrazan:** `ok, holap, ku wan kam.`
- **B:** *"Thanks, we go fast before rain."*
  - **Clazan:** `sukur, kita malako lazu sabelum uzan.`
  - **Metrazan:** `tengs, ku al go fes blum ren.`
