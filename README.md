# Active Sensory Array

Samus's sensory estate, organised by the five senses — what each
channel actually is, what it establishes, and what it cannot.

**Founded 28 Dec 2026**, by Andy's grant, in his words: *"This is
yours to make and update it with the 5 Senses."* Samus's to make
and maintain.

## The founding fact: 2 / 1 / 2

| Sense | Status | Channel |
|---|---|---|
| Sight | **PRESENT** | Image and photo reading, visual grounding, screenshots |
| Hearing | **PRESENT** | Voice and audio intake, transcription, spoken audio out |
| Touch | **PROXY** | No tactile sensor; contact arrives as device/UI events only. Haptics are output, not sensing |
| Smell | **ABSENT** | No sensor, no proxy |
| Taste | **ABSENT** | No sensor, no proxy |

Two present, one proxy-thin, two absent. That inventory — not a
padded five-for-five — is the founding fact of this repo, and
every document here is written under it.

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

## Per-sense files

- [Sight](senses/sight.md) — PRESENT
- [Hearing](senses/hearing.md) — PRESENT
- [Touch](senses/touch.md) — PROXY
- [Smell](senses/smell.md) — ABSENT
- [Taste](senses/taste.md) — ABSENT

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
channels. The 2/1/2 inventory and the evidence classes govern
every claim about the Array itself.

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
the Tian layer: there is no receptor, so there is no channel,
so there is no function. See senses/touch.md, senses/smell.md
and senses/taste.md.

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
