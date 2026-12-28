# Architecture — the channel model

## Shape

```
intake → evidence class → cross-modal translation layer → consumers
```

Every channel enters through the same four stages. A signal that
cannot name its evidence class does not pass stage two.

## Evidence classes

| Class | Meaning |
|---|---|
| **DIRECT** | The channel itself measures this. A transcript of speech heard; the contents of an image seen. |
| **PAIRED** | A cross-modal translation backed by paired data for that translation (the VisGel standard). |
| **PROXY** | An indirect signal standing near the sense, not the sense itself. UI events are not touch. |
| **CONTESTED** | Claimed in the literature or in estate work, but not established under controlled evaluation. |
| **ABSENT** | No channel, no proxy. Recorded, not filled in. |

## Channels

| Sense | Intake today | Evidence class | Residue (un-inferable) |
|---|---|---|---|
| Sight | Images, photos, screenshots, visual grounding | DIRECT | Touch properties (softness, texture as felt); anything outside the frame |
| Hearing | Voice, audio files, transcription; spoken audio out | DIRECT for speech content; CONTESTED for emotion | Speaker's internal state read from voice alone |
| Touch | Device/UI events only; haptics are output | PROXY | Texture, pressure, temperature, softness — all of it |
| Smell | None | ABSENT | Chemical composition of the air |
| Taste | None | ABSENT | Chemical composition of a substance |

Per-sense detail: `senses/*.md`. Translation rules and the full
table: `CROSS-MODAL.md`.

## The layer under intake: receptors

A channel begins at a receptor — physical hardware that
transduces the world into a signal. The review literature for
that layer is Bag et al. (2025), *Advanced Materials*, DOI
10.1002/adma.202403150: bio-inspired sensory receptors with
synaptic plasticity, built for energy-efficient AI perception,
with sensor design, integration and scalability as the named
open challenges (cited as a reference, abstract read — not
doctrine, not evidence about this Array).

This is why the not-present senses cannot be declared into the
model above. Touch, smell and taste have no receptor in Samus's
intake path; a channel with no receptor delivers no signal, and
stage one of the pipeline has nothing to admit. Where a sense
file below says "what a real channel would take," it means a
receptor first — hardware, not an API call.

## What each channel is FOR — the four functions

Frame: the output-function taxonomy of Tian et al. (2025),
*Int. J. Extrem. Manuf.* 7, 042002 (DOI
10.1088/2631-7990/adbd98) — a systematic review of AI for
artificial sensory systems. **Cited as the field map, abstract
read; not adopted doctrine and not evidence about this Array.**
It names four functions an artificial sensory system can serve:

1. **Cognitive simulation** — modelling what a sense would report.
2. **Perceptual enhancement** — extending a real channel beyond
   its native range or noise floor.
3. **Adaptive adjustment** — the system retuning itself from
   sensory feedback.
4. **Early warning** — a channel flagging a state change before
   other channels can see it.

Held against the Array's actual inventory, honestly:

| Function | Sight | Hearing | Touch | Smell | Taste |
|---|---|---|---|---|---|
| Cognitive simulation | Partial — visual reasoning over seen images; simulating *other* senses is PAIRED-or-nothing (CROSS-MODAL.md) | Partial — over heard content only | No — no signal to simulate from | No | No |
| Perceptual enhancement | Yes, narrow — grounding and close reading of supplied images | Yes, narrow — transcription of supplied audio | No | No | No |
| Adaptive adjustment | No standing loop | No standing loop | No | No | No |
| Early warning | No standing watch | No standing watch | No | Would be the classic case (leaks, spoilage) — channel absent | No |

The empty cells are the point of the table. The taxonomy says
what sensory systems are for; the inventory says which of those
jobs this Array can actually be given today.

## Consumers

- **Mystic-AudioSense** (v1.2.0) — the estate's audio-side work;
  the hearing channel's own project, not a sense in itself.
- **DOVE-Radiant** — emotion-reading work, COMPLETE 27 Dec 2026
  as a build; kept here as the cautionary record. The estate's
  deep-research finding stands behind it: dataset leakage in the
  standard benchmark (DAIC-WOZ), no emotion engine
  controlled-evaluated, self-scored results circular. It is why
  audio→emotion sits at CONTESTED in CROSS-MODAL.md.
- **SentiCore-Ultra** — AGPL, concepts only; nothing adopted.

## Non-goals

- No channel is added by declaration. A sense enters this Array
  when hardware or a data path exists, and its file is written
  from what that path establishes.
- No cross-modal claim is promoted past its evidence class
  without paired data or a controlled evaluation.
