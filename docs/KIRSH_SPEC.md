# Kirsh (*Kirsa*) — Language Specification (Kulakirsh & Nukirsh)

**Script:** FH-LTR 2016 Abugida (`v0.2.1`)

**Scope:** Canonical reference for the **Kirsh** (*Kirsa*) language family—specifically its two living modern registers, **Kulakirsh** (*Kulakirsa*) and **Nukirsh** (*Nukirsa*)—engineered for `FHLTR-Regular.ttf` and `NeoticaKeyboard` (Kulakirsh uses the 18 core consonants; Nukirsh also brings `f` and `w` into active use via loans like `fes` and `wer`).

> This is a language/register reference for the FH-LTR 2016 script; the script and glyph
> specification lives in [`../FH_LTR_2016_SPEC.md`](../FH_LTR_2016_SPEC.md). Part of
> `neotica-systems/fh-ltr`, licensed GPL-2.0-only.

## 1. Overview & Mythic Origin

**Kirsh** (native FH-LTR endonym: **`kirsa`**; **Kirsh** is the Westernized exonym) is the language of several Nusantaran lineages bound by an ancestral myth: that they are descended from sharks. Much like classical imperial descent myths, their exact homeland, the first carving of the angular FH-LTR script, and the ancient routes that carried Arab, Mandarin, and Nordic traces into their speech are intentionally left shrouded in mystery.

What survives in legend is a three-stage lineage:

1. **Ancient Kirsh (*Kirsa*):** Said to be the primordial tongue spoken by their shark-like ancestor—the only era in which `kirsa` itself meant "shark" (modern speakers use `hiu`).
2. **Kulakirsh (*Kulakirsa* — Classic Modern Kirsh):** Preserved in quieter countryside and conservative communities. Grounded in Nusantara and Arabic cadence (*kula* = lineage/clan, echoing `kul` "all"), keeping verbal voice prefixes (`ma-` / `ni-`) and noun-first modifiers.
3. **Nukirsh (*Nukirsa* — Urban Kirsh):** Spoken in fast-paced city life and modern screens (`pirulam`). Drops prefixes, flips to adjective-first order (`nu` + `kirsa`), and compresses speech by adopting the most efficient roots from every tongue it touches.

## 2. Phonology & FH-LTR Orthography

- **Consonants (18 core + 2 Nukirsh):** `b c d g h j k l m n ng p r s t v y z` (+ `f`, `w` in Nukirsh loans)
- **Vowels (5):** `a e i o u`
- **Syllable Structure:** `(C)V(C)` — bare consonants serve cleanly as syllable-final codas without a vowel-killer mark.
- **FH-LTR `v0.2.1` Rules:**
  - `n + g` composes automatically into the dedicated `c_ng` (`U+E015`) digraph (`ngazan`, `bintang`, `langit`, `madengar`, `ting`).
  - Combining vowel marks (`U+E030`–`U+E034`) attach above consonants; word-initial and hiatus vowels (`air`, `taun`, `saat`, `sampai`, `az`, `al`, `ol`, `arsip`) render as full-size independent vowel glyphs (`s_a_init`–`s_u_init`) with no diacritic stacking.
  - Spoken distinction: keep `v` cleanly voiced (`[v]`) so the minimal pair `vir` ("river") and `sir` ("sea") stay distinct.

### Historical Sound Shifts (PMP → Kirsh)

| PMP Source | Kirsh Reflex | Example |
| --- | --- | --- |
| `*q` | `∅` (dropped) | `*qajaw` → `azo` → `az` ("sun/day"); `*taqun` → `taun` ("year"); `*Rumaq` → `ruma` ("house") |
| `*w` | `v` | `*wahiR` → `vair` → `vir` ("river") |
| `*j`, `*z` | `z` | `*ŋajan` → `ngazan` ("name"); `*laju` → `lazu` ("fast"); `*tujuq` → `tuzu` ("seven") |
| `*ŋ` | `ng` | `*laŋit` → `langit` ("sky"); `*baŋun` → `mabangun` ("build") |
| `*-aw` | `-o` | `*lakaw` → `malako` ("walk/go"); `*qajaw` → `azo` → `az` |

