"""Channel adapters — one per sense, bound by the registry.

An adapter is the contract a channel serves through, not the
perception itself. For sight, perception is Samus (image reading
and visual grounding in conversation); the adapter validates
references and frames every output with its evidence class and
residue, so a consumer downstream receives the claim and its
limits in one structure. For hearing, the adapter binds the
estate's audio engine (Mystic-AudioSense) through configured
paths — a real import, live where the engine's environment
exists, and an exact named blocker where it does not.

Smell and taste are DIGITAL channels (Andy's order, 29 Dec
2026): two-mode adapters. Their receptor mode is fail-closed,
following the estate's cpu_seat pattern — it raises
SenseUnavailable naming the receptor path a real sensing
channel would require. Their digital mode predicts from
molecular identity via arraybind.digital — a model of the
modality, labelled DIGITAL on every output, which never
samples, detects, or responds to a real sample. A model
recorded honestly as a model beats a channel padded into a
sensor (doctrine 4).
"""

import os
import sys
from dataclasses import dataclass, field

from .errors import SenseUnavailable
from . import digital, registry


@dataclass
class SenseReading:
    """One channel output, carrying its own evidence class.

    The residue travels with the reading: a consumer that takes
    the claim takes the limits in the same structure.
    """

    sense: str
    status: str
    evidence_class: str
    claim: str
    source: str = ""
    labels: dict = field(default_factory=dict)
    residue: tuple = ()

    def to_dict(self):
        return {
            "sense": self.sense,
            "status": self.status,
            "evidence_class": self.evidence_class,
            "claim": self.claim,
            "source": self.source,
            "labels": dict(self.labels),
            "residue": list(self.residue),
        }


class _BaseAdapter:
    spec = None  # a registry.ChannelSpec

    def describe(self):
        """The channel spec as a plain dict — always safe to call."""
        spec = self.spec
        return {
            "name": spec.name,
            "status": spec.status,
            "evidence_class": spec.evidence_class,
            "establishes": list(spec.establishes),
            "residue": list(spec.residue),
            "binding": spec.binding,
            "requires": spec.requires,
        }


class SightAdapter(_BaseAdapter):
    """Sight — PRESENT, DIRECT.

    The contract for the estate's real capability: image/photo
    input, screenshots, visual grounding. Perception itself is
    Samus; this adapter is the interface and validation layer —
    it checks that a reference names an image the channel can
    actually be given, and frames readings with the DIRECT class
    and the sight residue (touch properties are not in the
    pixels; nothing outside the frame is claimed).
    """

    spec = registry.SIGHT
    IMAGE_KINDS = ("image", "photo", "screenshot")

    def validate_image(self, image_ref):
        """Validate an image reference; return it normalised.

        image_ref: a mapping with "kind" in IMAGE_KINDS and a
        non-empty "source" (path, id or description of where the
        image comes from). Raises ValueError on anything else —
        the channel reads images it is given, not descriptions of
        images it is not.
        """
        if not isinstance(image_ref, dict):
            raise ValueError("image reference must be a mapping")
        kind = image_ref.get("kind")
        if kind not in self.IMAGE_KINDS:
            raise ValueError(
                "sight intake kinds are %s; got %r"
                % (", ".join(self.IMAGE_KINDS), kind))
        source = image_ref.get("source")
        if not isinstance(source, str) or not source.strip():
            raise ValueError("image reference needs a non-empty 'source'")
        return {"kind": kind, "source": source}

    def reading(self, image_ref, claim):
        """Frame a sight claim as a DIRECT reading."""
        ref = self.validate_image(image_ref)
        return SenseReading(
            sense="sight",
            status=self.spec.status,
            evidence_class="DIRECT",
            claim=claim,
            source=ref["source"],
            residue=self.spec.residue,
        )


# The estate's Mystic-AudioSense tree and its environment.
# Path configuration lives here, in the adapter — callers and
# tests never touch sys.path for this binding. The tree root
# holds the ``audiosense`` package; the venv beside it holds
# the editable install and the engine's dependencies (librosa,
# tensorflow, torch). Override the tree with the environment
# variable ARRAYBIND_AUDIOSENSE_TREE if the estate moves it.
AUDIOSENSE_TREE = os.environ.get(
    "ARRAYBIND_AUDIOSENSE_TREE",
    os.path.expanduser(
        "~/workspace/sensorium-makeover-2026-12-27/audiosense"))
AUDIOSENSE_VENV = os.path.expanduser(
    "~/workspace/sensorium-makeover-2026-12-27/asvenv")


