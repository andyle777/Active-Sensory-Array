"""Channel audit records — the StylEx expressibility bound.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source note: GOOGLE-GENAI-MEDICAL-IMAGERY-INVESTIGATION-2026.md.

StylEx's standing limitation: an audit can only surface
attributes its method can express and vary independently, so
a clean audit certifies only that no EXPRESSIBLE attribute
strongly drives the result. Transferred here as a labelling
requirement: every Array channel audit must state, per
channel, the attributes the audit method could NOT express.
An audit record without that list is invalid — it would read
as a clean bill the method never issued.
"""

from dataclasses import dataclass, field


@dataclass
class ChannelAudit:
    """One channel's audit result, with its expressibility bound."""

    channel: str
    finding: str                       # what the audit found
    expressible_attributes: tuple = ()     # what the method could vary
    inexpressible_attributes: tuple = ()   # what it could NOT express

    def to_dict(self):
        if not self.inexpressible_attributes:
            raise ValueError(
                "audit of channel %r states no inexpressible "
                "attributes: an audit certifies only the "
                "attributes its method could express (StylEx "
                "bound) — name what it could not express, or "
                "the audit does not leave" % (self.channel,))
        return {
            "channel": self.channel,
            "finding": self.finding,
            "expressible_attributes": list(self.expressible_attributes),
            "inexpressible_attributes": list(self.inexpressible_attributes),
            "certifies": "no expressible attribute strongly "
                         "drives the result — nothing more",
        }
