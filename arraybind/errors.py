"""ArrayBind exceptions.

The fail-closed pair, modelled on the estate's cpu_seat pattern
(``CpuSeatUnavailable`` in Cell-DNA's cpu_seat.py): when a channel
cannot serve a request, the exception NAMES what is missing —
the receptor path a real channel would require — instead of
letting the caller proceed on synthesised data. No code path in
this package fabricates a reading for a sense Samus does not have.
"""


class SenseUnavailable(RuntimeError):
    """A sense was asked to sense, and it cannot.

    Raised by the receptor mode of the DIGITAL channels (smell,
    taste) on any sensing call — a model of a modality is not a
    sensor — by the Array facade for cross-modal requests
    involving a channel with no signal, and by the touch proxy
    when it is asked for a tactile property (texture, pressure,
    temperature, softness) that device/UI events do not carry.
    The message names the acquisition path: what hardware would
    have to exist for the request to be answerable.
    """


class CrossModalNotPaired(RuntimeError):
    """A cross-modal request named a pairing the record does not support.

    Doctrine 2 of the honest-senses doctrine (README.md): a sense
    may stand in for another only where paired data supports the
    translation. CROSS-MODAL.md is the table of record; a pairing
    that is not in it — or that involves an absent sense — raises
    here, citing the doctrine.
    """
