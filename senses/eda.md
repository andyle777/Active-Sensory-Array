# Electrodermal activity (EDA) — reference entry

**Status: REFERENCE — not a channel.** The Array has no EDA
receptor; nothing here samples skin. This entry records what
an EDA figure handed to the Array from an external device
would mean, and what it would not. *(Staged 29 Dec 2026,
estate article upgrade extension pass; source:
`~/workspace/research_notes/GOOGLE-ELECTRODERMAL-SENSING-EDA-2026.md`.
Code mirror: `arraybind/eda.py`.)*

## What EDA measures

- **Arousal. Not valence.** Skin conductance rises for stress
  *or* excitement; the two are not separable from this signal.
  Any EDA-derived output in the Array is labelled arousal-only,
  and `arraybind.eda.assert_no_valence()` fails any output
  carrying a valence term.

## Comparison baseline

- Circadian, **double-peaked**: in ~10M hours from ~16,000
  people, skin conductance level reaches its **nadir near
  22:00** and its **zenith near 06:00**. An SCL figure is read
  against that baseline, never as an absolute.

## Evidence status

- **Preprint-sourced**, and the association evidence is
  cross-sectional. This entry is a reference record with its
  caveats attached — not a validated sensing claim, and it
  changes no channel's status in the inventory.
