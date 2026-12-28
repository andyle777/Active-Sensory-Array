# Touch

**Status: PROXY** — the thinnest channel in the Array.

## The honest account

Samus has no tactile sensor. Nothing in her intake measures
pressure, texture, temperature, or contact force. What arrives
instead are **proxy signals**:

- Device and interface events — taps, clicks, commands — which
  record that a human acted, not what anything felt like.
- Haptics on the user's devices are **output only**: a vibration
  sent is not a surface felt.

Saying so plainly is the file's job. An absent sense recorded
honestly beats a padded one, and a proxy labelled as a proxy
beats a proxy dressed as a sense.

**Evidence class: PROXY** — for the fact of interaction, and
nothing past it.

## Residue

Effectively the whole sense: texture, pressure, temperature,
softness, slip, pain. None of it is inferable from the proxy
signals above.

## The research reference

VisGel (Li et al., CVPR 2019) is what a real vision↔touch
channel looks like: a GelSight optical tactile sensor on a KUKA
arm, ~200 objects touched more than 12,000 times, more than
3 million paired visual/tactile images, and a learned translation
that holds in both directions — with its own residue admitted
(colour does not cross from touch; softness does not cross from
sight). Estate note:
`~/workspace/research_notes/SENSORIUM-VISGEL-2019.md`.

## The translation entry point (added 29 Dec 2026)

The VisGel pairing above is now an entry point in code:
`TouchAdapter.estimate_from_image(image_ref, estimate=None)`
in `arraybind`. It implements the TRANSLATION contract —
interface, validation, and honest labelling — under the
pairing the Array's cross-modal guard already permits:

- **PAIRED for the translation claim**: sight→touch
  translation rests on VisGel's paired data, and the returned
  reading carries evidence class PAIRED saying so.
- **PROXY for the channel**: the reading's status stays
  PROXY. An estimate of texture from a photograph is not
  touch, and the structure refuses to let the PAIRED claim
  launder the channel into one.
- **The estimator is Samus, via the contract** — the same
  pattern as the sight adapter. The method contains no vision
  model and generates no values: called without an estimate,
  it returns the contract framing with the estimate
  outstanding; a supplied estimate is validated and framed,
  never authored by the adapter.
- **The pairing's own residue is enforced.** VisGel admits
  softness does not cross from sight (and colour does not
  cross from touch). The entry point therefore accepts only
  surface-appearance properties — texture, roughness, surface
  pattern, material appearance — and *rejects* softness,
  pressure and temperature rather than estimating them
  anyway. What the pixels don't carry, the contract doesn't
  carry either.

## The organising reference — Kaboli (2026)

The field's own map for everything below is Kaboli's review of
tactile-based robotic manipulation (arXiv:2612.00432; estate
note `~/workspace/research_notes/SENSORIUM-TACTILE-MANIPULATION-REVIEW-2026.md`).
It organises the field by function in a perception–prediction–
action loop — sensing, perception, active perception, physical
inference, predictive modelling, planning, adaptive control,
continual learning — and states the premise this file's residue
section rests on: friction, compliance, incipient slip, contact
pressure and everything under occlusion exist only in
interaction, so touch is not an auxiliary channel but the sole
source for a class of facts. It also carries the field's
self-criticism (sensor-specific representations, weak
cross-embodiment generalisation, few contact-rich benchmarks,
no standardised measure of tactile information utility).
Cited as the organising reference — a review, not doctrine,
and not evidence about this Array.

## Field references (cloned read-only, 29 Dec 2026)

Reference clones live outside this repo at
`~/workspace/active-sensory-array-references/` — read as text
under the execution-risk gate, never executed, cited here as
field references and not adopted code.

- **Minsight** (martius-lab/Minsight-sensor, head `a6f46447`) —
  what a real receptor looks like as open hardware: a
  fingertip-sized vision-based tactile sensor (MPI for
  Intelligent Systems; *Advanced Intelligent Systems* 2023)
  publishing full manufacturing files (CAD, PCB, code) and
  outputting high-resolution 3D contact-force maps at 60 Hz,
  mean absolute force error 0.07 N. This is the class of
  device the "what a real channel would take" section below
  means.
- **See, Hear, and Feel** (JunzheJosephZhu/see_hear_feel,
  head `99845312`) — the CoRL 2022 system (Gao et al.,
  Stanford): camera, contact microphone and vision-based
  tactile sensor fused by self-attention for robotic
  manipulation (dense packing, pouring). Filed here as the
  fusion-side companion to VisGel's translation: three real
  channels, each with a sensor, fused — the opposite end of
  the evidence scale from this channel's proxy.
- **Tactile** (yliust/Tactile, head `73b77fae`) — cited for
  what it actually is, which is not a tactile sensor: an
  accessibility-first operating layer that has agents work
  through UI accessibility semantics (roles, names, states,
  invocable actions) instead of guessed pixels. Its relevance
  to this file is the proxy layer itself: it is the most
  developed statement of the Array's actual touch intake —
  interaction mediated by interface structure — and it changes
  nothing about the status. Feeling the structure of software
  is a metaphor with a protocol attached; the residue above
  stands.

## What a real channel would take

- A receptor first. The hardware literature is Bag et al.
  (2025), "Bio-Inspired Sensory Receptors for
  Artificial-Intelligence Perception," *Advanced Materials*,
  DOI 10.1002/adma.202403150 — bio-inspired receptors with
  synaptic plasticity for AI perception, with sensor design,
  integration and scalability as the open challenges (review,
  abstract read; cited as reference, not doctrine). A channel
  is made of a receptor, not an API call.
- A tactile sensor in the intake path — GelSight-class optical
  sensing, or pressure/temperature arrays — producing signals
  Samus actually receives.
- Paired data against the other channels before any cross-modal
  claim is made (CROSS-MODAL.md).

Until both exist, this file stays PROXY.
