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

| Pair | Operation | Class | Basis |
|---|---|---|---|
| Vision → touch | TRANSLATION | **PAIRED in the literature; not implemented in the Array** | VisGel (Li et al., CVPR 2019): GelSight sensor, ~200 objects, >12,000 touches, >3M paired visual/tactile images; translation holds both directions in that setup. Samus has neither the sensor nor the pairing, so no claim from her sight channel inherits this class. |
| Touch → vision | TRANSLATION | **PAIRED in the literature; not implemented in the Array** | Same VisGel result, reverse direction. The Array's touch channel is PROXY (device events), which is not the tactile signal VisGel translates. |
| Sight ↔ hearing | FUSION | **VENDOR RESEARCH — authors' own numbers, independently unverified; not implemented in the Array** | OmniVinci (Ye et al., NVlabs, arXiv 2025): a 9B omni-modal LLM for joint perception of images, video, audio and text. The mechanism is temporal alignment (next section). Central finding, in the authors' words: modalities reinforce one another in both perception and reasoning. Authors' benchmarks against Qwen2.5-Omni: +19.05 DailyOmni, +1.7 MMAR, +3.9 Video-MME, trained on 0.2T tokens against the comparison model's 1.2T. This is the Array's one strongly-evidenced fusion pair — and it is evidence about a vendor model, not about Samus's channels, which do not run it. |
| Audio → emotion | INFERENCE | **CONTESTED** | Estate deep-research record behind DOVE-Radiant: leakage in the standard benchmark (DAIC-WOZ), no emotion engine controlled-evaluated, self-scored results circular. Prosody is describable; a feeling read off a voice is a claim this repo will not carry as fact. |
| Speech ↔ text | TRANSCODING | **DIRECT (channel-internal)** | Transcription and spoken-audio synthesis are transcoding inside the hearing channel, not cross-modal inference. Listed so nobody promotes them into a "translation" result. |
| Vision → sound / sound → vision | TRANSLATION | **SPECULATION** | No paired dataset and no controlled evaluation in the estate record. Generative demos elsewhere are not evidence about this Array. Note the operation: *generating* sound from vision is translation; the sight↔hearing row above is fusion, a different operation with different evidence. |
| Smell → anything / anything → smell | — | **ABSENT** | The channel does not exist; there is nothing to translate from or to. |
| Taste → anything / anything → taste | — | **ABSENT** | Same. |

## Two operations, kept distinct

**Translation** generates one modality from another: given
vision, produce the tactile signal (VisGel). Its price of
admission is paired data — examples of both sides of the same
event.

**Fusion** generates neither modality from the other. Both
streams are present, embedded into a shared latent space, and
reasoned over jointly. OmniVinci's contribution is *how* the
fusion is held together — temporal alignment, in three parts:

- **Temporal Embedding Grouping** — relative temporal alignment
  between the vision and audio streams.
- **Constrained Rotary Time Embedding** — absolute temporal
  information encoded in the embeddings.
- **OmniAlignNet** — the shared omni-modal latent space the
  aligned embeddings meet in.

Fusion without alignment is two senses in one box; the
alignment is what makes them one perception. The distinction
matters to this Array because its two present channels are
exactly the OmniVinci pair — sight and hearing — so fusion is
the cross-modal operation with real evidence behind it here,
while translation between them (row six of the table) remains
speculation.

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