## 3. Grammar Contrast: Kulakirsh vs. Nukirsh

| Grammatical Feature | Kulakirsh (*Kulakirsa*) | Nukirsh (*Nukirsa*) |
| --- | --- | --- |
| **Modifier order** | Noun + Adjective (`ngazan baru`, `taun tua`, `bandar tua`) | Adjective + Noun (`nu nem`, `ol taun`, `ol ton`) |
| **Active voice** | Prefix `ma-` (`manulis`, `madengar`, `maliat`, `malako`) | Bare verb stem (`tulis`, `hir`, `si`, `go`) |
| **Passive voice** | Prefix `ni-` (`nitulis`) | Prefix `di-` (`ditulis`) |
| **Locative prepositions** | `di` ("in/at"), `kat` ("at/in" — avoids double `di`), `dalam` ("inside/deep") | `di` ("in/at"), often omitted in rapid phrases (`bintang langit`, `za ni`) |
| **Possession** | Noun + Pronoun (`ruma ku`, `kitab ko`) | Pronoun + Noun (`ku hom`, `ko buk`) |
| **Word order** | SVO | SVO |

## 4. Shared Kirsh Core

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
| `vir` | river | Native Kirsh reflex of PMP `*wahiR` (`vair` → `vir`) |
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
| `kirsa` | the Kirsh language (*archaic:* shark) | Native FH-LTR endonym (< Arabic *qirsh*); only meant "shark" in Ancient Kirsa |
| `hiu` | shark | Everyday word for "shark" in both Kulakirsh and Nukirsh (`i-u` hiatus) |

## 5. Dialect Lexicon (Kulakirsh vs. Nukirsh)

### Core Nouns, People & Places

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
| --- | --- | --- | --- |
| name | `ngazan` | `nem` | PMP `*ŋajan` vs. English *name* |
| book | `kitab` | `buk` | Arabic *kitāb* vs. English *book* |
| archive | `kitab` / `patulisan` | `arsip` | Native/Arabic vs. Dutch *archief* |
| town | `bandar` | `ton` | Malay/Persian port-town vs. English *town* |
| city | `kota` | `siti` / `bor` | Malay/Sanskrit vs. English *city* / Nordic *borg* |
| house / home | `ruma` | `hom` | PMP `*Rumaq` vs. English *home* |
| road / path | `zalan` | `rod` | PMP `*zalan` vs. English *road* |
| market / shop | `pasar` | `mart` | Malay/Persian vs. urban *mart* |
| person / human | `insan` | `man` | Arabic *insān* vs. English *man* |
| friend | `sobat` | `pal` | Arabic *ṣuḥbah* vs. English *pal* |
| news / message | `kabar` | `hirwat` | Arabic *khabar* vs. Nukirsh *hir* + *wat* ("what's heard") |
| tool / device | `alat` | `tul` | Arabic *ālah* vs. English *tool* |
| thing / matter | `hal` | `ting` | Arabic *ḥāl* vs. English *thing* (uses `c_ng`) |
| everything | `kul hal` | `al ting` | Compound quantifier + noun |

### Everyday Verbs

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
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

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
| --- | --- | --- | --- |
| new | `baru` | `nu` | Malay *baru* vs. English *new* |
| old | `tua` | `ol` | PMP `*tuqa` vs. English *old* (`ol ton`, `ol taun`) |
| all / every | `kul` | `al` | Arabic *kull* vs. English *all* (`[al]` distinct from `ol`) |
| big | `besar` | `big` | Malay *besar* vs. English *big* |
| small / child | `kecil` | `cil` | Malay *kecil* vs. clipped *cil* (also used for "child") |
| good | `baik` | `gud` | Malay *baik* (`a-i` hiatus) vs. English *good* |
| bad | `ruk` | `ruk` / `bad` | Clipped *buruk* (in Kulakirsh, `buruk` is stronger — closer to "evil") |
| fast | `lazu` | `fes` | PMP `*laju` (`*j → z`) vs. English *fast* (uses `c_f`) |
| slow | `lambat` | `slo` | Malay *lambat* vs. English *slow* |
| hot | `panas` | `hot` | Malay *panas* vs. English *hot* |
| cold | `dingin` | `kol` | Malay *dingin* (uses `c_ng`) vs. English *cold* |
| near | `kat` / `dekat` | `nir` | Malay *dekat* / clipped *kat* vs. English *near* |
| bright / lit | `terang` | `lit` | Malay *terang* (uses `c_ng`) vs. English *lit* |
| true / real | `benar` | `ril` | Malay *benar* vs. English *real* |
| smooth / fluent | `lancar` | `lanca` | Malay *lancar* vs. clipped Nukirsh *lanca* |