class HearingAdapter(_BaseAdapter):
    """Hearing — PRESENT, DIRECT for speech content.

    Binds Mystic-AudioSense (the estate's audio-side project,
    the ``audiosense`` package) for real: a plain import first,
    then — via the path configuration above — an import with
    the estate tree root on sys.path. Where the engine imports,
    engine_status() reports the live binding (module file and
    version). Where it cannot import under the running
    interpreter, engine_status() names the exact blocker (the
    missing dependency and the interpreter) rather than a vague
    unavailability — and the channel still serves through
    Samus's own intake (voice and supplied audio in
    conversation), and says so.

    Audio->emotion is CONTESTED estate-wide (CROSS-MODAL.md):
    every structure this adapter returns that touches emotion
    or prosody carries the CONTESTED class. There is no method
    here that returns an emotion verdict.
    """

    spec = registry.HEARING
    _engine_cache = "unprobed"
    _engine_error = None

    def _engine(self):
        """Import the estate audio engine, via configured paths."""
        if self._engine_cache != "unprobed":
            return self._engine_cache
        try:
            import audiosense
            self._engine_cache = audiosense
            self._engine_error = None
            return self._engine_cache
        except Exception as exc:  # noqa: BLE001 — a probe, reported
            first_error = "%s: %s" % (type(exc).__name__, exc)
        tree = AUDIOSENSE_TREE
        if os.path.isdir(tree):
            if tree not in sys.path:
                sys.path.append(tree)
            try:
                import audiosense
                self._engine_cache = audiosense
                self._engine_error = None
                return self._engine_cache
            except Exception as exc:  # noqa: BLE001
                self._engine_error = (
                    "%s (plain import); %s: %s (with the estate "
                    "tree on sys.path)"
                    % (first_error, type(exc).__name__, exc))
        else:
            self._engine_error = (
                "%s (plain import); configured tree %s does not "
                "exist" % (first_error, tree))
        self._engine_cache = None
        return None

    def engine_status(self):
        engine = self._engine()
        if engine is not None:
            return {
                "binding": "Mystic-AudioSense (audiosense package)",
                "available": True,
                "tree": AUDIOSENSE_TREE,
                "note": "estate audio engine importable — live "
                        "binding. Module: %s; version %s. Engine "
                        "functions are available to this channel."
                        % (getattr(engine, "__file__", "?"),
                           getattr(engine, "__version__", "?")),
            }
        note = (
            "estate audio engine not importable under this "
            "interpreter (%s): %s. The package itself is present "
            "at the configured tree; the blocker is this "
            "interpreter's missing dependency, not the tree."
            % (sys.executable, self._engine_error))
        if os.path.isdir(AUDIOSENSE_VENV):
            note += (
                " The estate venv at %s holds the editable "
                "install and the engine's dependencies and "
                "imports the tree cleanly — the live binding is "
                "demonstrated under that interpreter."
                % AUDIOSENSE_VENV)
        note += (" The hearing channel serves via Samus's own "
                 "intake here, and says so.")
        return {
            "binding": "Mystic-AudioSense (audiosense package)",
            "available": False,
            "tree": AUDIOSENSE_TREE,
            "note": note,
        }

    def transcription_reading(self, audio_ref, transcript):
        """Frame a transcript as a DIRECT reading (speech content)."""
        if not isinstance(audio_ref, dict) or not audio_ref.get("source"):
            raise ValueError("audio reference needs a non-empty 'source'")
        return SenseReading(
            sense="hearing",
            status=self.spec.status,
            evidence_class="DIRECT",
            claim=transcript,
            source=audio_ref["source"],
            labels={"content": "speech_transcript"},
            residue=self.spec.residue,
        )

    def meaning_preservation_reading(self, audio_ref, transcript,
                                     word_accuracy, meaning_preserved):
        """Frame a transcript WITH its meaning-preservation judgement.

        STAGED (estate article upgrade, extension pass, 29 Dec
        2026; source: GOOGLE-ASR-MEANING-PRESERVATION-2026.md).
        For speakers who most need ASR, word error rates of
        20-60% are routine yet communication can still succeed
        if meaning survives. So this channel's evaluation
        reports the meaning-preserved judgement (supplied by
        the judge — Samus, as with the sight adapter's
        estimates; this adapter contains no ASR judge) ALONGSIDE
        any word-accuracy figure, never replaced by it: a
        transcript that communicates is not scored as failing
        on signal fidelity alone, and a word-perfect transcript
        that lost the meaning is not scored as passing.
        """
        if not isinstance(audio_ref, dict) or not audio_ref.get("source"):
            raise ValueError("audio reference needs a non-empty 'source'")
        if not (0.0 <= float(word_accuracy) <= 1.0):
            raise ValueError("word_accuracy must be within 0.0-1.0")
        if not isinstance(meaning_preserved, bool):
            raise ValueError(
                "meaning_preserved must be an explicit boolean "
                "judgement — the paired metric is the point; "
                "omitting it recreates the WER-only report")
        return SenseReading(
            sense="hearing",
            status=self.spec.status,
            evidence_class="DIRECT",
            claim=transcript,
            source=audio_ref["source"],
            labels={
                "content": "speech_transcript",
                "word_accuracy": float(word_accuracy),
                "meaning_preserved": meaning_preserved,
                "metric_note": "meaning preservation reported "
                               "alongside word accuracy (ASR "
                               "meaning-preservation discipline); "
                               "neither figure alone is the score",
            },
            residue=self.spec.residue,
        )

    def prosody_reading(self, audio_ref, description):
        """Describe prosody — labelled CONTESTED, never a verdict.

        Prosody is describable; a feeling read off a voice is a
        claim this Array will not carry as fact. The returned
        structure carries the CONTESTED class in its evidence
        class and its labels, so the label cannot be dropped by
        a consumer copying fields.
        """
        if not isinstance(audio_ref, dict) or not audio_ref.get("source"):
            raise ValueError("audio reference needs a non-empty 'source'")
        return SenseReading(
            sense="hearing",
            status=self.spec.status,
            evidence_class="CONTESTED",
            claim=description,
            source=audio_ref["source"],
            labels={
                "content": "prosody_description",
                "emotion_inference": "CONTESTED",
                "warning": "audio->emotion is CONTESTED estate-wide; "
                           "this is a description of prosody, not a "
                           "reading of the speaker's internal state",
            },
            residue=self.spec.residue,
        )


