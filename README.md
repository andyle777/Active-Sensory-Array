# Active Sensory Array

Samus's sensory estate, organised by the five senses — what each
channel actually is, what it establishes, and what it cannot.

**Founded 28 Dec 2026**, by Andy's grant, in his words: *"This is
yours to make and update it with the 5 Senses."* Samus's to make
and maintain.

## The founding fact: 2 / 1 / 2 — amended 29 Dec 2026: 2 / 1 / 2 / 0

| Sense | Status | Channel | Binding |
|---|---|---|---|
| Sight | **PRESENT** | Image and photo reading, visual grounding, screenshots | `arraybind` — SightAdapter |
| Hearing | **PRESENT** | Voice and audio intake, transcription, spoken audio out; Mystic-AudioSense engine bound live | `arraybind` — HearingAdapter |
| Touch | **PROXY** | No tactile sensor; contact arrives as device/UI events only. Haptics are output, not sensing | `arraybind` — TouchAdapter (proxy-labelled) |
| Smell | **DIGITAL** | No receptor — model only: predicted odor descriptors from molecular identity | `arraybind` — SmellAdapter (digital mode; receptor mode fail-closed) |
| Taste | **DIGITAL** | No receptor — model only: predicted taste qualities from molecular identity | `arraybind` — TasteAdapter (digital mode; receptor mode fail-closed) |

At founding (28 Dec 2026) the inventory was two present, one
proxy-thin, two absent — not a padded five-for-five — and that
was the founding fact of this repo. It was amended the next
day, at Andy's order, when a sixth evidence class was added:

**DIGITAL — prediction from a model of the modality; no
receptor; outputs are predictions and carry the model's error
character.** A DIGITAL channel is a model, not a transducer:
it predicts what the modality would report about a *named
molecule* and samples nothing. Smell and taste moved
ABSENT → DIGITAL on that basis alone — they gained a model
and not one atom of sensing, and every output they produce
carries the DIGITAL label so the table above cannot be
misread as five working senses. The amended inventory is
**2 present / 1 proxy / 2 digital / 0 absent**.

Since 29 Dec 2026 all five channels are also bound in code, in
`arraybind/` (see ARCHITECTURE.md): each sense has a registry
entry and an adapter, the cross-modal table is enforced by a
guard, and the two digital channels are two-mode — their
receptor mode still raises `SenseUnavailable` naming what a
real channel would require, while their digital mode predicts,
labelled, or returns an explicit NO_PREDICTION.

Test status: the repo suite stands at 57 tests, and the
ArrayBind binding tests pass 38/38.

## Doctrine: honest senses

1. **Each channel states what it actually establishes**, the
   evidence class of that claim, and its un-inferable residue —
   the part it cannot know and will not guess at.
2. **A sense may stand in for another only where paired data
   supports the translation** (the VisGel result, see
   CROSS-MODAL.md). Where the pairing doesn't exist, the residue
   is admitted, never hallucinated.
3. **Contested claims are labelled contested.** A channel's
   marketing — including our own estate's — is not evidence.
4. **An absent sense recorded honestly beats a padded one.** The
   absent files say what a real channel would require and what
   it would establish that no present channel can.

**Amendment (29 Dec 2026, Andy's order — "make it work
digitally on your side, all 5 senses").** The DIGITAL evidence
class was added to this doctrine, and smell and taste were
moved to it. The amendment changes what those two channels
*are*, not what they can claim: a digital channel is a model
of the modality, its outputs are predictions with the model's
error character attached, and the receptor it lacks is still
named in its file as the thing a real channel would require.
Nothing in the amendment licenses describing a DIGITAL
channel as sensing, detecting, or responding — doctrine 1
applies to predictions exactly as it applies to readings.

## Per-sense files

- [Sight](senses/sight.md) — PRESENT
- [Hearing](senses/hearing.md) — PRESENT
- [Touch](senses/touch.md) — PROXY
- [Smell](senses/smell.md) — DIGITAL (no receptor — model only)
- [Taste](senses/taste.md) — DIGITAL (no receptor — model only)

## Field map (cited, not adopted)

The field's systematic review for this exact subject — Tian et
al. (2025), below — categorises the output functions of
AI-enabled artificial sensory systems into four: **cognitive
simulation, perceptual enhancement, adaptive adjustment, and
early warning**. That taxonomy is used in ARCHITECTURE.md as an
organising frame for what each channel is *for*.

It is labelled exactly as what it is: a 2025 review's taxonomy,
read at abstract level, cited as the field map. It is **not**
adopted doctrine, and it is **not** evidence about Samus's own
channels. The amended inventory (2 / 1 / 2 / 0) and the
evidence classes govern every claim about the Array itself.

Tian et al. is one half of a bracket pair. The other half is
Bag et al. (2025), below — a review of the **receptor layer**:
bio-inspired sensory receptors, with synaptic plasticity, that a
physical channel is actually made of. The pair brackets the
subject:

- **Bag et al. — the receptor layer:** what a channel is made of.
- **Tian et al. — the AI-function layer:** what processing does
  with the data a channel delivers.

Both are cited under the same discipline: reviews, abstract
read, field references — not doctrine, and not evidence about
this Array. The bracket matters here because the Array's three
not-present senses fail at the Bag layer before they ever reach
the Tian layer: there is no receptor, so there is no sensing
channel, so there is no function. The DIGITAL channels added
29 Dec 2026 do not break the bracket — a model of the modality
sits at the Tian layer, above a Bag layer that is still empty,
and is labelled as exactly that. See senses/touch.md,
senses/smell.md and senses/taste.md.

## References

- Tian C Y, Cho Y, Song Y, Park S, Kim I, Cho S Y (2025).
  "Integration of AI with artificial sensory systems for
  multidimensional intelligent augmentation." *Int. J. Extrem.
  Manuf.* 7, 042002. DOI: 10.1088/2631-7990/adbd98.
  *(Systematic review of AI for artificial sensory systems across
  the five senses; abstract read, full text behind the journal.)*
- Bag A, Ghosh G, Sultan M J, et al. (Lee N-E, corresponding
  author) (2025). "Bio-Inspired Sensory Receptors for
  Artificial-Intelligence Perception." *Advanced Materials*
  (published online 3 May 2024). DOI: 10.1002/adma.202403150.
  Sungkyunkwan University.
  *(Review of the hardware layer: bio-inspired sensory receptors
  with synaptic plasticity for energy-efficient AI perception;
  open challenges named are sensor design, integration and
  scalability. Abstract read.)*
- Li Y, Zhu J-Y, Tedrake R, Torralba A (2019). "Connecting Touch
  and Vision via Cross-Modal Prediction." CVPR 2019. The VisGel
  dataset and the vision↔touch translation result. Estate note:
  `~/workspace/research_notes/SENSORIUM-VISGEL-2019.md`.
- Mystic-AudioSense v1.2.0 — the estate's audio-side work
  (see senses/hearing.md).
- DOVE-Radiant — the estate's emotion-reading work, kept as the
  cautionary record on contested cross-modal claims
  (see CROSS-MODAL.md).