### Function Words, Connectors & Time

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
| --- | --- | --- | --- |
| and | `da` | `ye` | Kulakirsh *dan* clip vs. Nukirsh *ye* (1 block) |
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

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
| --- | --- | --- | --- |
| we (incl. / excl.) | `kita` / `kami` | `ku al` | PMP `*kita`/`*kami` vs. Nukirsh "I + all" (mirrors `ko al`) |
| you (plural) | `kalian` | `ko al` | Malay *kalian* vs. Nukirsh "you all" |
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

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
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

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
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
| child | `anak` | `cil` | Malay *anak* vs. Nukirsh *cil* (shared with "small") |
| leader / boss | `imam` | `bos` | Arabic *imām* vs. English *boss* |
| teacher / expert | `guru` | `pro` | Sanskrit/Malay *guru* vs. urban *pro* |

### Urban, Tech & Daily Life

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
| --- | --- | --- | --- |
| money | `uang` | `kes` | Malay *uang* (`u-a` hiatus, `c_ng`) vs. English *cash* |
| door / gate | `pintu` | `dor` | Malay *pintu* vs. English *door* |
| room | `bilik` | `rum` | Malay *bilik* vs. English *room* |
| glyph / letter | `hurup` | `run` | Arabic *ḥurūf* vs. Old Norse *rún* (glyph/code) |
| story / history | `kisah` | `safa` / `saga` | Arabic *qiṣṣah* vs. *safa* / Old Norse *saga* |
| law / rule / log | `hukum` | `log` | Arabic *ḥukm* vs. Norse *lög* / tech *log* |
| paper | `kertas` | `papire` / `pir` | Arabic *qirṭās* vs. *papire* / clipped *pir* |
| screen | `kertas lam` | `pirulam` | Literally *pir* (paper) + *lam* (dark/night) |
| city light | `terang kota` | `borlit` | *bor* (city) + *lit* (light) |
| moonlight | `terang bulan` | `munlit` | *mun* (moon) + *lit* (light) |
| signal / network | `isyarat` | `net` | Arabic *ishārah* vs. English *net* |
| memory | `ingat` | `mem` | Malay *ingat* (uses `c_ng`) vs. urban *mem* |
| power / energy | `daya` | `pau` | Malay *daya* vs. clipped *power* (`a-u` hiatus) |

### Additional Verbs & Directions

| Concept | Kulakirsh | Nukirsh | Notes / Etymology |
| --- | --- | --- | --- |
| open / close | `mabuka` / `matutup` | `open` / `klos` | Malay *buka/tutup* vs. English *open/close* |
| start / finish | `mamula` / `matamat` | `stat` / `fin` | Malay/Arabic *mula/tamat* vs. English *start/finish* |
| ask / answer | `matanya` / `mazavab` | `tanya` / `jawab`, `ans` | Malay *tanya* / Arabic *jawāb* vs. English *ans* |
| find / lose | `macari` / `mahilang` | `fen` / `los` | Malay *cari/hilang* vs. Nukirsh *fen* / *los* (uses `c_f`) |
| help | `matolong` | `tolong` | Malay *tolong* (`ma-` dropped in Nukirsh; uses `c_ng`) |
| buy / sell | `mabeli` / `mazual` | `bai` / `sel` | Malay *beli/jual* (`*j → z`) vs. English *buy/sell* |
| up / down | `atas` / `bava` | `ap` / `daun` | PMP `*bawah` (`*w → v`) vs. English *up/down* |
| left / right | `kiri` / `kanan` | `lef` / `rait` | Malay *kiri/kanan* vs. English *left/right* (uses `c_f`) |
| ahead / front | `depan` | `ahed` | Malay *depan* vs. English *ahead* |
| north / south | `utara` / `salatan` | `nor` / `sut` | Malay vs. Nordic-clipped *nor* / *sut* |
| east / west | `timur` / `barat` | `vos` / `ves` | Malay vs. Nordic-clipped *vos* / *ves* |

