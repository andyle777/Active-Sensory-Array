"""Importance-scored token selection for sight-channel video.

STAGED (estate article upgrade, extension pass, 29 Dec 2026).
Source note: GOOGLE-VIDEO-MAE-128-FRAMES-2026.md.

The note's mechanism: an adaptive token scorer, learned
jointly with the tokenizer, reconstructs only the
highest-importance tokens instead of all masked tokens —
beating uniform and motion-based masking and cutting decoder
compute enough to train on 128-frame clips on one machine.

The Array's sight channel has no VideoMAE model and trains
nothing; what is staged here is the SELECTION CONTRACT and its
benchmark harness, with a deterministic scorer standing in for
the learned one: each token (a frame/patch feature vector) is
scored by its deviation from the clip mean — the tokens that
differ from the clip's background are the ones carrying the
event. select_tokens() spends the processing budget on the
highest-scored tokens ("importance") or spreads it evenly
("uniform", the current handling). benchmark() runs both on a
fixed synthetic clip set and reports, for each strategy, the
signal-token recall (accuracy proxy: of the tokens carrying
the labelled event, how many the budget bought) and the
compute spent (tokens processed). The learned scorer, if one
is ever bound, must beat THIS benchmark, not a prose claim.
"""

import math


def score_tokens(tokens):
    """Score each token by L2 deviation from the clip mean vector."""
    if not tokens:
        return []
    width = len(tokens[0])
    n = float(len(tokens))
    mean = tuple(sum(t[i] for t in tokens) / n for i in range(width))
    scores = []
    for token in tokens:
        dist = math.sqrt(sum((token[i] - mean[i]) ** 2
                             for i in range(width)))
        scores.append(dist)
    return scores


def select_tokens(tokens, budget, strategy="importance"):
    """Return the indices of the tokens the budget is spent on."""
    if budget < 0:
        raise ValueError("budget must be >= 0")
    budget = min(budget, len(tokens))
    if strategy == "uniform":
        if budget == 0:
            return []
        step = float(len(tokens)) / budget
        return sorted(set(int(i * step) for i in range(budget)))
    if strategy == "importance":
        scores = score_tokens(tokens)
        order = sorted(range(len(tokens)),
                       key=lambda i: (-scores[i], i))
        return sorted(order[:budget])
    raise ValueError("strategy must be 'importance' or 'uniform'")


def make_clip(n_tokens=32, n_signal=6, width=4, seed=7):
    """A fixed synthetic clip: background tokens near a centre,
    signal tokens displaced from it. Deterministic (seeded LCG —
    stdlib only, no platform dependence)."""
    state = [seed]

    def rnd():
        state[0] = (1103515245 * state[0] + 12345) % (2 ** 31)
        return state[0] / float(2 ** 31)

    centre = tuple(0.5 for _ in range(width))
    tokens = []
    signal = set()
    signal_idx = set(range(3, 3 + n_signal * 4, 4))  # spread out
    for i in range(n_tokens):
        if i in signal_idx and len(signal) < n_signal:
            signal.add(i)
            tokens.append(tuple(c + 2.0 + rnd() * 0.1 for c in centre))
        else:
            tokens.append(tuple(c + (rnd() - 0.5) * 0.1
                                for c in centre))
    return tokens, signal


def benchmark(budget=8, clips=5):
    """Uniform vs importance on the fixed clip set.

    Returns {strategy: {"signal_recall": float, "compute": int}}
    — accuracy proxy and compute, both, for both strategies
    (the paired-reporting discipline applies to benchmarks too).
    """
    results = {}
    for strategy in ("uniform", "importance"):
        hits = 0
        total_signal = 0
        compute = 0
        for k in range(clips):
            tokens, signal = make_clip(seed=7 + k)
            chosen = select_tokens(tokens, budget, strategy)
            compute += len(chosen)
            hits += len(set(chosen) & signal)
            total_signal += len(signal)
        results[strategy] = {
            "signal_recall": hits / float(total_signal),
            "compute": compute,
        }
    return results
