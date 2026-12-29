"""Missing-channel consistency — the LANISTR test harness.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source note: GOOGLE-LANISTR-2026.md.

LANISTR's claim: a similarity-based masking loss teaches a
fusion to extract the same joint representation when parts are
absent — it performs with 35.7% (healthcare) and 99.8%
(retail) of samples missing at least one modality.

ArrayBind itself binds channels; it had no fusion function and
asserted nothing about degradation. This staged module adds
the minimal fusion the consistency test needs — a mean-pooled
joint representation over whichever channels are present — and
consistency_report(), which masks each channel in turn and
measures the drift from the unmasked representation. The test
suite asserts every masked drift stays within the stated
tolerance (TOLERANCE below) and prints the per-channel masked
results. The mechanism differs from LANISTR's (no learned
masking loss — ArrayBind trains nothing); what transfers is
the REQUIREMENT: fused output must be shown, per channel
masked, to degrade within a stated bound rather than assumed
to. If a future learned fusion replaces the mean pool, this
same report is its acceptance test.
"""

TOLERANCE = 0.25  # max L-infinity drift of any single coordinate


def fuse(features):
    """Mean-pool per-channel feature vectors into one vector.

    features: mapping channel name -> tuple of floats, all the
    same length. Channels absent from the mapping are simply
    not pooled — that absence is the masked case. Raises
    ValueError on an empty mapping or ragged vectors.
    """
    if not features:
        raise ValueError("fuse needs at least one channel")
    vectors = list(features.values())
    width = len(vectors[0])
    if any(len(v) != width for v in vectors):
        raise ValueError("channel feature vectors must share a width")
    n = float(len(vectors))
    return tuple(sum(v[i] for v in vectors) / n for i in range(width))


def _drift(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def consistency_report(features):
    """Mask each channel in turn; report drift vs the full fusion.

    Returns {"full": vector, "tolerance": TOLERANCE,
    "masked": {channel: {"fused": vector, "drift": float,
    "within_tolerance": bool}}}. The per-channel masked results
    are the report — a fusion claim without them is unshown.
    """
    full = fuse(features)
    masked = {}
    for channel in features:
        reduced = {k: v for k, v in features.items() if k != channel}
        fused = fuse(reduced)
        drift = _drift(full, fused)
        masked[channel] = {
            "fused": fused,
            "drift": drift,
            "within_tolerance": drift <= TOLERANCE,
        }
    return {"full": full, "tolerance": TOLERANCE, "masked": masked}