### Numbers (0–10)

| Value | Kulakirsh | Nukirsh |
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

### Calendar: Days, Months & Frequency (Mandarin-Numbered Maritime System)

| Day | Kirsh | Month | Kirsh |
| --- | --- | --- | --- |
| Monday | `yiaz` | January | `munyi` |
| Tuesday | `riyaz` | February | `munri` |
| Wednesday | `sanaz` | March | `munsan` |
| Thursday | `seyaz` | April | `munse` |
| Friday | `wuyaz` | May | `munwu` |
| Saturday | `liyaz` | June | `munyu` |
| Sunday | `kiyaz` | July | `munki` |
| — | — | August | `munpa` |
| daily | `kul az` (K) / `azli` (N) | September | `munji` |
| monthly | `kul bulan` (K) / `munli` (N) | October | `munsi` |
| — | — | November | `munsiyi` |
| — | — | December | `munsire` |

## 6. Canonical Parallel Sentences

All sentences below are 100% typable in `NeoticaKeyboard` and `FH-LTR 2016 Glyph Studio` (`v0.2.1`):

1. **Writing a new name in the archive / book**
   - **Kulakirsh:** `ku manulis ngazan baru dalam kitab.`
   - **Nukirsh:** `ku tulis nu nem di arsip.`
2. **Stars in the sky written in the old era**
   - **Kulakirsh:** `bintang di langit nitulis kat taun tua.`
   - **Nukirsh:** `bintang langit ditulis ol taun.`
3. **Hearing the sea, seeing a new day**
   - **Kulakirsh:** `ko madengar sir, da ku maliat az baru.`
   - **Nukirsh:** `ko hir sir, ye ku si nu az.`
4. **Walking by the river from midday until dark**
   - **Kulakirsh:** `di saat za, ku malako tepi vir sampai lam.`
   - **Nukirsh:** `za ni, ku go tepi vir til lam.`
5. **Seeing everything in the old town**
   - **Kulakirsh:** `ku maliat kul hal kat bandar tua.`
   - **Nukirsh:** `ku si al ting di ol ton.`
6. **Waiting for a friend at the market because night is coming**
   - **Kulakirsh:** `ku mananti sobat kat pasar, sabab lam madatang.`
   - **Nukirsh:** `ku hol pal di mart, koz lam kam.`
7. **Building a good house near the river, not far from town**
   - **Kulakirsh:** `sa mabangun ruma baik dekat vir, tak zau kat bandar.`
   - **Nukirsh:** `sa mek gud hom nir vir, no zau di ton.`
8. **Rain coming to the city; open the door and come inside**
   - **Kulakirsh:** `uzan madatang kat kota, mabuka pintu da madatang dalam ruma.`
   - **Nukirsh:** `ren kam di siti, open dor ye kam dalam hom.`
9. **The voice of the wind and the light of the moon in the dark**
   - **Kulakirsh:** `suara angin da terang bulan dalam lam.`
   - **Nukirsh:** `vois win ye lit mun dalam lam.`

### Everyday Dialogue Sample

- **A:** *"Hi, where are you going now?"*
  - **Kulakirsh:** `salam, ko mau malako di mana kini.`
  - **Nukirsh:** `hai, ko wan go wer nau.`
- **B:** *"I want to go to the market with my friend, after that eat."*
  - **Kulakirsh:** `ku mau malako ke pasar dengan sobat ku, sasuda itu mamakan.`
  - **Nukirsh:** `ku wan go ke mart wit ku pal, suda tu it.`
- **A:** *"Okay, hold on, I want to come."*
  - **Kulakirsh:** `baik, mananti saat, ku mau madatang.`
  - **Nukirsh:** `ok, holap, ku wan kam.`
- **B:** *"Thanks, we go fast before rain."*
  - **Kulakirsh:** `sukur, kita malako lazu sabelum uzan.`
  - **Nukirsh:** `tengs, ku al go fes blum ren.`
