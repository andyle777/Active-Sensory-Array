"""Vision-channel evaluation discipline — paired metrics and
reconstruction labels.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source notes: GOOGLE-HALVA-OBJECT-HALLUCINATION-2026.md
(APPLY) and GOOGLE-HDR-GAIN-MAP-EDITING-2026.md (ADAPT).

HALVA's rule: a hallucination figure is trivially gameable by
describing less — a system that says almost nothing hallucinates
almost nothing. So no hallucination figure leaves the Array's
vision channel without the COVERAGE figure beside it (the
fraction of ground-truth objects actually described). A report
carrying one without the other is invalid, and to_dict() raises
rather than emit it.

HDR gain-map rule (adapted): where imagery has been edited and
values in the edited regions are reconstructed rather than
captured, those values are labelled PREDICTED, not sensed —
the Array's DIGITAL-class honesty applied to pixels.
"""

from dataclasses import dataclass


@dataclass
class VisionEvalReport:
    """A paired hallucination/coverage report for the sight channel."""

    described: tuple          # object names the channel described
    ground_truth: tuple       # object names actually present
    hallucinated: tuple = ()  # described names not in ground truth

    @property
    def coverage(self):
        """Fraction of ground-truth objects described."""
        if not self.ground_truth:
            return 0.0
        hit = len(set(self.described) & set(self.ground_truth))
        return hit / float(len(self.ground_truth))

    @property
    def hallucination_rate(self):
        """Fraction of described objects that were not present."""
        if not self.described:
            return 0.0
        bad = len(set(self.hallucinated))
        return bad / float(len(self.described))

    def to_dict(self):
        # The paired-metric rule, enforced at emission: both
        # figures, always, or the report does not leave.
        out = {
            "hallucination_rate": self.hallucination_rate,
            "coverage": self.coverage,
            "described_count": len(self.described),
            "ground_truth_count": len(self.ground_truth),
        }
        validate_paired_report(out)
        return out


def validate_paired_report(report):
    """Fail any report with a hallucination figure but no coverage.

    This is the gate the HALVA test exercises directly: hand it
    a bare hallucination report and it raises.
    """
    if "hallucination_rate" in report and "coverage" not in report:
        raise ValueError(
            "paired-metric rule (HALVA): a hallucination figure "
            "may not be reported without the coverage figure "
            "beside it — describing less games the metric")
    if "coverage" in report and report["coverage"] is None:
        raise ValueError(
            "paired-metric rule (HALVA): coverage is present "
            "but empty — a hallucination figure beside a null "
            "coverage is the same violation, dressed")
    return True


def label_regions(regions):
    """Label per-region values as SENSED or PREDICTED.

    regions: an iterable of mappings with "name" and "edited"
    (bool). Values in edited regions are reconstructions — a
    learned guess, not captured signal — and are labelled
    PREDICTED; untouched regions keep SENSED. (HDR gain-map
    adaptation: the caveat travels with the values.)
    """
    out = []
    for region in regions:
        edited = bool(region.get("edited"))
        out.append({
            "name": region.get("name"),
            "edited": edited,
            "value_class": "PREDICTED" if edited else "SENSED",
            "note": ("reconstructed value in an edited region — "
                     "a learned guess, not captured signal"
                     if edited else
                     "captured value, region untouched by edits"),
        })
    return out
