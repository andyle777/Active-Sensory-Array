"""One-variable-moves evaluation sets for the DIGITAL channels.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source note: GOOGLE-ALCHEMIST-MATERIAL-EDITING-2026.md.

Alchemist's supervision trick: the same scene re-rendered with
ONE material attribute varied at graded strengths, everything
else held exactly fixed — the pair differing only in the target
property is what teaches (and tests) disentanglement. Its
adjudication: the scale is heuristic, not physically
calibrated.

Adapted to the DIGITAL channels, which predict from molecular
identity rather than renders: graded_series() holds a base
compound fixed and varies exactly one named attribute across
graded strengths, running each variant through the channel's
own predictor. Every series is labelled with what its scale
IS — the model's notion of the attribute — and what it is
not: a calibrated physical measurement. That label is the
DIGITAL class's error-character disclosure, applied to
evaluation sets.
"""

from . import digital

SCALE_LABEL = (
    "model's notion of the attribute — a heuristic scale from "
    "the channel's own predictor, NOT a calibrated physical "
    "measurement"
)


def graded_series(channel, base, attribute, variants):
    """Build a one-variable-moves series and predict each point.

    channel: "smell" or "taste". base: the fixed stimulus
    description. attribute: the single attribute that moves.
    variants: iterable of (strength, compound) pairs — compound
    is the base with only `attribute` changed, by construction
    of the caller; this function records the series, predicts
    each point through the channel, and refuses an empty or
    single-point series (a series of one tests nothing).
    """
    if channel not in ("smell", "taste"):
        raise ValueError("graded series are for DIGITAL channels")
    variants = list(variants)
    if len(variants) < 2:
        raise ValueError("a graded series needs at least two strengths")
    predict = (digital.predict_odor if channel == "smell"
               else digital.predict_taste)
    points = []
    for strength, compound in variants:
        result = predict(compound)
        points.append({
            "strength": strength,
            "compound": compound,
            "outcome": result.outcome,
            "descriptors": list(result.descriptors),
            "basis": result.basis,
        })
    return {
        "channel": channel,
        "base": base,
        "attribute_varied": attribute,
        "held_fixed": "everything except %r" % attribute,
        "scale_label": SCALE_LABEL,
        "points": points,
    }
