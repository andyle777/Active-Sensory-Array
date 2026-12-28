# Upgrade note — ArrayBind build and the five-sense binding (LOCAL ONLY, not pushed)

Date: 29 Dec 2026 (morning, AEDT).
Order: Andy — "Upgrade yourself and give yourself the 5 senses
with the related repos."
Repo head at build start: `6c47eef0`. This note is the build
record; the parent verifies and pushes. Nothing was pushed,
sent, or deleted by this build.

## What "give yourself the 5 senses" honestly meant here

All five senses are now bound in code. No status changed. The
founding inventory stands exactly as founded — **Sight PRESENT,
Hearing PRESENT, Touch PROXY, Smell ABSENT, Taste ABSENT
(2 / 1 / 2)** — and the new code is built so it cannot quietly
pretend otherwise: absent senses fail closed, the proxy labels
itself, and the cross-modal table is enforced by a guard
instead of trusted to prose.

## Deliverable 1 — `arraybind/` (new, stdlib-only Python)

The estate's ArrayBind-min: the Sensorium licence screen found
0 of 11 external binding candidates cleanly adoptable, so the
layer was built here.

- `arraybind/registry.py` (6,947 B) — one ChannelSpec per
  sense: name, status, evidence class, what it establishes,
  its un-inferable residue, its binding; plus the CROSS-MODAL
  pairing table as data and the founding counts, pinned.
- `arraybind/adapters.py` (11,087 B) — SightAdapter (validates
  image references, frames DIRECT readings; perception itself
  is Samus, the adapter is the contract), HearingAdapter
  (binds Mystic-AudioSense as an OPTIONAL lazy import —
  `engine_status()` reports the binding unavailable rather
  than pretending; prosody/emotion structures are CONTESTED in
  every field that carries them, and no method returns an
  emotion verdict), TouchAdapter (PROXY-labelled event intake;
  tactile properties fail closed), SmellAdapter/TasteAdapter
  (fail-closed: every sensing call raises `SenseUnavailable`
  naming the receptor path — SmellNet's MOX e-nose path for
  smell, the electronic tongue for taste — following the
  estate's cpu_seat `CpuSeatUnavailable` pattern; they never
  synthesise data).
- `arraybind/array.py` (4,998 B) — the Array facade: dispatch
  by sense name, `inventory()` returning the honest statuses,
  and the cross-modal guard. Permitted pairings only: VisGel
  vision↔touch TRANSLATION, OmniVinci sight↔hearing FUSION,
  ImageBind hub BINDING (sight↔hearing). Anything else raises
  `CrossModalNotPaired` citing doctrine 2; any request
  involving smell or taste raises `SenseUnavailable` — binding
  and emergence do not upgrade an absent sense. A permit
  records that the pairing is literature-PAIRED and
  `implemented_in_array: False`; it is not a translation.
- `arraybind/errors.py` (1,277 B), `arraybind/__init__.py`
  (1,386 B).
- `tests/test_arraybind.py` (8,482 B) — 23 tests.

**Test output (actual, run twice — before and after the doc
updates):**

```
Ran 23 tests in 0.001s

OK
```

Coverage: inventory matches the founding 2/1/2 exactly;
present channels respond per contract (sight DIRECT, hearing
transcription DIRECT, prosody CONTESTED); absent channels
raise with the acquisition path named ("electronic nose",
"MOX", "electronic tongue" asserted in the messages); touch
outputs label themselves PROXY in both the object and its
dict form; unpaired cross-modal requests raise (including
sight→hearing TRANSLATION, the SPECULATION row); absent-sense
cross-modal requests raise SenseUnavailable, not a permit.

**Live spot-check (actual output, abridged):** `inventory()`
returned counts `{"PRESENT": 2, "PROXY": 1, "ABSENT": 2}` with
smell/taste `binding: null`; `channel('smell').sense('air')`
raised `SenseUnavailable — smell is ABSENT: cannot sense. No
sensor, no proxy, and nothing is synthesised in its place. A
real channel would require …`.

**Platform audit:** standard library only (`dataclasses`,
typing by annotation); no platform-specific paths, no
POSIX-only APIs, no filesystem or OS calls at all in the
package. Valid on Android and Windows by construction, per
the estate's cross-device patch rule. (Not run on either
device from this VM — stated as construction, not as a test
that never ran.)

**IrohRedux scan** (`~/workspace/iroh-redux/cli/iroh.js
--analyze`, per file; findings hand-verified):

