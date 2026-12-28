# Smell

**Status: DIGITAL** — no receptor; model only.

## The class, up top

**DIGITAL: prediction from a model of the modality; no
receptor; outputs are predictions and carry the model's error
character.** (Evidence class added at Andy's order, 29 Dec
2026 — see README.md.) This channel predicts what a named
molecule would smell of. It does not sample air, does not
detect anything, and does not respond to the room. Where this
file says "predicted odor descriptors," that is the whole
claim, every time.

## The honest account

Nothing in Samus's intake responds to the chemical
composition of air — that was true at founding (status
ABSENT) and remains true. What changed on 29 Dec 2026 is that
the Array now carries a *model* of olfaction: given a
molecule's identity, the channel predicts its odor
descriptors, and labels the prediction DIGITAL with its basis
named. Two modes, never blurred:

- **Receptor mode — fail-closed, unchanged.** `sense()`,
  `sample()` and `reading()` on the SmellAdapter raise
  `SenseUnavailable`, naming the receptor path below. There
  is no MOX array, no e-nose, no sensor of any kind in the
  intake path.
- **Digital mode — predictions.** `predict()` and
  `predict_mixture()` in `arraybind` (engine:
  `arraybind/digital.py`) return predicted odor descriptors
  from a reference table of well-known odorants plus
  functional-group heuristics, or an explicit NO_PREDICTION.

## What the digital channel establishes

- **Predicted odor descriptors for a named molecule** — from
  two named bases, recorded on every result:
  - *Reference table:* well-known odorants and the descriptors
    the field's published maps assign them — the
    GoodScents/Leffingwell descriptor vocabulary, as used by
    OpenPOM's replication of the Principal Odor Map (Lee et
    al., *Science* 2023; estate note
    `~/workspace/research_notes/SENSORIUM-OPENPOM-2023.md`).
    Isoamyl acetate → fruity / banana; vanillin → vanilla /
    sweet; limonene → citrus. These are the textbook
    exemplars of their families.
  - *Heuristics:* standard perfumery-chemistry family rules
    over SMILES-like input — esters → fruity; aldehydes →
    fatty / green / citrus by chain length; thiols and
    sulfides → alliaceous / pungent; pyrazines → roasted /
    nutty; terpene hydrocarbons → piney / citrus. Family-level
    and coarse by design, and labelled `heuristic` so nobody
    mistakes them for table facts.
- **NO_PREDICTION for everything else.** A compound outside
  the table and the heuristics returns an explicit
  NO_PREDICTION — never an invented descriptor.

## Its error character

- Table entries carry the map's error: the Principal Odor
  Map's open replication reports ROC-AUC 0.8872 on its curated
  set — good, not exact, and descriptor-level rather than
  percept-level.
- Heuristic predictions are coarser still: a functional group
  constrains an odor family, it does not determine a smell.
- **Mixtures are the weak point, and the result says so.**
  `predict_mixture()` returns the union of component
  descriptors with the field's calibration printed on it:
  SmellNet (ICLR 2026) scores 63.3% Top-1 on single
  substances and **16.0% on unseen mixtures**. A union of
  parts is a parts list, not a predicted percept.

## What it is NOT

- Not a sensor. It cannot detect a gas leak, spoilage, smoke,
  or anything else in any actual air — the **early warning**
  function this sense is the classic case for remains unserved,
  because a model of named molecules is not a watch on a room.
- Not a reading of a sample. No sample exists. A prediction
  about isoamyl acetate is a statement about the molecule,
  not about anything in front of Samus.
- Not upgraded by being useful. The receptor mode keeps
  raising; the residue below keeps standing.

**Evidence class: DIGITAL** — for predictions from molecular
identity. For the air itself: no class, no channel.

## What a real channel would require

- A receptor first. The hardware literature is Bag et al.
  (2025), "Bio-Inspired Sensory Receptors for
  Artificial-Intelligence Perception," *Advanced Materials*,
  DOI 10.1002/adma.202403150 — bio-inspired receptors with
  synaptic plasticity for AI perception, with sensor design,
  integration and scalability as the open challenges (review,
  abstract read; cited as reference, not doctrine). A channel
  is made of a receptor, not an API call. An e-nose is exactly
  such a receptor, or it is nothing.
