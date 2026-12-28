"""The Array facade — dispatch by sense name, honest inventory,
and the cross-modal guard, in code.

The guard is CROSS-MODAL.md enforced, not paraphrased: a
cross-modal request is permitted only for a pairing in the
registry's table (VisGel vision<->touch TRANSLATION, OmniVinci
sight<->hearing FUSION, ImageBind hub BINDING). Anything else
raises CrossModalNotPaired citing doctrine 2 — including any
request involving smell or taste, because a DIGITAL channel
carries predictions, not signal: there is nothing to translate
from or to, and no operation in the table upgrades a model of
a modality into a sensor of it.

A permit is not a translation. Every pairing in the table is
"PAIRED in the literature; not implemented in the Array" (or, for
fusion, vendor research) — the permit records that the pairing
is legitimate and what it rests on; actually performing a
translation remains unimplemented, and the permit says so.
"""

from dataclasses import dataclass

from . import registry
from .adapters import ADAPTERS
from .errors import CrossModalNotPaired, SenseUnavailable


@dataclass
class CrossModalPermit:
    """A cross-modal pairing request that passed the guard."""

    source: str
    target: str
    operation: str
    evidence_class: str      # PAIRED for every row of the table
    basis: str
    implemented_in_array: bool = False

    def to_dict(self):
        return {
            "source": self.source,
            "target": self.target,
            "operation": self.operation,
            "evidence_class": self.evidence_class,
            "basis": self.basis,
            "implemented_in_array": self.implemented_in_array,
        }


class Array:
    """Dispatch facade over the five channels."""

    def __init__(self):
        self._adapters = {name: cls() for name, cls in ADAPTERS.items()}

    def channel(self, name):
        """Return the adapter for a sense name (KeyError if unknown)."""
        if name not in self._adapters:
            raise KeyError(
                "no such sense: %r (senses are: %s)"
                % (name, ", ".join(sorted(self._adapters))))
        return self._adapters[name]

    def spec(self, name):
        """Return the registry ChannelSpec for a sense name."""
        if name not in registry.CHANNELS:
            raise KeyError("no such sense: %r" % (name,))
        return registry.CHANNELS[name]

    def inventory(self):
        """The honest inventory: every channel's status, and the count.

        The counts are computed from the registry specs, with
        all four statuses always reported (zeros included), and
        the registry is pinned by test to README.md's current
        inventory — PRESENT 2, PROXY 1, DIGITAL 2, ABSENT 0
        (founded 2 / 1 / 2; amended at Andy's order, 29 Dec
        2026, when the DIGITAL class was added).
        """
        channels = []
        counts = {"PRESENT": 0, "PROXY": 0, "DIGITAL": 0, "ABSENT": 0}
        for name in ("sight", "hearing", "touch", "smell", "taste"):
            spec = registry.CHANNELS[name]
            counts[spec.status] = counts.get(spec.status, 0) + 1
            channels.append({
                "name": spec.name,
                "status": spec.status,
                "evidence_class": spec.evidence_class,
                "binding": spec.binding,
            })
        return {"channels": channels, "counts": counts}

    def cross_modal(self, source, target, operation):
        """Guard a cross-modal request against CROSS-MODAL.md.

        Returns a CrossModalPermit for a listed pairing. Raises:
        - SenseUnavailable if either side has no signal to
          translate — an ABSENT sense, or a DIGITAL channel
          (predictions are not signal; binding and fusion do
          not upgrade a model into a sensor);
        - CrossModalNotPaired for any other unlisted pairing,
          citing doctrine 2.
        """
        for name in (source, target):
            if name not in registry.CHANNELS:
                raise KeyError("no such sense: %r" % (name,))
            status = registry.CHANNELS[name].status
            if status in ("ABSENT", "DIGITAL"):
                raise SenseUnavailable(
                    "%s is %s: a cross-modal request involving "
                    "this channel has nothing to translate from "
                    "or to — a model of a modality carries "
                    "predictions, not signal, and no binding, "
                    "fusion or emergence upgrades a model into "
                    "a sensor. A sensing channel would require "
                    "%s."
                    % (name, status, registry.CHANNELS[name].requires))
        pairing = registry.find_pairing(source, target, operation)
        if pairing is None:
            raise CrossModalNotPaired(
                "%s -> %s as %s is not a supported pairing. "
                "Doctrine 2 (README.md): a sense may stand in "
                "for another only where paired data supports the "
                "translation; CROSS-MODAL.md is the table of "
                "record and this pairing is not in it. The "
                "residue is admitted, never hallucinated."
                % (source, target, operation))
        return CrossModalPermit(
            source=pairing.source,
            target=pairing.target,
            operation=pairing.operation,
            evidence_class="PAIRED",
            basis=pairing.basis,
            implemented_in_array=False,
        )