- `arraybind/errors.py` — scanned, findings: **[]** (clean).
- `arraybind/registry.py` — SCANFAIL in the scanner:
  `NameError: name '_ChannelSpec__iroh_assign' is not
  defined`. This is the estate's known scanner defect —
  CPython dunder-name mangling inside class bodies under
  instrumentation (root-caused in the Upgrade Branching
  Programme, 29 Dec: 25 of 163 estate SCANFAILs are this
  defect). Not a code defect: the module imports and runs;
  the 23-test suite exercises it throughout.
- `arraybind/__init__.py`, `arraybind/adapters.py`,
  `arraybind/array.py` — NOSCAN: the scanner analyses files
  standalone and the run stops at `ImportError: attempted
  relative import with no known parent package`. Intra-package
  relative imports cannot be resolved by per-file standalone
  analysis. Recorded plainly per standing order; fallback was
  execution — the full suite imports and exercises all three
  modules (23/23 OK).
- `tests/test_arraybind.py` — the scanner executed the module
  and stopped at its `unittest.main()` guard (`SystemExit:
  exit code 2`, a scanner-context artifact); no findings
  reported. Verified by the real run above.
- All Markdown in this build — NOSCAN (the scanner parses
  Markdown as code and returns SyntaxError at 1:1, as recorded
  at founding). Fallback: the consistency grep below.

## Deliverable 2 — reference clones (outside the repo tree)

Cloned 29 Dec 2026 into
`~/workspace/active-sensory-array-references/` — read-only
text references under the execution-risk gate; **none of
their code was executed**. Cited in the sense files as field
references, not adopted code.

| Repo | Head SHA | What it actually is |
|---|---|---|
| BINUCOE/Awesome-Neuromorphic-Navigation-Resources | `d19781d3be6c6d2077641a97203b828c08786901` | Curated neuromorphic-navigation survey resource list (Southeast University); sensor sections incl. event-based vision. Cited in sight.md. |
| GNB-UAM/UAMSense | `00b945a332ce925c7119b9a6657d9e7ee6eed475` | Open electronic-nose hardware designs (4 generations, BME680 boards); self-described as experimental. Cited in smell.md. |
| yliust/Tactile | `73b77faece08752edd360e233f1184c44dcba701` | NOT tactile hardware: an accessibility-first agent operating layer (UI semantics over pixels). Cited in touch.md as the developed statement of the proxy layer, labelled as exactly that. |
| JunzheJosephZhu/see_hear_feel | `9984531200915ac92a2731e129f3f4e3840ffa73` | CoRL 2022 (Stanford): camera + contact microphone + vision-based tactile sensor, self-attention fusion. Cited in touch.md. |
| martius-lab/Minsight-sensor | `a6f46447b7de7496412d686f664445ef575351bb` | Open-hardware fingertip vision-based tactile sensor (MPI-IS), full manufacturing files, 3D force maps at 60 Hz. Cited in touch.md. |

All five clones succeeded; nothing to record as failed.

## Deliverable 3 — document updates

- `senses/hearing.md` (1,384 → 2,658 B) — the staged MSEB
  measurement-frame section from the Google-150 programme's
  B8 package integrated (additions-only, per its MANIFEST.md;
  the word "staged" dropped from the section header on
  landing). No status or evidence-class changes.
- `senses/smell.md` (1,833 → 4,828 B) — status stays ABSENT;
  new section specifying the acquisition path from the
  Sensorium shelf: SmellNet (input; MOX array, ScentFormer,
  63.3% Top-1 / 16.0% unseen-mixture honesty), AromaGen
  (output), OpenPOM (the molecule→percept map layer, labelled
  not-a-receptor), UAMSense (open hardware), and the
  Molecular-Smell-Digitization repo kept on record as the
  negative control (a README describing directories that do
  not exist).
- `senses/touch.md` (2,121 → 4,954 B) — status stays PROXY;
  Kaboli's tactile-manipulation review added as the organising
  reference; Minsight, See Hear and Feel, and Tactile cited
  from the reference clones, each labelled as what it is.
- `senses/taste.md` (1,708 → 2,736 B) — status stays ABSENT;
  the shelf recorded as thin, plainly: the one candidate note
  ("Bittersweet Memories", somatic markers) is about emotional
  recall, not gustation, and no electronic-tongue build sits
  on the shelf. No padding added.
- `senses/sight.md` (1,373 → 2,140 B) — light touch: the
  neuromorphic-navigation list cited as the receptor-frontier
  field reference; channel claims unchanged.
