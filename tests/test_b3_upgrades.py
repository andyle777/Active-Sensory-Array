"""Tests for the B3 staged upgrades (estate article upgrade,
extension pass, 29 Dec 2026) — one class per matrix cell that
was implemented staged. Run with the rest of the suite:
    python3 -m unittest discover -s tests
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from arraybind import eda, vision_eval, availability, fusion, video_tokens
from arraybind import audit as audit_mod
from arraybind import evalsets
from arraybind.adapters import HearingAdapter


class TestEdaApply(unittest.TestCase):
    """APPLY — EDA: arousal-only, double-peaked baseline, preprint."""

    def test_reference_entry_carries_the_discipline(self):
        ref = eda.EDA_REFERENCE
        self.assertEqual(ref["measures"], "arousal")
        self.assertEqual(ref["baseline"]["shape"],
                         "double-peaked circadian")
        self.assertEqual(ref["baseline"]["nadir_hour"], 22)
        self.assertEqual(ref["baseline"]["zenith_hour"], 6)
        self.assertEqual(ref["source_status"], "preprint")

    def test_no_eda_output_carries_a_valence_label(self):
        out = eda.eda_reading(4.2, 23).to_dict()
        self.assertTrue(eda.assert_no_valence(out))
        self.assertEqual(out["dimension"], "arousal")
        with self.assertRaises(ValueError):
            eda.assert_no_valence({"dimension": "arousal",
                                   "valence": "negative"})
        with self.assertRaises(ValueError):
            eda.assert_no_valence({"note": "user seems happy"})


class TestHalvaApply(unittest.TestCase):
    """APPLY — HALVA: no hallucination figure without coverage."""

    def test_paired_report_computes_both(self):
        report = vision_eval.VisionEvalReport(
            described=("cat", "dog", "ufo"),
            ground_truth=("cat", "dog", "bird"),
            hallucinated=("ufo",))
        out = report.to_dict()
        self.assertAlmostEqual(out["coverage"], 2.0 / 3.0)
        self.assertAlmostEqual(out["hallucination_rate"], 1.0 / 3.0)

    def test_report_missing_coverage_fails(self):
        with self.assertRaises(ValueError):
            vision_eval.validate_paired_report(
                {"hallucination_rate": 0.05})
        with self.assertRaises(ValueError):
            vision_eval.validate_paired_report(
                {"hallucination_rate": 0.05, "coverage": None})
        self.assertTrue(vision_eval.validate_paired_report(
            {"hallucination_rate": 0.05, "coverage": 0.9}))


class TestHdrAdapt(unittest.TestCase):
    """ADAPT — HDR: reconstructed values in edited regions are
    labelled PREDICTED, not sensed."""

    def test_edited_regions_labelled_predicted(self):
        out = vision_eval.label_regions([
            {"name": "sky", "edited": False},
            {"name": "added-window", "edited": True},
        ])
        by_name = {r["name"]: r for r in out}
        self.assertEqual(by_name["sky"]["value_class"], "SENSED")
        self.assertEqual(by_name["added-window"]["value_class"],
                         "PREDICTED")


class TestHumanIoApply(unittest.TestCase):
    """APPLY — Human I/O: 4 channels x 4 levels, no free text."""

    def test_valid_report(self):
        report = availability.ChannelAvailability({
            "vision": "Available",
            "hearing": "Slightly affected",
            "vocal": "Affected",
            "hands": "Unavailable",
        })
        self.assertEqual(report.level("hands"), "Unavailable")
        self.assertEqual(set(report.to_dict()),
                         set(availability.CHANNELS))

    def test_free_text_situation_label_rejected(self):
        with self.assertRaises(ValueError):
            availability.ChannelAvailability({
                "vision": "in a noisy room",
                "hearing": "Available",
                "vocal": "Available",
                "hands": "Available",
            })

    def test_missing_channel_rejected(self):
        with self.assertRaises(ValueError):
            availability.ChannelAvailability({
                "vision": "Available",
                "hearing": "Available",
                "vocal": "Available",
            })


class TestLanistrApply(unittest.TestCase):
    """APPLY — LANISTR: mask each channel in turn; fused output
    stays within the stated tolerance; per-channel results are
    printed in the report."""

    FEATURES = {
        "sight": (0.80, 0.60, 0.40, 0.20),
        "hearing": (0.70, 0.65, 0.35, 0.25),
        "touch": (0.75, 0.55, 0.45, 0.15),
        "smell": (0.72, 0.62, 0.38, 0.22),
    }

    def test_masked_fusion_within_tolerance(self):
        report = fusion.consistency_report(self.FEATURES)
        print("\nLANISTR consistency report: full=%s tolerance=%.2f"
              % (tuple(round(x, 3) for x in report["full"]),
                 report["tolerance"]))
        for channel, result in sorted(report["masked"].items()):
            print("  masked %-8s drift=%.4f within=%s"
                  % (channel, result["drift"],
                     result["within_tolerance"]))
            self.assertTrue(result["within_tolerance"],
                            "masking %s drifted %s beyond %.2f"
                            % (channel, result["drift"],
                               report["tolerance"]))

    def test_fuse_rejects_empty_and_ragged(self):
        with self.assertRaises(ValueError):
            fusion.fuse({})
        with self.assertRaises(ValueError):
            fusion.fuse({"a": (1.0, 2.0), "b": (1.0,)})


class TestVideoMaeApply(unittest.TestCase):
    """APPLY — VideoMAE: importance-scored selection benchmarked
    against uniform on accuracy (signal recall) and compute."""

    def test_scorer_selects_highest_importance(self):
        tokens, signal = video_tokens.make_clip()
        chosen = video_tokens.select_tokens(tokens, 6, "importance")
        self.assertEqual(set(chosen), signal)

    def test_benchmark_importance_beats_uniform_at_equal_compute(self):
        results = video_tokens.benchmark(budget=8, clips=5)
        print("\nVideoMAE benchmark: %s" % (results,))
        self.assertEqual(results["importance"]["compute"],
                         results["uniform"]["compute"])
        self.assertGreater(results["importance"]["signal_recall"],
                           results["uniform"]["signal_recall"])

    def test_unknown_strategy_rejected(self):
        tokens, _ = video_tokens.make_clip()
        with self.assertRaises(ValueError):
            video_tokens.select_tokens(tokens, 4, "random")


class TestStylExAdapt(unittest.TestCase):
    """ADAPT — StylEx: an audit must name what it could not express."""

    def test_audit_without_inexpressible_list_fails(self):
        record = audit_mod.ChannelAudit(
            channel="sight", finding="no driver found",
            expressible_attributes=("object colour",))
        with self.assertRaises(ValueError):
            record.to_dict()

    def test_audit_with_bound_leaves(self):
        record = audit_mod.ChannelAudit(
            channel="sight", finding="no driver found",
            expressible_attributes=("object colour",),
            inexpressible_attributes=("occluded objects",
                                      "intent of depicted people"))
        out = record.to_dict()
        self.assertEqual(out["inexpressible_attributes"],
                         ["occluded objects",
                          "intent of depicted people"])


class TestAlchemistAdapt(unittest.TestCase):
    """ADAPT — Alchemist: one-variable-moves DIGITAL eval sets,
    scale labelled as the model's notion, never calibrated."""

    def test_series_varies_one_attribute_and_labels_scale(self):
        series = evalsets.graded_series(
            "smell", base="ester family baseline",
            attribute="chain length",
            variants=((1, "CC(=O)OCC"),
                      (2, "CCCC(=O)OCC"),
                      (3, "CCCCCC(=O)OCC")))
        self.assertEqual(series["attribute_varied"], "chain length")
        self.assertIn("NOT a calibrated", series["scale_label"])
        self.assertEqual(len(series["points"]), 3)
        for point in series["points"]:
            self.assertEqual(point["outcome"], "PREDICTED")

    def test_single_point_series_rejected(self):
        with self.assertRaises(ValueError):
            evalsets.graded_series(
                "taste", base="x", attribute="y",
                variants=((1, "glucose"),))


class TestAsrMeaningAdapt(unittest.TestCase):
    """ADAPT — ASR meaning preservation: the judgement rides
    alongside word accuracy, never replaced by it."""

    def test_paired_labels(self):
        reading = HearingAdapter().meaning_preservation_reading(
            {"source": "clip.wav"}, "the cat sat",
            word_accuracy=0.55, meaning_preserved=True)
        self.assertEqual(reading.labels["word_accuracy"], 0.55)
        self.assertIs(reading.labels["meaning_preserved"], True)

    def test_missing_judgement_rejected(self):
        with self.assertRaises(ValueError):
            HearingAdapter().meaning_preservation_reading(
                {"source": "clip.wav"}, "the cat sat",
                word_accuracy=0.55, meaning_preserved="probably")


if __name__ == "__main__":
    unittest.main()