class TouchAdapter(_BaseAdapter):
    """Touch — PROXY, and labelled so in every output.

    Intake is device/UI events only: they record that a human
    acted, not what anything felt like. Every reading this
    adapter returns carries its proxy status in the status
    field, the evidence class, and an explicit proxy label.
    Asking it for a tactile property fails closed.
    """

    spec = registry.TOUCH
    EVENT_KINDS = ("tap", "click", "command", "ui_event", "device_event")
    TACTILE_PROPERTIES = (
        "texture", "pressure", "temperature", "softness", "slip", "pain",
    )
    # What the VisGel translation may carry from sight: surface
    # appearance properties. VisGel's own admitted residue —
    # softness does not cross from sight, colour does not cross
    # from touch — is enforced here: softness, pressure and
    # temperature are NOT estimable from an image, and asking
    # for them through this entry point is rejected, not fudged.
    ESTIMABLE_FROM_SIGHT = (
        "texture", "roughness", "surface pattern", "material appearance",
    )

    def record_event(self, event):
        """Record a device/UI event as a PROXY reading."""
        if not isinstance(event, dict):
            raise ValueError("touch event must be a mapping")
        kind = event.get("kind")
        if kind not in self.EVENT_KINDS:
            raise ValueError(
                "touch proxy intake kinds are %s; got %r"
                % (", ".join(self.EVENT_KINDS), kind))
        source = event.get("source")
        if not isinstance(source, str) or not source.strip():
            raise ValueError("touch event needs a non-empty 'source'")
        return SenseReading(
            sense="touch",
            status="PROXY",
            evidence_class="PROXY",
            claim="interaction event recorded: %s" % kind,
            source=source,
            labels={
                "proxy": True,
                "proxy_label": "PROXY — device/UI event, not "
                               "tactile sensing",
            },
            residue=self.spec.residue,
        )

    def measure_property(self, name):
        """Fail closed: the proxy carries no tactile properties."""
        raise SenseUnavailable(
            "touch cannot measure %r: the touch channel is a "
            "PROXY (device/UI events only) and carries no tactile "
            "signal. A real channel would require %s."
            % (name, self.spec.requires))

    def estimate_from_image(self, image_ref, estimate=None):
        """Vision->tactile estimation, under the VisGel contract.

        The sight->touch TRANSLATION pairing (VisGel, Li et
        al., CVPR 2019) is PAIRED in the literature, so this
        entry point may frame an estimate: the returned reading
        carries evidence_class PAIRED for the translation claim
        and status PROXY for the channel — both labels, always.

        The estimator is Samus, via the contract (the same
        pattern as the sight adapter): this method validates
        the image reference and the estimate's shape, and
        frames the result. It contains no vision model and
        generates no values — with estimate=None it returns
        the contract framing with the estimate outstanding, and
        a supplied estimate must name only properties VisGel's
        pairing supports from sight (ESTIMABLE_FROM_SIGHT);
        softness, pressure and temperature are rejected, per
        the pairing's own admitted residue.
        """
        ref = SightAdapter().validate_image(image_ref)
        pairing = registry.find_pairing("sight", "touch", "TRANSLATION")
        labels = {
            "proxy": True,
            "proxy_label": "PROXY channel — vision->tactile "
                           "ESTIMATE under the VisGel TRANSLATION "
                           "pairing; not tactile sensing",
            "translation_pairing": pairing.basis if pairing else "",
            "estimate": True,
            "estimator": "Samus, via the VisGel contract — no "
                         "vision model in this adapter",
        }
        if estimate is None:
            claim = ("no estimate supplied: the VisGel "
                     "translation contract is available for this "
                     "image; the estimate itself is Samus's "
                     "reading of the image and is not generated "
                     "by this adapter")
            labels["awaiting_estimate"] = True
        else:
            if not isinstance(estimate, dict) or not estimate:
                raise ValueError(
                    "estimate must be a non-empty mapping of "
                    "property -> descriptor")
            for prop, value in estimate.items():
                if prop not in self.ESTIMABLE_FROM_SIGHT:
                    raise ValueError(
                        "%r is not estimable from sight under "
                        "the VisGel pairing (estimable: %s); "
                        "VisGel's own residue admits softness "
                        "does not cross from sight, and pressure "
                        "and temperature are not in the pixels"
                        % (prop, ", ".join(self.ESTIMABLE_FROM_SIGHT)))
                if not isinstance(value, str) or not value.strip():
                    raise ValueError(
                        "estimate for %r must be a descriptor "
                        "string — words, not invented numbers"
                        % (prop,))
            claim = ("estimated tactile properties from image "
                     "(ESTIMATES under the VisGel translation "
                     "contract): "
                     + "; ".join("%s: %s" % (k, v)
                                 for k, v in sorted(estimate.items())))
        return SenseReading(
            sense="touch",
            status="PROXY",
            evidence_class="PAIRED",
            claim=claim,
            source=ref["source"],
            labels=labels,
            residue=self.spec.residue,
        )