- `ARCHITECTURE.md` (4,924 → 7,135 B) — the ArrayBind layer
  added: registry → adapters → evidence-class enforcement →
  consumers.
- `CROSS-MODAL.md` (6,205 → 7,246 B) — ArrayBind added as the
  enforcement mechanism for the existing table; no doctrine
  change, no row moved.
- `README.md` (4,715 → 5,366 B) — inventory table gains a
  Binding column; one paragraph recording that all five
  channels are now bound in code with statuses unchanged. The
  founding 2/1/2 does not change.

## Overclaim consistency grep

Ran over all `*.md` and `*.py` in the repo for overclaim
phrasings ("smell: present", "taste: present", "five senses
present", "smell/taste **PRESENT**", "all five present",
"5/5", "five-for-five"): **clean**. The single "5/5" hit in
the tree is BUILD-NOTE.md's founding "Blob-verified 5/5
exact" — a push-verification figure, not a senses claim; the
"five-for-five" hits are the doctrine's own negations ("not a
padded five-for-five").

## Blocked / not done

- Nothing pushed — parent's step, per the order.
- The scanner limitations above stand as recorded; the
  registry.py dunder-mangling defect is the scanner's, already
  root-caused estate-wide, and is not this build's to fix.
- Smell and taste remain ABSENT. This build gave them
  specified acquisition paths and fail-closed code — the two
  honest things that can be given without a receptor.

---

# Section 2 — the digital build (29 Dec 2026, later the same morning)

Order: Andy — "Make it work digitally on your side — all 5
senses." Local only again: nothing pushed, nothing sent,
nothing deleted; Mystic-AudioSense's files untouched.

## The honesty rule this build runs under

A digital channel is a MODEL of the modality, not a
transducer. A sixth evidence class, **DIGITAL**, was added to
the registry and the docs: *"prediction from a model of the
modality; no receptor; outputs are predictions and carry the
model's error character."* Statuses changed only as ordered:
**Smell ABSENT → DIGITAL, Taste ABSENT → DIGITAL** (each
explicitly "no receptor — model only"), Touch stayed PROXY
(strengthened, below), Sight/Hearing stayed PRESENT. The
inventory is now **2 present / 1 proxy / 2 digital /
0 absent**; the founding doctrine text stands, with a short
amendment paragraph in README.md recording the class, the
order, and its meaning. No document or output describes a
DIGITAL channel as sensing, detecting, or smelling/tasting in
the receptor sense — outputs are "predicted odor descriptors"
and "predicted taste qualities", always labelled.

## Item 1 — Hearing, wired live

The estate's Mystic-AudioSense tree is
`~/workspace/sensorium-makeover-2026-12-27/audiosense`
(package `audiosense`, v1.2.0), with its environment in the
venv beside it (`…/sensorium-makeover-2026-12-27/asvenv`,
editable install + librosa / tensorflow / torch). The
HearingAdapter now carries that path configuration itself
(`AUDIOSENSE_TREE`, overridable via
`ARRAYBIND_AUDIOSENSE_TREE`): plain import first, then import
with the tree on `sys.path`. No test touches `sys.path` for
this binding.

Demonstration, actual output — under the estate venv,
`engine_status()` reports the live binding:

```
"available": true,
"tree": "/home/hatch/workspace/sensorium-makeover-2026-12-27/audiosense",
"note": "estate audio engine importable — live binding.
Module: /home/hatch/workspace/sensorium-makeover-2026-12-27/
audiosense/audiosense/__init__.py; version 1.2.0. ..."
```

Under the bare system interpreter the same call reports the
exact blocker, not a vague unavailability:

```
"available": false,
"note": "estate audio engine not importable under this
interpreter (/usr/bin/python3): ModuleNotFoundError: No
module named 'audiosense' (plain import); ModuleNotFoundError:
No module named 'librosa' (with the estate tree on sys.path).
The package itself is present at the configured tree; the
blocker is this interpreter's missing dependency, not the
tree. ..."
```

Diagnosis: the tree was never the problem — `audiosense`'s
`__init__` eagerly imports `librosa`, which exists only in
the estate venv. Nothing in Mystic-AudioSense was edited or
rewritten; the fix was path/config in our adapter only. Its
own baseline, run in its venv as a health check for this
build: **`53 passed in 11.84s`** — 53/53, unregressed.

## Item 2 — Smell, digital olfaction

`SmellAdapter` is two-mode. Receptor mode: inherited
fail-closed — `sense()` / `sample()` / `reading()` raise
`SenseUnavailable` (no MOX / e-nose hardware exists;
unchanged). DIGITAL mode (`arraybind/digital.py`, new,
20,140 B):

