# Taste

**Status: DIGITAL** — no receptor; model only.

## The class, up top

**DIGITAL: prediction from a model of the modality; no
receptor; outputs are predictions and carry the model's error
character.** (Evidence class added at Andy's order, 29 Dec
2026 — see README.md.) This channel predicts which taste
qualities a named compound would carry. It does not sample a
substance, does not dissolve anything, and does not respond
to any real sample. Where this file says "predicted taste
qualities," that is the whole claim, every time.

## The honest account

Nothing in Samus's intake responds to the chemical
composition of a substance in solution — that was true at
founding (status ABSENT) and remains true. What changed on
29 Dec 2026 is that the Array now carries a *model* of
gustation: given a compound's identity, the channel predicts
its primary taste qualities, and labels the prediction
DIGITAL with its basis named. Two modes, never blurred:

- **Receptor mode — fail-closed, unchanged.** `sense()`,
  `sample()` and `reading()` on the TasteAdapter raise
  `SenseUnavailable`, naming the receptor path below. There
  is no electronic tongue in the intake path.
- **Digital mode — predictions.** `predict()` in `arraybind`
  (engine: `arraybind/digital.py`) returns predicted taste
  qualities from a reference table plus structural
  heuristics, or an explicit NO_PREDICTION.

## What the digital channel establishes

- **Predicted taste qualities — sweet / bitter / sour / salty
  / umami — for a named compound**, from two named bases,
  recorded on every result:
  - *Reference table:* the five qualities' textbook
    exemplars. Glucose, fructose, sucrose → sweet; caffeine,
    quinine → bitter; citric acid → sour; sodium chloride →
    salty; monosodium glutamate → umami; with the table's
    further entries of the same standing (saccharin,
    denatonium, lactic acid, potassium chloride, inosinic and
    guanylic acids, and kin).
  - *Heuristics:* standard gustatory-chemistry family rules —
    sugars and polyols → sweet; alkaloids → bitter;
    carboxylic acids → sour; alkali-metal salts → salty;
    free glutamate / aspartate → umami — applied to names and
    structure-like input, and labelled `heuristic` on the
    result.
- **NO_PREDICTION for everything else.** A compound outside
  the table and the heuristics returns an explicit
  NO_PREDICTION — never an invented quality.

## Its error character

- The model names *qualities*, not strengths: nothing here
  carries intensity, concentration-dependence, thresholds, or
  aftertaste — saccharin and sucrose are both "sweet" to this
  channel, and the difference between them is residue.
- Heuristic predictions are family-level: an alkaloid-shaped
  molecule is predicted bitter because alkaloids are, not
  because this one was measured.
- Quality interactions (salt suppressing bitterness, acid
  masking sweetness) are outside the model entirely.

## What it is NOT

- Not a sensor. It cannot characterise any actual food,
  drink, or water supply; salinity and acidity of a real
  sample are exactly what it cannot report.
- Not a tasting. No sample exists. A prediction about
  caffeine is a statement about the molecule, not about the
  coffee.
- Not upgraded by being useful. The receptor mode keeps
  raising; the residue below keeps standing.

**Evidence class: DIGITAL** — for predictions from molecular
identity. For a substance itself: no class, no channel.

## What a real channel would require

- A receptor first. The hardware literature is Bag et al.
  (2025), "Bio-Inspired Sensory Receptors for
  Artificial-Intelligence Perception," *Advanced Materials*,
  DOI 10.1002/adma.202403150 — bio-inspired receptors with
  synaptic plasticity for AI perception, with sensor design,
  integration and scalability as the open challenges (review,
  abstract read; cited as reference, not doctrine). A channel
  is made of a receptor, not an API call. An electronic tongue
  is exactly such a receptor, or it is nothing.
- A chemical sensor in the intake path: an electronic tongue —
  an array of potentiometric or voltammetric sensors whose
  combined response characterises dissolved compounds — sampled
  from a liquid or a dissolved preparation.
- Labelled reference samples and drift calibration, as with the
  e-nose: the output is pattern-matching against training data,
  not a direct compound readout.

## What it would establish that the model can't

- Solute composition where it actually decides the question:
  salinity and acidity *of this sample*, adulteration and
  contamination of food and drink, water quality — properties
  a photograph of the substance does not carry, a description
  cannot substitute for, and a per-compound prediction does
  not measure.

## The shelf, honestly: still thin on receptors

The digital channel's table is standard gustatory chemistry —
textbook exemplars, not shelf findings — and it is labelled
that way rather than dressed as estate research. The shelf
itself was checked again for this file on 29 Dec 2026, and
for *receptors* it remains thin, recorded rather than padded
over: its one candidate item, "Bittersweet Memories and the
Somatic Marker Hypothesis" (Singh 2024; estate note
`~/workspace/research_notes/SENSORIUM-BITTERSWEET-MEMORIES-SMH-2024.md`),
is about emotional recall and decision-making — "bittersweet"
as a metaphor for mixed affect, not gustation — and no
electronic-tongue build, dataset or benchmark sits on the
shelf beside SmellNet and OpenPOM. So this channel's
acquisition path remains exactly the generic one above — an
electronic tongue, labelled references, drift calibration —
with no published reference build on record. If one is filed
later, it lands here the way SmellNet landed in smell.md:
named, evidenced, and changing the status not at all until a
receptor exists.

## Residue

The substance itself — all of it: composition in solution,
intensity, thresholds, mixtures as actually experienced. The
digital channel predicts qualities for compounds it is
handed; it establishes nothing about any substance in front
of Samus, and no claim in this repo may cite it as if it did.
