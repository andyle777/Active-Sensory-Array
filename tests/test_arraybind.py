"""Tests for ArrayBind — the binding layer's contract, pinned.

Run from the repo root:  python3 -m unittest discover -s tests -v
(or: python3 tests/test_arraybind.py)

The load-bearing tests are the honesty ones: the inventory must
match README.md's current counts exactly; the DIGITAL channels'
receptor mode must raise, naming the acquisition path, while
their digital mode returns labelled predictions or an explicit
NO_PREDICTION; touch must label itself PROXY in every output;
unpaired cross-modal requests must raise. A test suite that let
any of those drift would be worse than none.

Amendment record: two tests in the founding suite pinned the
ABSENT counts (inventory == {PRESENT 2, PROXY 1, ABSENT 2} and
smell/taste without bindings). At Andy's order (29 Dec 2026)
the DIGITAL evidence class was added and those two tests were
adapted to pin the amended inventory — {PRESENT 2, PROXY 1,
DIGITAL 2, ABSENT 0} — with the founding counts kept pinned as
history in registry.FOUNDING_INVENTORY.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from arraybind import Array, CrossModalNotPaired, SenseUnavailable
from arraybind import registry


class TestInventory(unittest.TestCase):
    def setUp(self):
        self.array = Array()

    def test_inventory_matches_current_counts(self):
        # Adapted at Andy's order (29 Dec 2026): the founding
        # suite pinned ABSENT 2 here; the DIGITAL class moved
        # smell and taste to DIGITAL 2, ABSENT 0.
        inv = self.array.inventory()
        self.assertEqual(inv["counts"],
                         {"PRESENT": 2, "PROXY": 1,
                          "DIGITAL": 2, "ABSENT": 0})
        self.assertEqual(inv["counts"], registry.CURRENT_INVENTORY)

    def test_founding_inventory_kept_for_the_record(self):
        self.assertEqual(registry.FOUNDING_INVENTORY,
                         {"PRESENT": 2, "PROXY": 1, "ABSENT": 2})

    def test_inventory_statuses_by_sense(self):
        inv = self.array.inventory()
        by_name = {c["name"]: c["status"] for c in inv["channels"]}
        self.assertEqual(by_name, {
            "sight": "PRESENT",
            "hearing": "PRESENT",
            "touch": "PROXY",
            "smell": "DIGITAL",
            "taste": "DIGITAL",
        })

    def test_registry_covers_all_five_senses(self):
        self.assertEqual(sorted(registry.CHANNELS),
                         ["hearing", "sight", "smell", "taste", "touch"])

    def test_digital_channels_have_model_bindings(self):
        # Adapted at Andy's order (29 Dec 2026): the founding
        # suite pinned smell/taste as binding-less here; they
        # now carry model bindings whose establishes are
        # predictions — and nothing stronger than predictions.
        for name in ("smell", "taste"):
            spec = registry.CHANNELS[name]
            self.assertEqual(spec.status, "DIGITAL")
            self.assertEqual(spec.evidence_class, "DIGITAL")
            self.assertIsNotNone(spec.binding)
            self.assertTrue(spec.establishes)
            self.assertIn("predict",
                          " ".join(spec.establishes).lower())


class TestSight(unittest.TestCase):
    def setUp(self):
        self.sight = Array().channel("sight")

    def test_reading_is_direct(self):
        r = self.sight.reading(
            {"kind": "photo", "source": "library/img-1"}, "a dog on a rug")
        self.assertEqual(r.evidence_class, "DIRECT")
        self.assertEqual(r.status, "PRESENT")
        self.assertTrue(r.residue)  # residue travels with the reading

    def test_validate_rejects_non_image(self):
        with self.assertRaises(ValueError):
            self.sight.validate_image({"kind": "audio", "source": "x"})
        with self.assertRaises(ValueError):
            self.sight.validate_image({"kind": "image", "source": "  "})
        with self.assertRaises(ValueError):
            self.sight.validate_image("not a mapping")


class TestHearing(unittest.TestCase):
    def setUp(self):
        self.hearing = Array().channel("hearing")

    def test_transcription_reading_is_direct(self):
        r = self.hearing.transcription_reading(
            {"source": "call-1.wav"}, "hello, testing")
        self.assertEqual(r.evidence_class, "DIRECT")
        self.assertEqual(r.claim, "hello, testing")

    def test_prosody_reading_is_contested(self):
        r = self.hearing.prosody_reading(
            {"source": "call-1.wav"}, "speech quickens near the end")
        self.assertEqual(r.evidence_class, "CONTESTED")
        self.assertEqual(r.labels["emotion_inference"], "CONTESTED")
        self.assertIn("warning", r.labels)

    def test_engine_status_is_honest_either_way(self):
        status = self.hearing.engine_status()
        self.assertIn(status["available"], (True, False))
        self.assertIn("Mystic-AudioSense", status["binding"])
        if not status["available"]:
            self.assertIn("not importable", status["note"])

    def test_engine_status_reports_configured_tree(self):
        status = self.hearing.engine_status()
        self.assertIn("tree", status)
        self.assertTrue(os.path.isdir(status["tree"]))
        if status["available"]:
            # The live binding resolves into the estate tree.
            import audiosense
            self.assertTrue(
                os.path.abspath(audiosense.__file__).startswith(
                    os.path.abspath(status["tree"])))
        else:
            # The blocker is named exactly, not waved at.
            self.assertIn("librosa", status["note"])


class TestTouchProxy(unittest.TestCase):
    def setUp(self):
        self.touch = Array().channel("touch")

    def test_event_reading_labels_itself_proxy(self):
        r = self.touch.record_event({"kind": "tap", "source": "phone-ui"})
        self.assertEqual(r.status, "PROXY")
        self.assertEqual(r.evidence_class, "PROXY")
        self.assertTrue(r.labels["proxy"])
        self.assertIn("PROXY", r.labels["proxy_label"])
        d = r.to_dict()
        self.assertEqual(d["status"], "PROXY")
        self.assertTrue(d["labels"]["proxy"])

    def test_tactile_property_fails_closed(self):
        for prop in ("texture", "pressure", "temperature", "softness"):
            with self.assertRaises(SenseUnavailable) as cm:
                self.touch.measure_property(prop)
            self.assertIn("receptor", str(cm.exception))

    def test_unknown_event_kind_rejected(self):
        with self.assertRaises(ValueError):
            self.touch.record_event({"kind": "squeeze", "source": "x"})

    def test_estimate_from_image_contract_labels(self):
        # PAIRED for the translation claim, PROXY for the channel.
        r = self.touch.estimate_from_image(
            {"kind": "photo", "source": "img-1"})
        self.assertEqual(r.status, "PROXY")
        self.assertEqual(r.evidence_class, "PAIRED")
        self.assertTrue(r.labels["proxy"])
        self.assertIn("VisGel", r.labels["translation_pairing"])
        self.assertTrue(r.labels["awaiting_estimate"])

    def test_estimate_from_image_frames_supplied_estimate(self):
        r = self.touch.estimate_from_image(
            {"kind": "image", "source": "img-2"},
            {"texture": "fine woven grain", "roughness": "slightly rough"})
        self.assertEqual(r.status, "PROXY")
        self.assertEqual(r.evidence_class, "PAIRED")
        self.assertIn("fine woven grain", r.claim)
        self.assertNotIn("awaiting_estimate", r.labels)

    def test_estimate_from_image_rejects_what_sight_cannot_carry(self):
        # VisGel's own residue: softness does not cross from
        # sight; pressure and temperature are not in the pixels.
        for prop in ("softness", "pressure", "temperature"):
            with self.assertRaises(ValueError, msg=prop):
                self.touch.estimate_from_image(
                    {"kind": "image", "source": "x"}, {prop: "some"})
        with self.assertRaises(ValueError):
            self.touch.estimate_from_image(
                {"kind": "audio", "source": "x"})


class TestDigitalReceptorMode(unittest.TestCase):
    """The receptor mode of the DIGITAL channels still fails closed.

    A model of a modality is not a sensor: sense()/sample()/
    reading() raise SenseUnavailable naming the acquisition
    path, exactly as they did when the channels were ABSENT.
    Only predict() serves, and it serves predictions.
    """

    def setUp(self):
        self.array = Array()

    def test_smell_raises_naming_acquisition_path(self):
        smell = self.array.channel("smell")
        with self.assertRaises(SenseUnavailable) as cm:
            smell.sense("kitchen air")
        msg = str(cm.exception)
        self.assertIn("ABSENT", msg)
        self.assertIn("electronic nose", msg)
        self.assertIn("MOX", msg)

    def test_taste_raises_naming_acquisition_path(self):
        taste = self.array.channel("taste")
        with self.assertRaises(SenseUnavailable) as cm:
            taste.sample("soup")
        msg = str(cm.exception)
        self.assertIn("ABSENT", msg)
        self.assertIn("electronic tongue", msg)

    def test_receptor_reading_also_raises(self):
        with self.assertRaises(SenseUnavailable):
            self.array.channel("smell").reading({}, "roses")
        with self.assertRaises(SenseUnavailable):
            self.array.channel("taste").reading({}, "salty")

    def test_acquisition_path_is_documented_not_raised(self):
        # Asking what the channel WOULD take is always allowed.
        self.assertIn("electronic nose",
                      self.array.channel("smell").acquisition_path())
        self.assertIn("electronic tongue",
                      self.array.channel("taste").acquisition_path())


class TestDigitalSmell(unittest.TestCase):
    def setUp(self):
        self.smell = Array().channel("smell")

    def test_reference_table_knowns(self):
        cases = {
            "isoamyl acetate": ("fruity", "banana"),
            "vanillin": ("vanilla",),
            "limonene": ("citrus",),
        }
        for compound, expected in cases.items():
            r = self.smell.predict(compound)
            self.assertEqual(r.outcome, "PREDICTED", compound)
            self.assertEqual(r.basis, "reference_table", compound)
            for descriptor in expected:
                self.assertIn(descriptor, r.descriptors, compound)

    def test_table_hit_by_smiles(self):
        r = self.smell.predict("CC(C)CCOC(C)=O")  # isoamyl acetate
        self.assertEqual(r.basis, "reference_table")
        self.assertIn("banana", r.descriptors)

    def test_heuristic_ester(self):
        r = self.smell.predict("CCCCCC(=O)OCC")  # ethyl hexanoate
        self.assertEqual(r.outcome, "PREDICTED")
        self.assertEqual(r.basis, "heuristic")
        self.assertIn("fruity", r.descriptors)

    def test_heuristic_families(self):
        self.assertIn("fatty",
                      self.smell.predict("CCCCCC=O").descriptors)
        self.assertIn("pungent",
                      self.smell.predict("CCS").descriptors)
        self.assertIn("roasted",
                      self.smell.predict("Cc1cnccn1").descriptors)
        self.assertIn("piney",
                      self.smell.predict("CC1=CCC2CC1C2(C)C").descriptors)

    def test_unknown_compound_is_no_prediction(self):
        for compound in ("unobtanium", "c1ccccc1"):
            r = self.smell.predict(compound)
            self.assertEqual(r.outcome, "NO_PREDICTION", compound)
            self.assertEqual(r.descriptors, (), compound)
            self.assertEqual(r.basis, "none", compound)

    def test_every_digital_result_carries_the_class(self):
        for compound in ("vanillin", "CCCCCC=O", "unobtanium"):
            r = self.smell.predict(compound)
            self.assertEqual(r.evidence_class, "DIGITAL")
            self.assertEqual(r.status, "DIGITAL")
            d = r.to_dict()
            self.assertEqual(d["evidence_class"], "DIGITAL")

    def test_mixture_unions_with_the_field_caveat(self):
        r = self.smell.predict_mixture(["isoamyl acetate", "vanillin"])
        self.assertEqual(r.outcome, "PREDICTED")
        self.assertIn("banana", r.descriptors)
        self.assertIn("vanilla", r.descriptors)
        self.assertEqual(len(r.components), 2)
        caveats = " ".join(r.caveats)
        self.assertIn("16.0%", caveats)
        self.assertIn("SmellNet", caveats)
        self.assertEqual(r.evidence_class, "DIGITAL")


class TestDigitalTaste(unittest.TestCase):
    def setUp(self):
        self.taste = Array().channel("taste")

    def test_reference_table_knowns(self):
        cases = {
            "caffeine": "bitter",
            "glucose": "sweet",
            "citric acid": "sour",
            "monosodium glutamate": "umami",
            "sodium chloride": "salty",
            "MSG": "umami",
            "NaCl": "salty",
        }
        for compound, quality in cases.items():
            r = self.taste.predict(compound)
            self.assertEqual(r.outcome, "PREDICTED", compound)
            self.assertEqual(r.basis, "reference_table", compound)
            self.assertIn(quality, r.descriptors, compound)
            self.assertEqual(r.evidence_class, "DIGITAL", compound)

    def test_heuristic_alkaloid_is_bitter(self):
        r = self.taste.predict("CN1CCCC1c1cccnc1")  # nicotine
        self.assertEqual(r.outcome, "PREDICTED")
        self.assertEqual(r.basis, "heuristic")
        self.assertIn("bitter", r.descriptors)

    def test_unknown_compound_is_no_prediction(self):
        r = self.taste.predict("unobtanium")
        self.assertEqual(r.outcome, "NO_PREDICTION")
        self.assertEqual(r.descriptors, ())
        self.assertEqual(r.evidence_class, "DIGITAL")


class TestCrossModalGuard(unittest.TestCase):
    def setUp(self):
        self.array = Array()

    def test_visgel_translation_permitted(self):
        p = self.array.cross_modal("sight", "touch", "TRANSLATION")
        self.assertEqual(p.evidence_class, "PAIRED")
        self.assertIn("VisGel", p.basis)
        self.assertFalse(p.implemented_in_array)
        p2 = self.array.cross_modal("touch", "sight", "TRANSLATION")
        self.assertEqual(p2.operation, "TRANSLATION")

    def test_omnivinci_fusion_permitted(self):
        p = self.array.cross_modal("sight", "hearing", "FUSION")
        self.assertIn("OmniVinci", p.basis)

    def test_imagebind_binding_permitted(self):
        p = self.array.cross_modal("hearing", "sight", "BINDING")
        self.assertIn("ImageBind", p.basis)

    def test_sight_hearing_translation_raises(self):
        # Translation between sight and hearing is SPECULATION in
        # the table — a different operation from their FUSION row.
        with self.assertRaises(CrossModalNotPaired) as cm:
            self.array.cross_modal("sight", "hearing", "TRANSLATION")
        self.assertIn("Doctrine 2", str(cm.exception))

    def test_unpaired_requests_raise(self):
        for args in (("touch", "hearing", "TRANSLATION"),
                     ("touch", "sight", "FUSION"),
                     ("hearing", "touch", "BINDING"),
                     ("sight", "sight", "TRANSLATION")):
            with self.assertRaises(CrossModalNotPaired, msg=str(args)):
                self.array.cross_modal(*args)

    def test_digital_senses_raise_unavailable_not_paired(self):
        # Binding/emergence never upgrades a model into a
        # sensor: a DIGITAL channel carries predictions, not
        # signal, so the failure is SenseUnavailable, not a
        # permit.
        for args in (("smell", "sight", "BINDING"),
                     ("sight", "smell", "TRANSLATION"),
                     ("taste", "hearing", "FUSION"),
                     ("smell", "taste", "BINDING")):
            with self.assertRaises(SenseUnavailable, msg=str(args)):
                self.array.cross_modal(*args)

    def test_unknown_sense_raises_keyerror(self):
        with self.assertRaises(KeyError):
            self.array.channel("proprioception")
        with self.assertRaises(KeyError):
            self.array.cross_modal("sight", "proprioception", "FUSION")


if __name__ == "__main__":
    unittest.main()
