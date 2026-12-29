"""Channel-availability schema — Human I/O situational impairments.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source note: GOOGLE-HUMAN-IO-SITUATIONAL-IMPAIRMENTS-2026.md.

The note's transferable design choice: predict a BOUNDED,
universal output — four channels on a four-level scale —
instead of classifying an unbounded set of situations. That is
what lets the scheme generalise to situations never seen.

Channels (the Array's analogues of the note's four):
vision, hearing, vocal, hands. Levels, with the note's names:
"Available", "Slightly affected", "Affected", "Unavailable".

A report carries exactly one level per channel. A free-text
situation label ("in a noisy room", "hands busy driving") in
place of a level is rejected — the situation is the INPUT to
whoever sets the levels, never a value in the schema.
"""

CHANNELS = ("vision", "hearing", "vocal", "hands")
LEVELS = ("Available", "Slightly affected", "Affected", "Unavailable")


class ChannelAvailability:
    """One availability report: exactly one level per channel."""

    def __init__(self, levels):
        if not isinstance(levels, dict):
            raise ValueError("availability report must be a mapping")
        missing = [c for c in CHANNELS if c not in levels]
        extra = [c for c in levels if c not in CHANNELS]
        if missing:
            raise ValueError(
                "availability report is missing channels: %s"
                % ", ".join(missing))
        if extra:
            raise ValueError(
                "availability report names unknown channels: %s"
                % ", ".join(extra))
        for channel, level in levels.items():
            if level not in LEVELS:
                raise ValueError(
                    "channel %r has level %r, which is not one "
                    "of the four levels %s — free-text situation "
                    "labels are not levels; the situation is "
                    "the input, the level is the output"
                    % (channel, level, ", ".join(LEVELS)))
        self._levels = {c: levels[c] for c in CHANNELS}

    def level(self, channel):
        return self._levels[channel]

    def to_dict(self):
        return dict(self._levels)
