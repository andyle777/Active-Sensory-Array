# Hearing

**Status: PRESENT**

## The channel as it actually is

- Voice input in conversation, and audio/video files supplied
  for transcription (bounded chunks, resumable).
- Spoken audio out: voice notes and narration — output, listed
  here so the channel's two directions are not confused.
- The estate's audio-side project: **Mystic-AudioSense v1.2.0**
  (Leia P3 maintenance fix landed 28 Dec 2026).

## What it establishes

- Speech content, via transcription — words said, by the audio
  as supplied.
- Sound events present in a supplied recording, at the level the
  recording itself supports.

**Evidence class: DIRECT** — for speech content and recorded
sound.

## Residue — what hearing does not establish

- **The speaker's emotional or internal state.** Audio→emotion
  is CONTESTED, estate-wide: the deep-research record behind
  DOVE-Radiant found dataset leakage in the standard benchmark
  (DAIC-WOZ), no emotion engine controlled-evaluated, and
  self-scored results circular. Prosody can be described;
  feelings cannot be read off it and claimed.
- Anything outside the recording: no standing microphone, no
  ambient listening.

## Estate references

- Mystic-AudioSense v1.2.0 — audio-side work, this channel's
  project.
- DOVE-Radiant (COMPLETE 27 Dec 2026, build) — the cautionary
  record for the contested claim above; see CROSS-MODAL.md.

## Engine binding — wired live (29 Dec 2026)

The HearingAdapter in `arraybind` binds Mystic-AudioSense for
real: the estate tree is configured in the adapter
(`~/workspace/sensorium-makeover-2026-12-27/audiosense`,
overridable via `ARRAYBIND_AUDIOSENSE_TREE`), and the import
is attempted plain, then with the tree on the path — path
configuration lives in the adapter, never in callers.

Demonstrated 29 Dec 2026, actual outcomes:

- **Under the estate venv** (the environment holding the
  editable install and the engine's dependencies):
  `engine_status()` reports the live binding —
  `available: true`, module
  `…/sensorium-makeover-2026-12-27/audiosense/audiosense/__init__.py`,
  version **1.2.0**. The engine's own suite in that
  environment: **53 passed** — its baseline, unregressed, its
  files untouched by this build.
- **Under the bare system interpreter** (`/usr/bin/python3`):
  the binding reports `available: false` and names the exact
  blocker — `ModuleNotFoundError: No module named 'librosa'`
  (the engine's dependency, absent from that interpreter; the
  package itself is present at the tree). The channel serves
  via Samus's own intake there, and the status says so.

Either way the adapter reports which world it is in. The
CONTESTED labelling of prosody/emotion structures is
unchanged by the wiring: a live engine does not make
audio→emotion an established claim.

## External measurement frame — MSEB (added 29 Dec 2026)

Google Research's MSEB benchmark (NeurIPS 2025; note
`~/workspace/research_notes/GOOGLE-MSEB-AUDITORY-BENCHMARK-2026.md`)
measures machine hearing across eight super-tasks and finds, in
the field generally: (1) on every language-content task the ASR
stage is the choke point — semantic fidelity is lost there;
(2) the standard transcribe-then-reason cascade optimises word
error rate, which is not the metric downstream tasks need;
(3) performance collapses on less common languages; (4)
reconstruction degrades sharply under real-world noise; (5) on
non-semantic tasks, sophisticated pretrained models are no better
than raw waveform representations.

Bearing on this inventory: MSEB is independent corroboration for
keeping the audio→emotion claim at CONTESTED — the field's own
benchmark shows the hearing cascade is capped by its first
stage's objective, before any emotion inference is attempted.
It also bounds the PRESENT claim above: "speech content, via
transcription" inherits the ASR bottleneck and the
less-common-language collapse, and should be read with those
limits attached. No status changes: hearing stays PRESENT
(DIRECT for speech content as supplied), audio→emotion stays
CONTESTED.
