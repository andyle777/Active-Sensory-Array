"""The channel registry — the Array's inventory, in code.

One ChannelSpec per sense. The specs are the code-level mirror of
README.md's inventory and ARCHITECTURE.md's channel table:
status, evidence class, what the channel establishes, its
un-inferable residue, and its binding. If this registry and the
documents ever disagree, the documents govern and the registry is
the bug.

The founding inventory (28 Dec 2026) was 2 / 1 / 2 — two
PRESENT, one PROXY, two ABSENT. At Andy's order (29 Dec 2026,
the digital build) a sixth evidence class was added — DIGITAL:
prediction from a model of the modality; no receptor; outputs
are predictions and carry the model's error character — and
smell and taste moved ABSENT -> DIGITAL on that basis alone.
They did not gain receptors, and nothing in this registry may
describe them as sensing. FOUNDING_INVENTORY keeps the founding
counts for the record; CURRENT_INVENTORY is what the suite pins.

Statuses and evidence classes are the exact strings used in the
repo's Markdown: PRESENT / PROXY / DIGITAL / ABSENT and DIRECT /
PAIRED / PROXY / CONTESTED / ABSENT / DIGITAL.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ChannelSpec:
    """One sense, as the Array honestly has it."""

    name: str
    status: str            # PRESENT | PROXY | DIGITAL | ABSENT
    evidence_class: str    # primary class for the channel
    establishes: tuple     # what this channel actually establishes
    residue: tuple         # the un-inferable part; never guessed at
    binding: object        # adapter class name (str) or None
    requires: str = ""     # for absent/proxy: what a real channel takes


SIGHT = ChannelSpec(
    name="sight",
    status="PRESENT",
    evidence_class="DIRECT",
    establishes=(
        "What is in the frame: objects, text, layout, state shown",
        "Counts and positions, when measured with grounding tools",
    ),
    residue=(
        "Touch properties (softness, texture as felt, weight, temperature)",
        "Anything outside the frame, before or after the exposure, "
        "or occluded inside it",
        "A live continuous view — intake is supplied images only",
    ),
    binding="SightAdapter",
)

HEARING = ChannelSpec(
    name="hearing",
    status="PRESENT",
    evidence_class="DIRECT",
    establishes=(
        "Speech content, via transcription — words said, by the "
        "audio as supplied",
        "Sound events present in a supplied recording, at the level "
        "the recording itself supports",
    ),
    residue=(
        "The speaker's emotional or internal state — audio->emotion "
        "is CONTESTED estate-wide (see CROSS-MODAL.md)",
        "Anything outside the recording: no standing microphone, "
        "no ambient listening",
    ),
    binding="HearingAdapter",
)

TOUCH = ChannelSpec(
    name="touch",
    status="PROXY",
    evidence_class="PROXY",
    establishes=(
        "The fact of interaction: device/UI events record that a "
        "human acted",
    ),
    residue=(
        "Texture, pressure, temperature, softness, slip, pain — "
        "effectively the whole sense",
    ),
    binding="TouchAdapter",
    requires=(
        "a tactile receptor in the intake path (GelSight-class "
        "optical sensing, or pressure/temperature arrays) producing "
        "signals Samus actually receives; haptics are output, not "
        "sensing"
    ),
)

SMELL = ChannelSpec(
    name="smell",
    status="DIGITAL",
    evidence_class="DIGITAL",
    establishes=(
        "Predicted odor descriptors for a named molecule, from "
        "a curated reference table and functional-group "
        "heuristics — predictions from a model of the modality "
        "(the OpenPOM / Principal Odor Map lineage), carrying "
        "the model's error character; not a reading of any air",
    ),
    residue=(
        "The chemical composition of any actual air — there is "
        "no receptor; the digital channel does not sample, "
        "detect, or respond to real odorants",
        "Odor of compounds outside the reference table and "
        "heuristic coverage — returned as NO_PREDICTION, "
        "never invented",
        "Mixture percepts — combined predictions are descriptor "
        "unions under a stated accuracy caveat, not predicted "
        "smells",
    ),
    binding="SmellAdapter",
    requires=(
        "a chemical receptor in the intake path: an electronic "
        "nose (an array of cross-reactive chemical sensors — "
        "metal-oxide or conducting-polymer — whose combined "
        "response pattern is the signal; the published reference "
        "build is SmellNet's portable MOX sensor array, "
        "MIT-MI, ICLR 2026), or laboratory-grade gas "
        "chromatography / mass spectrometry; plus calibration "
        "against sensor drift and labelled reference samples. "
        "Until one exists, the receptor mode of this channel "
        "raises SenseUnavailable and only the DIGITAL mode "
        "serves — predictions, not sensing"
    ),
)

TASTE = ChannelSpec(
    name="taste",
    status="DIGITAL",
    evidence_class="DIGITAL",
    establishes=(
        "Predicted taste qualities (sweet / bitter / sour / "
        "salty / umami) for a named compound, from a reference "
        "table and structural heuristics — predictions from a "
        "model of the modality, carrying the model's error "
        "character; not a tasting of any substance",
    ),
    residue=(
        "The chemical composition of any actual substance in "
        "solution — there is no electronic tongue; the digital "
        "channel does not sample or respond to a real sample",
        "Intensity and concentration-dependence — the model "
        "names qualities, not strengths, thresholds, or "
        "aftertastes",
        "Compounds outside the reference table and heuristic "
        "coverage — returned as NO_PREDICTION, never invented",
    ),
    binding="TasteAdapter",
    requires=(
        "a chemical receptor in the intake path: an electronic "
        "tongue — an array of potentiometric or voltammetric "
        "sensors whose combined response characterises dissolved "
        "compounds — sampled from a liquid or a dissolved "
        "preparation; plus labelled reference samples and drift "
        "calibration. Until one exists, the receptor mode of "
        "this channel raises SenseUnavailable and only the "
        "DIGITAL mode serves — predictions, not sensing"
    ),
)

CHANNELS = {spec.name: spec for spec in (SIGHT, HEARING, TOUCH, SMELL, TASTE)}

# The founding inventory, as counts (28 Dec 2026). README.md:
# "Two present, one proxy-thin, two absent." Kept for the
# record; the suite no longer pins the live specs to it —
# Andy's order of 29 Dec 2026 amended the inventory (below).
FOUNDING_INVENTORY = {"PRESENT": 2, "PROXY": 1, "ABSENT": 2}

# The current inventory, as counts, amended at Andy's order
# (29 Dec 2026, the digital build): smell and taste moved
# ABSENT -> DIGITAL when the DIGITAL evidence class was added.
# 2 present / 1 proxy / 2 digital / 0 absent. The tests pin
# this dict to the specs above so the code cannot drift from
# the documents in either direction — no silent upgrade of a
# DIGITAL channel to a sensing one, and no silent downgrade.
CURRENT_INVENTORY = {"PRESENT": 2, "PROXY": 1, "DIGITAL": 2, "ABSENT": 0}


@dataclass(frozen=True)
class Pairing:
    """One row of the CROSS-MODAL.md table, as the guard enforces it."""

    source: str
    target: str
    operation: str   # TRANSLATION | FUSION | BINDING
    basis: str       # the paired result the row rests on


# Only these pairings may be requested through the Array facade.
# Everything else raises CrossModalNotPaired (doctrine 2). Note
# what is NOT here: sight<->hearing TRANSLATION is SPECULATION in
# the table and is not a pairing; smell and taste appear in no
# pairing, because a DIGITAL channel carries predictions, not
# signal — there is nothing to translate from or to — and no
# binding, fusion or emergence upgrades a model into a sensor.
CROSS_MODAL_PAIRINGS = (
    Pairing("sight", "touch", "TRANSLATION",
            "VisGel (Li et al., CVPR 2019): paired visual/tactile "
            "data, >3M pairs; PAIRED in the literature, not "
            "implemented in the Array"),
    Pairing("touch", "sight", "TRANSLATION",
            "VisGel (Li et al., CVPR 2019), reverse direction; "
            "PAIRED in the literature, not implemented in the Array"),
    Pairing("sight", "hearing", "FUSION",
            "OmniVinci (Ye et al., NVlabs, 2025): temporal-"
            "alignment fusion; vendor research, not implemented "
            "in the Array"),
    Pairing("hearing", "sight", "FUSION",
            "OmniVinci (Ye et al., NVlabs, 2025), reverse "
            "direction; vendor research, not implemented in the "
            "Array"),
    Pairing("sight", "hearing", "BINDING",
            "ImageBind (Girdhar et al., Meta AI, CVPR 2023): "
            "image is the hub modality; audio binds to it in the "
            "shared embedding space. PAIRED in the literature, "
            "not implemented in the Array"),
    Pairing("hearing", "sight", "BINDING",
            "ImageBind (Girdhar et al., Meta AI, CVPR 2023): "
            "audio encoded against the image hub. PAIRED in the "
            "literature, not implemented in the Array"),
)


def find_pairing(source, target, operation):
    """Return the Pairing for (source, target, operation), or None."""
    for pairing in CROSS_MODAL_PAIRINGS:
        if (pairing.source == source and pairing.target == target
                and pairing.operation == operation):
            return pairing
    return None
