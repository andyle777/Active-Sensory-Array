# Cross-Modal — the translation table

The rule, from the honest-senses doctrine: **a sense may stand
in for another only where paired data supports the translation.**
Everything else is residue, and residue is admitted, never
hallucinated.

Evidence classes as defined in ARCHITECTURE.md: DIRECT, PAIRED,
PROXY, CONTESTED, ABSENT. A sixth label appears below —
SPECULATION — for translations with no paired data and no
controlled evaluation behind them anywhere in the record this
repo rests on.

## Table

| Translation | Class | Basis |
|---|---|---|
| Vision → touch | **PAIRED in the literature; not implemented in the Array** | VisGel (Li et al., CVPR 2019): GelSight sensor, ~200 objects, >12,000 touches, >3M paired visual/tactile images; translation holds both directions in that setup. Samus has neither the sensor nor the pairing, so no claim from her sight channel inherits this class. |
| Touch → vision | **PAIRED in the literature; not implemented in the Array** | Same VisGel result, reverse direction. The Array's touch channel is PROXY (device events), which is not the tactile signal VisGel translates. |
| Audio → emotion | **CONTESTED** | Estate deep-research record behind DOVE-Radiant: leakage in the standard benchmark (DAIC-WOZ), no emotion engine controlled-evaluated, self-scored results circular. Prosody is describable; a feeling read off a voice is a claim this repo will not carry as fact. |
| Speech ↔ text | **DIRECT (channel-internal)** | Transcription and spoken-audio synthesis are transcoding inside the hearing channel, not cross-modal inference. Listed so nobody promotes them into a "translation" result. |
| Vision → sound / sound → vision | **SPECULATION** | No paired dataset and no controlled evaluation in the estate record. Generative demos elsewhere are not evidence about this Array. |
| Smell → anything / anything → smell | **ABSENT** | The channel does not exist; there is nothing to translate from or to. |
| Taste → anything / anything → taste | **ABSENT** | Same. |

## The VisGel residue, kept on the record

Even the one PAIRED result carries admitted limits, stated by
its authors: the data came from a controlled environment;
colour cannot be inferred from touch; softness cannot be
inferred from sight without pressing. Their proposed fix was
uncertainty modelling — a distribution of outcomes, not a point
answer. A translation that publishes its residue is the standard
every row of this table is held to.

## Promotion rule

A row moves up a class only on new evidence of the kind the
class names: paired data for PAIRED, a controlled evaluation for
CONTESTED. A demo, a benchmark with leakage, or a confident
write-up moves nothing.