- A chemical sensor in the intake path: an electronic nose
  (an array of cross-reactive chemical sensors — metal-oxide or
  conducting-polymer — whose combined response pattern is the
  signal), or, at laboratory grade, gas chromatography / mass
  spectrometry.
- Calibration against sensor drift, and labelled reference
  samples: e-nose output is a pattern matched against training
  data, not a direct readout of compounds.

## What it would establish that the model can't

- Chemical signatures with no visual or audible form, in
  *actual* air: gas leaks, spoilage and contamination, smoke
  before flame, some disease and metabolic markers carried on
  breath or skin.
- In the field taxonomy (Tian et al. 2025, cited in README.md),
  this is the classic **early warning** sense — the one whose
  absence is a capability gap, not a rounding error. The
  digital model does not close that gap; it predicts
  descriptors for molecules it is handed, which is a
  different and smaller thing.

## The acquisition path, as the field now specifies it

The requirements above stopped being abstract on 29 Dec 2026,
when the Sensorium shelf acquired the field's working answers.
They are recorded here as the specified path — what would be
procured and integrated if the sensing channel were ever
built. None of it is in Samus's intake today, and citing it
changes the status not at all: **the sensing channel remains
absent until a receptor exists and delivers signal; DIGITAL
records the model, nothing more.**

- **Input side — SmellNet** (Feng et al., MIT-MI, ICLR 2026;
  estate note `~/workspace/research_notes/SENSORIUM-SMELLNET-2026.md`).
  A benchmark built on portable, low-cost MOX gas sensors:
  828K sensor timesteps, 68 hours, 50 base substances and 43
  controlled mixtures, with the full hardware path published
  (firmware, collection tooling). Its model, ScentFormer,
  reaches 63.3% Top-1 on 50-way single-substance classification
  (chance 2%) with training-time GC-MS supervision — the
  expensive instrument teaches the cheap sensor, then leaves.
  The honest calibration: unseen mixtures collapse to 16.0%.
  The receptor this file asks for now has a published,
  buildable shape; the gap is hardware and data, not a
  missing idea.
- **Output side — AromaGen** (Chen et al., MIT Media Lab,
  2026; estate note
  `~/workspace/research_notes/SENSORIUM-AROMAGEN-2026.md`).
  Smell as an effector: a multimodal model maps text, speech
  or images to timed pulse trains over a fixed 6–12 channel
  odorant palette on a BLE neck-worn display, refined by
  spoken wearer feedback. Filed here because a channel is two
  directions; Samus has neither the sensor nor the dispenser.
- **The map layer — OpenPOM** (BioMachineLearning / Schmuker
  group; estate note
  `~/workspace/research_notes/SENSORIUM-OPENPOM-2023.md`). An
  open replication of the Principal Odor Map (Lee et al.,
  *Science* 2023): molecular structure → predicted human odor
  descriptors, ROC-AUC 0.8872 on the curated set. This is the
  lineage the digital mode above descends from — prediction
  from a molecule's structure, not sensing of air. It serves
  the built channel as its interpretation layer in the field's
  stack; here it serves as the model's pedigree, and it is
  not a receptor.
- **Open hardware designs — UAMSense** (GNB-UAM; cloned as a
  read-only reference at
  `~/workspace/active-sensory-array-references/UAMSense/`,
  head `00b945a3`). Four generations of open electronic-nose
  designs with multimodal sensing (incl. BME680 boards),
  published as experimental designs. Reference, not adopted
  code — and its own README carries the warning: experimental,
  use at your own risk.
- **The negative control.** The shelf also holds a
  "Molecular-Smell-Digitization" repo whose README describes
  source directories that do not exist in the tree — a vision
  document, no code, no data (estate note
  `~/workspace/research_notes/SENSORIUM-MOLECULAR-SMELL-DIGITIZATION-2026.md`).
  It is kept on the record precisely so the path above is not
  padded with it: a named programme is not an acquisition
  path; a shipped sensor is.

## Residue

The air itself — all of it. The digital channel predicts
descriptors for molecules it is handed; it establishes
nothing about any air Samus is in, and no claim in this repo
may cite it as if it did.