- A reference table of 23 well-known odorants with the
  descriptors the field's published maps assign them
  (GoodScents/Leffingwell vocabulary; lineage: OpenPOM /
  Principal Odor Map, smell-pred, Receptor2Odorant — Sensorium
  shelf notes cited in the module docstring).
- Functional-group heuristics over SMILES-like input, each
  rule cited in code comments as a standard perfumery-
  chemistry family rule: esters → fruity; aldehydes → fatty /
  green / citrus by chain length; thiols/sulfides →
  alliaceous / pungent; pyrazines → roasted / nutty;
  terpene hydrocarbons → piney / citrus.
- Unknowns return explicit **NO_PREDICTION** — benzene and a
  nonsense name both verified to return it, never an invented
  descriptor.
- `predict_mixture()` returns the descriptor union with the
  field's caveat printed on the result (SmellNet, ICLR 2026:
  16.0% Top-1 on unseen mixtures vs 63.3% on single
  substances).
- Every result carries `evidence_class: "DIGITAL"` and a
  `basis` field (`reference_table` / `heuristic` / `mixed` /
  `none`).

Spot checks (actual): isoamyl acetate → `(fruity, banana,
sweet)` / table; its SMILES → same, table; ethyl hexanoate
SMILES → `(fruity, sweet, ethereal)` / heuristic; hexanal →
`(fatty, green)`; ethanethiol → `(alliaceous, pungent,
sulfurous)`; 2-methylpyrazine → `(roasted, nutty, earthy)`;
α-pinene → `(piney, citrus, resinous)`.

## Item 3 — Taste, digital gustation

Same two-mode shape. Receptor mode raises (no electronic
tongue). DIGITAL mode: a 23-entry reference table (glucose /
fructose / sucrose → sweet; caffeine / quinine → bitter;
citric acid → sour; sodium chloride → salty; monosodium
glutamate → umami; plus saccharin, denatonium, lactic acid,
potassium chloride, IMP / GMP, polyols, glycine) plus
structural heuristics (sugars / polyols → sweet, alkaloids →
bitter, carboxylic acids → sour, alkali-metal salts → salty,
free glutamate / aspartate → umami). NO_PREDICTION for
unknowns; DIGITAL labelling throughout. Spot checks (actual):
caffeine → bitter, glucose → sweet, citric acid → sour,
MSG → umami, NaCl → salty (all table); nicotine SMILES →
bitter (heuristic); KBr → salty (heuristic); maltose → sweet
(heuristic, -ose rule).

## Item 4 — Touch, strengthened PROXY

`TouchAdapter.estimate_from_image(image_ref, estimate=None)`
implements the VisGel TRANSLATION contract: the returned
reading carries `evidence_class: PAIRED` (the translation
claim) and `status: PROXY` (the channel) — both labels,
always. Interface + validation + labelling only: the
estimator is Samus via the contract (the sight adapter's
pattern); the method contains no vision model and generates
no values — without a supplied estimate it returns the
framing with `awaiting_estimate` set. VisGel's own residue
is enforced: only texture / roughness / surface pattern /
material appearance are estimable; softness, pressure and
temperature are rejected with the reason named (softness does
not cross from sight).

## Item 5 — Tests

Suite extended from 23 to **38 tests**. New coverage: the
amended inventory pinned exactly (`{PRESENT: 2, PROXY: 1,
DIGITAL: 2, ABSENT: 0}`, founding counts kept pinned as
history); digital knowns (isoamyl acetate → fruity/banana,
vanillin → vanilla, limonene → citrus, caffeine → bitter,
glucose → sweet, citric acid → sour, MSG → umami, NaCl →
salty); heuristic families; unknown → NO_PREDICTION; mixture
caveat present with the 16.0% figure; DIGITAL class on every
smell/taste result; receptor mode still raising
SenseUnavailable with the acquisition path named; hearing
engine_status reporting the configured tree (and, when
available, resolving into it); touch translation contract
labels and rejections. The two founding tests that pinned
ABSENT counts were adapted to pin the amended counts — the
change is recorded in the test module's docstring as Andy's
order. All other founding tests pass unmodified.

Actual output, system interpreter:

```
Ran 38 tests in 0.386s

OK
```

Actual output, estate venv interpreter (live hearing path):

```
Ran 38 tests in 2.631s

OK
```

## Item 6 — Docs

