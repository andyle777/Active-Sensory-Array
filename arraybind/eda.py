"""EDA reference entry — electrodermal activity, arousal only.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source note: GOOGLE-ELECTRODERMAL-SENSING-EDA-2026.md.

The discipline this module enforces, from the note:

- EDA (skin conductance) measures AROUSAL, not valence. "Stress
  or excitement" is the correct paired phrasing: the signal
  rises for both, and no EDA output in this Array may carry a
  valence label (positive / negative / pleasant / unpleasant).
- The comparison baseline is circadian and DOUBLE-PEAKED: in
  ~10M hours from ~16,000 people, skin conductance level (SCL)
  reaches its nadir near 22:00 and its zenith near 06:00.
- Evidence class: both underlying papers are PREPRINTS, and
  the association evidence is cross-sectional — this entry is
  a reference record, not a sensing channel. The Array has no
  EDA receptor; nothing here samples skin. An EDA-derived
  figure handed to the Array from an external device is framed
  by eda_reading() with the arousal-only label and the
  circadian baseline attached, so the limits travel with it.
"""

from dataclasses import dataclass, field

# Terms that would turn an arousal reading into a valence claim.
# Their presence anywhere in an EDA output is a contract breach.
VALENCE_TERMS = (
    "valence", "positive", "negative", "pleasant", "unpleasant",
    "happy", "sad", "good mood", "bad mood",
)

EDA_REFERENCE = {
    "quantity": "electrodermal activity (skin conductance level, SCL)",
    "measures": "arousal",
    "does_not_measure": "valence — EDA rises for stress OR "
                        "excitement; the two are not separable "
                        "from this signal",
    "paired_phrasing": "stress or excitement",
    "baseline": {
        "shape": "double-peaked circadian",
        "nadir_hour": 22,     # ~22:00 local
        "zenith_hour": 6,     # ~06:00 local
        "cohort": "~10M hours from ~16,000 people",
    },
    "source_status": "preprint",
    "evidence_note": "cross-sectional association, preprint-"
                     "sourced; a reference entry, not a "
                     "validated sensing channel",
    "status_in_array": "REFERENCE — no EDA receptor exists in "
                       "the Array's intake",
}


@dataclass
class EdaReading:
    """One externally-supplied EDA figure, framed honestly."""

    scl_value: float
    hour: int                       # local hour 0-23 of the sample
    dimension: str = "arousal"      # the ONLY dimension EDA carries
    baseline_shape: str = "double-peaked circadian"
    source_status: str = "preprint"
    labels: dict = field(default_factory=dict)

    def to_dict(self):
        out = {
            "quantity": "electrodermal activity (SCL)",
            "scl_value": self.scl_value,
            "hour": self.hour,
            "dimension": self.dimension,
            "interpretation": "arousal only — stress or "
                              "excitement; not separable",
            "baseline": dict(EDA_REFERENCE["baseline"]),
            "source_status": self.source_status,
            "labels": dict(self.labels),
        }
        assert_no_valence(out)
        return out


def eda_reading(scl_value, hour):
    """Frame an externally-supplied SCL figure as an EdaReading."""
    if not (0 <= int(hour) <= 23):
        raise ValueError("hour must be a local hour 0-23")
    return EdaReading(scl_value=float(scl_value), hour=int(hour))


def assert_no_valence(output):
    """Raise ValueError if any part of an EDA output claims valence.

    Walks keys and string values recursively. This is the test
    the HALVA-style discipline demands be runnable, not just
    asserted in prose: an EDA output carrying a valence label
    fails here, loudly.
    """
    def walk(node, path):
        if isinstance(node, dict):
            for key, value in node.items():
                walk(key, path)
                walk(value, path)
        elif isinstance(node, (list, tuple)):
            for item in node:
                walk(item, path)
        elif isinstance(node, str):
            low = node.lower()
            for term in VALENCE_TERMS:
                if term in low:
                    raise ValueError(
                        "EDA output carries a valence term %r "
                        "(at %s): EDA measures arousal, not "
                        "valence" % (term, path))
    walk(output, "eda_output")
    return True