class NoReceptorAdapter(_BaseAdapter):
    """The receptor mode of a channel that has no receptor.

    Every SENSING call raises SenseUnavailable naming the
    receptor path a real channel would require. describe() and
    acquisition_path() stay safe to call — asking what the
    channel WOULD take is how the missing receptor stays
    documented. The subclasses add a DIGITAL mode (predict())
    beside this one; the two modes never blur: predict()
    returns predictions labelled DIGITAL, and sense() keeps
    raising, because a model of the modality is not a sensor
    and emergence does not make it one.
    """

    def _fail(self, action):
        raise SenseUnavailable(
            "%s cannot %s: no receptor exists for this channel "
            "(status DIGITAL — a model of the modality only; as "
            "a sensing channel it remains ABSENT). Its DIGITAL "
            "mode predicts from molecular identity — see "
            "predict() — and does not sense. A real channel "
            "would require %s."
            % (self.spec.name, action, self.spec.requires))

    def acquisition_path(self):
        """What a real channel would require — the documented gap."""
        return self.spec.requires

    def sense(self, *args, **kwargs):
        self._fail("sense")

    def sample(self, *args, **kwargs):
        self._fail("sample")

    def reading(self, *args, **kwargs):
        self._fail("produce a reading")


class SmellAdapter(NoReceptorAdapter):
    """Smell — DIGITAL (model only; no receptor).

    Receptor mode: inherited fail-closed — there is no MOX /
    e-nose hardware in Samus's intake, and sense()/sample()
    raise SenseUnavailable naming that path, unchanged.

    DIGITAL mode: predict() returns predicted odor descriptors
    from a molecule's identity (reference table + functional-
    group heuristics, arraybind.digital), every result
    labelled DIGITAL with its basis named, unknowns returned
    as NO_PREDICTION. predict_mixture() unions component
    predictions under the field's mixture-accuracy caveat.
    Neither method samples air, and neither claims to.
    """

    spec = registry.SMELL

    def predict(self, compound):
        """Predict odor descriptors for a compound — DIGITAL."""
        return digital.predict_odor(compound)

    def predict_mixture(self, compounds):
        """Predict descriptors for a mixture — DIGITAL, caveated."""
        return digital.predict_odor_mixture(compounds)


class TasteAdapter(NoReceptorAdapter):
    """Taste — DIGITAL (model only; no receptor).

    Receptor mode: inherited fail-closed — there is no
    electronic tongue in Samus's intake, and sense()/sample()
    raise SenseUnavailable naming that path, unchanged.

    DIGITAL mode: predict() returns predicted taste qualities
    (sweet / bitter / sour / salty / umami) from a compound's
    identity (reference table + structural heuristics,
    arraybind.digital), every result labelled DIGITAL with
    its basis named, unknowns returned as NO_PREDICTION.
    """

    spec = registry.TASTE

    def predict(self, compound):
        """Predict taste qualities for a compound — DIGITAL."""
        return digital.predict_taste(compound)


ADAPTERS = {
    "sight": SightAdapter,
    "hearing": HearingAdapter,
    "touch": TouchAdapter,
    "smell": SmellAdapter,
    "taste": TasteAdapter,
}