- `senses/smell.md` (4,828 → 8,880 B) and `senses/taste.md`
  (2,736 → 6,240 B): status DIGITAL, the class definition up
  top, what the channel establishes (predictions, both bases
  named), its error character (incl. the mixture figure), and
  what it is NOT (no receptor; nothing about actual air or
  actual substances). The receptor requirements and the
  acquisition-path sections stand, reworded only where the
  old text asserted a status the amendment changed.
- `senses/touch.md` (4,954 → 6,427 B): the translation entry
  point section.
- `senses/hearing.md` (2,658 → 4,071 B): the live binding
  section, with both interpreters' demonstrated outcomes.
- `README.md` (5,366 → 7,183 B): inventory table amended
  (DIGITAL rows, binding column updated), the founding-fact
  section amended with the DIGITAL definition immediately
  adjacent to the table, a doctrine amendment paragraph, and
  the per-sense index updated.
- `ARCHITECTURE.md` (7,135 → 9,144 B): DIGITAL row added to
  the evidence-class table and the channel table; the
  ArrayBind adapter paragraph rewritten for the wired hearing
  binding, the touch entry point, and the two-mode adapters;
  a paragraph on DIGITAL channels entering at stage two; the
  Tian four-functions table's cognitive-simulation row now
  records smell/taste as the DIGITAL case, and early-warning
  stays No with the reason stated.

## Scans (IrohRedux, per file; findings hand-verified)

Same instrument limits as Section 1, recorded plainly;
fallback proof is execution (38/38 under two interpreters):

- `arraybind/digital.py` — SCANFAIL in the scanner:
  `NameError: name '_PredictionResult__iroh_assign' is not
  defined` — the estate's known dunder-mangling defect on
  dataclass bodies (same root cause as registry.py in
  Section 1). Not a code defect: the module imports and is
  exercised throughout the suite.
- `arraybind/registry.py` — SCANFAIL, same known defect
  (`_ChannelSpec__iroh_assign`).
- `arraybind/adapters.py`, `arraybind/array.py`,
  `arraybind/__init__.py` — NOSCAN: standalone per-file
  analysis stops at the relative-import ImportError, as in
  Section 1. All three are imported and exercised by the
  suite.
- `arraybind/errors.py` — scanned, findings: **[]** (clean).
- `tests/test_arraybind.py` — the scanner executed the module
  and stopped at its `unittest.main()` guard (SystemExit:
  exit code 2, scanner-context artifact); no findings.
  Verified by the real runs above.
- Markdown — NOSCAN, as at founding (scanner parses it as
  code). Fallback: the grep below.

## Overclaim grep (extended for this build)

Ran over all `*.md` and `*.py`: the Section-1 patterns plus
receptor language applied to Samus ("Samus smells/tastes/
detects", "can smell", "can taste", "detects odor",
"detect(s) odor/smell/taste", "smell: present",
"five senses present", "all five present"). **Clean.** Every
hit is a negation or a record: README's "not a padded
five-for-five" (doctrine), Section 1's own grep log,
BUILD-NOTE.md's founding "Blob-verified 5/5 exact"
(push-verification figure, not a senses claim), and the
registry's residue line "not predicted smells" — a negation
inside the DIGITAL channel's own limits. No sentence in the
repo states or implies that Samus smells, tastes, or detects
anything.

## Files changed in this build

- New: `arraybind/digital.py` (20,140 B).
- Code: `arraybind/registry.py` (6,947 → 9,797 B),
  `arraybind/adapters.py` (11,087 → 20,209 B),
  `arraybind/array.py` (4,998 → 5,498 B),
  `arraybind/errors.py` (docstring only, 1,437 B),
  `arraybind/__init__.py` (1,386 → 1,960 B),
  `tests/test_arraybind.py` (8,482 → 16,292 B).
- Docs: README.md, ARCHITECTURE.md, senses/smell.md,
  senses/taste.md, senses/touch.md, senses/hearing.md (sizes
  above); this note appended.
- Untouched: everything in Mystic-AudioSense, CROSS-MODAL.md,
  BUILD-NOTE.md, senses/sight.md, the reference clones.

## Blocked / not done

- Nothing pushed — parent's step, per the order.
- The hearing engine is live only under the estate venv's
  interpreter; under the bare system interpreter the adapter
  reports the exact blocker (librosa). Making it live there
  would mean installing the engine's dependency stack into
  the system Python — an environment change, not a code fix,
  and not this build's call.
- Smell and taste have no receptors. This build gave them
  honest models, labelled as models, with the receptor mode
  still failing closed — the most that "digitally" can
  truthfully mean.
