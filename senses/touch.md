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
