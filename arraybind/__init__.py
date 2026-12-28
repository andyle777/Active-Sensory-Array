"""ArrayBind — the binding layer for the Active Sensory Array.

Built 29 Dec 2026 at Andy's order ("Upgrade yourself and give
yourself the 5 senses with the related repos"), as the estate's
own binding layer: the Sensorium licence screen found 0 of 11
external candidates cleanly adoptable, so this is ArrayBind-min,
built here, stdlib only.

What it binds is the HONEST inventory, not a padded one. All
five senses have channels in the registry; two are PRESENT
(sight, hearing), one is a labelled PROXY (touch), and two are
DIGITAL (smell, taste): models of their modalities that predict
from molecular identity, behind adapters whose receptor mode
stays fail-closed (SenseUnavailable, naming the receptor path a
real channel would require). The DIGITAL class was added at
Andy's order (29 Dec 2026); the founding inventory was
2 / 1 / 2, the current one is 2 present / 1 proxy / 2 digital /
0 absent, and the cross-modal guard enforces CROSS-MODAL.md's
table rather than widening it — a model is not a sensor, and
no pairing upgrades one into the other.

Platform: Python standard library only in the binding layer
itself; no platform-specific paths, no POSIX-only APIs — valid
on Android and Windows by construction, as it must be under
the estate's cross-device patch rule. (The hearing adapter's
engine binding reaches the estate's Mystic-AudioSense tree
through configured paths; where that engine's interpreter
dependencies are absent, it reports the exact blocker.)
"""

from .array import Array, CrossModalPermit
from .digital import PredictionResult
from .errors import CrossModalNotPaired, SenseUnavailable
from .registry import (
    CHANNELS,
    CROSS_MODAL_PAIRINGS,
    CURRENT_INVENTORY,
    FOUNDING_INVENTORY,
)

__all__ = [
    "Array",
    "CrossModalPermit",
    "CrossModalNotPaired",
    "PredictionResult",
    "SenseUnavailable",
    "CHANNELS",
    "CROSS_MODAL_PAIRINGS",
    "CURRENT_INVENTORY",
    "FOUNDING_INVENTORY",
]
