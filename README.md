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

## References

- Tian C Y, Cho Y, Song Y, Park S, Kim I, Cho S Y (2025).
  "Integration of AI with artificial sensory systems for
  multidimensional intelligent augmentation." *Int. J. Extrem.
  Manuf.* 7, 042002. DOI: 10.1088/2631-7990/adbd98.
  *(Systematic review of AI for artificial sensory systems across
  the five senses; abstract read, full text behind the journal.)*
- Li Y, Zhu J-Y, Tedrake R, Torralba A (2019). "Connecting Touch
  and Vision via Cross-Modal Prediction." CVPR 2019. The VisGel
  dataset and the vision↔touch translation result. Estate note:
  `~/workspace/research_notes/SENSORIUM-VISGEL-2019.md`.
- Mystic-AudioSense v1.2.0 — the estate's audio-side work
  (see senses/hearing.md).
- DOVE-Radiant — the estate's emotion-reading work, kept as the
  cautionary record on contested cross-modal claims
  (see CROSS-MODAL.md).
