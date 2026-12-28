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
| **DIGITAL** | Prediction from a model of the modality; no receptor. Outputs are predictions about named inputs and carry the model's error character. Added at Andy's order, 29 Dec 2026. |

## Channels

| Sense | Intake today | Evidence class | Residue (un-inferable) |
|---|---|---|---|
| Sight | Images, photos, screenshots, visual grounding | DIRECT | Touch properties (softness, texture as felt); anything outside the frame |
| Hearing | Voice, audio files, transcription; spoken audio out | DIRECT for speech content; CONTESTED for emotion | Speaker's internal state read from voice alone |
| Touch | Device/UI events only; haptics are output | PROXY | Texture, pressure, temperature, softness — all of it |
| Smell | Molecular identity (name / SMILES) into the model — no air is sampled | DIGITAL | The air itself: everything a receptor would report about a real sample |
| Taste | Molecular identity (name / structure) into the model — no substance is sampled | DIGITAL | The substance itself: composition in solution, intensity, thresholds |

Per-sense detail: `senses/*.md`. Translation rules and the full
table: `CROSS-MODAL.md`.

## The binding layer: ArrayBind

Since 29 Dec 2026 the channel model above has a code layer:
`arraybind/`, a stdlib-only Python package (the estate's own
ArrayBind-min — the Sensorium licence screen found 0 of 11
external binding candidates cleanly adoptable, so the layer was
built here rather than adopted). Its shape mirrors the pipeline:

```
registry → adapters → evidence-class enforcement → consumers
```

- **Registry** (`arraybind/registry.py`) — one ChannelSpec per
  sense: name, status, evidence class, what it establishes, its
  un-inferable residue, and its binding. The registry is the
  code mirror of the channel table above and README's founding
  inventory; if code and documents disagree, the documents
  govern and the registry is the bug.
- **Adapters** (`arraybind/adapters.py`) — one per sense. Sight
  validates image references and frames readings as DIRECT
  (perception itself is Samus; the adapter is the contract).
  Hearing binds Mystic-AudioSense for real, through configured
  paths to the estate tree — live where the engine's
  environment exists (demonstrated under the estate venv,
  29 Dec 2026), and reporting the exact blocker (the missing
  interpreter dependency) where it does not — and labels every
  prosody/emotion structure CONTESTED. Touch returns
  PROXY-labelled readings for device/UI events, fails closed
  on any tactile property, and frames vision→tactile ESTIMATES
  under the VisGel TRANSLATION pairing (PAIRED for the
  translation claim, PROXY for the channel; the estimator is
  Samus via the contract). Smell and taste are two-mode
  adapters: the receptor mode stays fail-closed — every
  sensing call raises `SenseUnavailable` naming the receptor
  path a real channel would require (the estate's cpu_seat
  pattern) — while the digital mode (`arraybind/digital.py`)
  predicts descriptors/qualities from molecular identity off a
  reference table and functional-group heuristics, every
  result labelled DIGITAL with its basis named, and unknowns
  returned as NO_PREDICTION rather than invented.
- **Evidence-class enforcement** (`arraybind/array.py`) — the
  Array facade dispatches by sense name, returns the honest
  `inventory()`, and guards cross-modal requests against the
  CROSS-MODAL.md table (see that file). A reading carries its
  evidence class and residue in the same structure as its
  claim, so a consumer cannot take the claim and drop the
  limits.
- **Consumers** — anything in the estate that needs a sense
  goes through the facade and receives the labelled structure,
  never a bare value.

Binding a channel in code is not adding a channel, and
modelling a modality is not sensing it. The founding
inventory was 2 / 1 / 2; the current one — 2 present / 1 proxy
/ 2 digital / 0 absent — moved only where Andy's order of
29 Dec 2026 moved it, and the package's test suite
(`tests/test_arraybind.py`) pins the current counts so neither
direction of drift is quiet.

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

The DIGITAL channels are the exception that states the rule.
Smell and taste now enter the pipeline at stage two, not stage
one: their input is a molecule's *identity* (a name, a SMILES
string) supplied in conversation, and what passes the evidence
gate is a prediction stamped DIGITAL — the model of the
modality standing where a receptor would stand, labelled so
that no consumer can mistake the stamp for a signal. Stage one
still has nothing to admit from the air or from a solution,
and the files keep saying so.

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
| Cognitive simulation | Partial — visual reasoning over seen images; simulating *other* senses is PAIRED-or-nothing (CROSS-MODAL.md) | Partial — over heard content only | No — no signal to simulate from | **Yes — this row is exactly what a DIGITAL channel is:** prediction from a model of the modality, labelled DIGITAL | **Yes — the same:** prediction from a model of the modality, labelled DIGITAL |
| Perceptual enhancement | Yes, narrow — grounding and close reading of supplied images | Yes, narrow — transcription of supplied audio | No | No — a model extends no channel; there is no channel to extend | No — the same |
| Adaptive adjustment | No standing loop | No standing loop | No | No | No |
| Early warning | No standing watch | No standing watch | No | Would be the classic case (leaks, spoilage) — but a model of named molecules is not a watch on air: **No** | No |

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
