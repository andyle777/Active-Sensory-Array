"""Digital channels — models of a modality, not transducers.

This module is the engine room of the Array's two DIGITAL
channels (smell, taste). A digital channel predicts what a
modality WOULD report, from the identity of a molecule: a
curated reference table of well-known compounds, plus
functional-group heuristics over SMILES-like input. There is
no receptor anywhere in this file. Nothing here samples air,
dissolves a substance, detects, or responds — every output is
a prediction and is labelled DIGITAL, with its basis named
(reference table vs heuristic) so a consumer can weigh it.

The lineage is the field's molecule->percept map work, as held
on the estate's Sensorium shelf:

- OpenPOM (BioMachineLearning / Schmuker group) — the open
  replication of Lee et al.'s Principal Odor Map (Science
  2023): molecular structure -> predicted human odor
  descriptors over the GoodScents/Leffingwell descriptor
  vocabulary. The table below uses that vocabulary.
- smell-pred (gavrielhan, 2025) — the same pyrfume data at
  teaching scale: structure -> odor words directly.
- Receptor2Odorant (Hladis et al., ICLR 2023) — the receptor
  layer beneath the map: molecule + receptor -> activation.
- SmellNet (Feng et al., MIT-MI, ICLR 2026) — the sensor-side
  benchmark whose mixture numbers calibrate this module's
  honesty: 63.3% Top-1 on single substances, 16.0% on UNSEEN
  mixtures. Combined predictions below carry that caveat.

Unknown compounds return an explicit NO_PREDICTION. A digital
channel that invented descriptors for molecules it does not
know would be a padded sense with extra steps.
"""

import re
from dataclasses import dataclass, field


# ------------------------------------------------------------------
# Result type
# ------------------------------------------------------------------

@dataclass
class PredictionResult:
    """One digital-channel prediction, carrying its class and basis.

    `descriptors` are PREDICTED odor descriptors (smell) or
    PREDICTED taste qualities (taste) — the words a model of
    the modality assigns to the molecule. They are not a
    reading of any real sample.
    """

    sense: str
    status: str = "DIGITAL"
    evidence_class: str = "DIGITAL"
    outcome: str = "PREDICTED"        # PREDICTED | NO_PREDICTION
    descriptors: tuple = ()
    basis: str = "none"               # reference_table | heuristic | mixed | none
    input: str = ""
    components: tuple = ()            # per-compound detail (mixtures)
    caveats: tuple = ()
    residue: tuple = ()

    def to_dict(self):
        return {
            "sense": self.sense,
            "status": self.status,
            "evidence_class": self.evidence_class,
            "outcome": self.outcome,
            "descriptors": list(self.descriptors),
            "basis": self.basis,
            "input": self.input,
            "components": [dict(c) for c in self.components],
            "caveats": list(self.caveats),
            "residue": list(self.residue),
        }


DIGITAL_CAVEAT = (
    "DIGITAL prediction from molecular identity — a model of "
    "the modality, not a sensing event. No receptor was "
    "involved; no real sample was measured."
)

MIXTURE_CAVEAT = (
    "Mixture predictions are descriptor unions, not predicted "
    "percepts: the field's benchmark for unseen mixtures is "
    "poor (SmellNet, ICLR 2026: 16.0% Top-1 on unseen mixtures "
    "vs 63.3% on single substances). Treat the combined "
    "descriptors as a parts list, not a predicted smell."
)


# ------------------------------------------------------------------
# Input handling
# ------------------------------------------------------------------

def _looks_like_smiles(text):
    """Heuristic gate: is this string structure, or a name?

    Names go to the table and the name rules only — running
    SMILES pattern-matching over a word like 'unobtanium'
    would manufacture false structure. A string counts as
    SMILES-like if it carries structure punctuation or ring
    digits, or is a short formula-like token.
    """
    if any(ch in text for ch in "=()[]#"):
        return True
    if any(ch.isdigit() for ch in text):
        return True
    if len(text) <= 4 and text[0].isupper():
        return True
    return False


def _normalise_name(text):
    return " ".join(text.strip().lower().replace("_", " ").split())


# ------------------------------------------------------------------
# SMELL — reference table
#
# Well-known odorants and the descriptors the field's published
# maps assign them (GoodScents / Leffingwell vocabulary, as used
# by OpenPOM's replication of the Principal Odor Map). These are
# the textbook exemplars of their families — the compounds a
# perfumery-chemistry course starts from.
# ------------------------------------------------------------------

@dataclass(frozen=True)
class _TableEntry:
    names: tuple
    smiles: str
    descriptors: tuple


ODOR_TABLE = (
    _TableEntry(("isoamyl acetate", "isopentyl acetate", "banana oil"),
                "CC(C)CCOC(C)=O", ("fruity", "banana", "sweet")),
    _TableEntry(("vanillin",),
                "COc1cc(C=O)ccc1O", ("vanilla", "sweet", "creamy")),
    _TableEntry(("limonene", "d-limonene"),
                "CC1=CCC(CC1)C(=C)C", ("citrus", "orange", "fresh")),
    _TableEntry(("benzaldehyde",),
                "O=Cc1ccccc1", ("almond", "cherry", "sweet")),
    _TableEntry(("ethyl butyrate", "ethyl butanoate"),
                "CCCC(=O)OCC", ("fruity", "pineapple", "sweet")),
    _TableEntry(("ethyl maltol",),
                "CCC1=C(O)C(=O)C=CO1",
                ("caramel", "sweet", "cotton candy")),
    _TableEntry(("eugenol",),
                "COc1cc(CC=C)ccc1O", ("clove", "spicy", "warm")),
    _TableEntry(("menthol",),
                "CC1CCC(C(C1)O)C(C)C", ("mint", "cooling", "fresh")),
    _TableEntry(("citral",),
                "CC(=CCCC(=CC=O)C)C", ("lemon", "citrus", "sharp")),
    _TableEntry(("linalool",),
                "CC(=CCCC(C)(C=C)O)C", ("floral", "lavender", "citrus")),
    _TableEntry(("geraniol",),
                "CC(=CCCC(=CCO)C)C", ("rose", "floral", "sweet")),
    _TableEntry(("methyl salicylate", "wintergreen oil"),
                "COC(=O)c1ccccc1O", ("wintergreen", "mint", "sweet")),
    _TableEntry(("furaneol", "strawberry furanone"),
                "CC1=C(O)C(=O)C(C)O1",
                ("strawberry", "caramel", "sweet")),
    _TableEntry(("gamma-decalactone", "g-decalactone"),
                "CCCCCCC1CCC(=O)O1", ("peach", "fruity", "creamy")),
    _TableEntry(("1-octen-3-one",),
                "CCCCC(=O)C=C", ("mushroom", "metallic", "earthy")),
    _TableEntry(("geosmin",),
                "", ("earthy", "musty", "beetroot")),
    _TableEntry(("2-isobutyl-3-methoxypyrazine", "ibmp"),
                "COc1nccnc1CC(C)C", ("green pepper", "vegetal", "earthy")),
    _TableEntry(("diacetyl", "2,3-butanedione"),
                "CC(=O)C(C)=O", ("buttery", "creamy", "sweet")),
    _TableEntry(("acetic acid", "ethanoic acid"),
                "CC(=O)O", ("vinegar", "sour", "pungent")),
    _TableEntry(("butyric acid", "butanoic acid"),
                "CCCC(=O)O", ("rancid", "cheesy", "sour")),
    _TableEntry(("hydrogen sulfide",),
                "S", ("rotten egg", "sulfurous", "pungent")),
    _TableEntry(("cinnamaldehyde",),
                "O=C/C=C/c1ccccc1", ("cinnamon", "spicy", "warm")),
    _TableEntry(("anethole",),
                "C/C=C/c1ccc(OC)cc1", ("anise", "licorice", "sweet")),
)


def _odor_table_lookup(compound):
    """Return the table entry for a name or SMILES, or None."""
    if not isinstance(compound, str) or not compound.strip():
        return None
    name = _normalise_name(compound)
    raw = compound.strip()
    for entry in ODOR_TABLE:
        if name in entry.names:
            return entry
        if raw == entry.smiles:
            return entry
    return None


# ------------------------------------------------------------------
# SMELL — functional-group heuristics
#
# Standard perfumery-chemistry family rules, applied to
# SMILES-like input. Each rule names the family it fires on;
# the basis is recorded as 'heuristic' so nobody mistakes a
# family guess for a table fact. These rules are coarse by
# design: they predict descriptor FAMILIES, not percepts.
# ------------------------------------------------------------------

def _odor_heuristics(smiles):
    """Return predicted descriptors for a SMILES-like string."""
    s = smiles.strip()
    found = []

    def add(descriptors):
        for d in descriptors:
            if d not in found:
                found.append(d)

    oxidised_sulfur = "S(=O)" in s
    # Thiols and sulfides -> alliaceous / pungent / sulfurous.
    # (Oxidised sulfur — sulfoxides, sulfones — is excluded:
    # it is not the volatile thiol/sulfide family.)
    if not oxidised_sulfur and (
            "[SH]" in s
            or re.search(r"[Cc0-9\)\]]S[Cc0-9\(\[]", s)
            or re.search(r"[Cc]S$", s)
            or s in ("S", "CS", "CSC")):
        add(("alliaceous", "pungent", "sulfurous"))
    # Esters -> fruity. An ester is C(=O)O followed by carbon;
    # a terminal C(=O)O is the acid, handled below.
    if re.search(r"C\(=O\)O[Cc]", s) or re.search(r"[Cc]OC\(=O\)", s):
        add(("fruity", "sweet", "ethereal"))
    # Carboxylic acids -> sour / pungent.
    elif re.search(r"C\(=O\)O$", s) or "C(=O)[OH]" in s:
        add(("sour", "pungent"))
    # Aldehydes -> fatty / green / citrus, by chain length.
    if s.endswith("C=O") or "[H]C=O" in s:
        carbons = s.count("C")
        if carbons <= 6:
            add(("fatty", "green"))
        elif carbons <= 10:
            add(("green", "citrus", "fatty"))
        else:
            add(("fatty", "citrus", "waxy"))
    # Pyrazines (two aromatic ring nitrogens) -> roasted / nutty.
    if re.search(r"n[^()]{0,4}n", s) and "c" in s:
        add(("roasted", "nutty", "earthy"))
    # Terpene hydrocarbons: C/H only, >= 10 carbons, unsaturation
    # or rings -> piney / citrus / resinous.
    skeleton = re.sub(r"[0-9()%+\-\[\]/\\.]", "", s)
    if (skeleton and set(skeleton) <= set("Cc=#")
            and s.count("C") >= 10
            and ("=" in s or any(ch.isdigit() for ch in s))):
        add(("piney", "citrus", "resinous"))
    return tuple(found)


SMELL_RESIDUE = (
    "The chemical composition of any actual air — there is no "
    "receptor; nothing here samples, detects, or responds to "
    "real odorants",
    "Compounds outside the reference table and heuristic "
    "coverage — returned as NO_PREDICTION, never invented",
    "Mixture percepts — combined predictions are descriptor "
    "unions with a stated accuracy caveat, not predicted smells",
)


def predict_odor(compound):
    """Predict odor descriptors for one compound (name or SMILES).

    Returns a PredictionResult: PREDICTED with descriptors and
    a named basis, or NO_PREDICTION for anything the table and
    the heuristics do not cover. Never invents a descriptor.
    """
    entry = _odor_table_lookup(compound)
    if entry is not None:
        return PredictionResult(
            sense="smell",
            outcome="PREDICTED",
            descriptors=entry.descriptors,
            basis="reference_table",
            input=str(compound),
            caveats=(DIGITAL_CAVEAT,),
            residue=SMELL_RESIDUE,
        )
    if isinstance(compound, str) and _looks_like_smiles(compound):
        descriptors = _odor_heuristics(compound)
        if descriptors:
            return PredictionResult(
                sense="smell",
                outcome="PREDICTED",
                descriptors=descriptors,
                basis="heuristic",
                input=compound,
                caveats=(DIGITAL_CAVEAT,
                         "Family-level heuristic prediction from "
                         "functional groups — coarser than a "
                         "reference-table entry."),
                residue=SMELL_RESIDUE,
            )
    return PredictionResult(
        sense="smell",
        outcome="NO_PREDICTION",
        descriptors=(),
        basis="none",
        input=str(compound),
        caveats=(DIGITAL_CAVEAT,
                 "No reference-table entry and no functional-"
                 "group heuristic covers this compound; the "
                 "channel returns NO_PREDICTION rather than an "
                 "invented descriptor."),
        residue=SMELL_RESIDUE,
    )


def predict_odor_mixture(compounds):
    """Predict descriptors for a mixture: the union, with the caveat.

    Each component is predicted on its own; the result is the
    union of the components' descriptors, with per-component
    detail attached and the field's mixture-accuracy caveat
    printed on the result. A union of parts is not a percept.
    """
    components = []
    union = []
    bases = set()
    for compound in compounds:
        result = predict_odor(compound)
        components.append({
            "input": result.input,
            "outcome": result.outcome,
            "descriptors": list(result.descriptors),
            "basis": result.basis,
        })
        bases.add(result.basis)
        for d in result.descriptors:
            if d not in union:
                union.append(d)
    if not union:
        basis = "none"
        outcome = "NO_PREDICTION"
    elif bases == {"reference_table"}:
        basis = "reference_table"
        outcome = "PREDICTED"
    elif bases == {"heuristic"}:
        basis = "heuristic"
        outcome = "PREDICTED"
    else:
        basis = "mixed"
        outcome = "PREDICTED"
    return PredictionResult(
        sense="smell",
        outcome=outcome,
        descriptors=tuple(union),
        basis=basis,
        input=" + ".join(str(c) for c in compounds),
        components=tuple(components),
        caveats=(DIGITAL_CAVEAT, MIXTURE_CAVEAT),
        residue=SMELL_RESIDUE,
    )


# ------------------------------------------------------------------
# TASTE — reference table
#
# The five primary qualities and their textbook exemplars.
# ------------------------------------------------------------------

TASTE_TABLE = (
    _TableEntry(("glucose", "dextrose"), "", ("sweet",)),
    _TableEntry(("fructose",), "", ("sweet",)),
    _TableEntry(("sucrose", "table sugar"), "", ("sweet",)),
    _TableEntry(("lactose",), "", ("sweet",)),
    _TableEntry(("saccharin",), "", ("sweet",)),
    _TableEntry(("aspartame",), "", ("sweet",)),
    _TableEntry(("sorbitol",), "", ("sweet",)),
    _TableEntry(("xylitol",), "", ("sweet",)),
    _TableEntry(("mannitol",), "", ("sweet",)),
    _TableEntry(("glycine",), "", ("sweet",)),
    _TableEntry(("caffeine",), "", ("bitter",)),
    _TableEntry(("quinine",), "", ("bitter",)),
    _TableEntry(("denatonium",), "", ("bitter",)),
    _TableEntry(("propylthiouracil", "prop"), "", ("bitter",)),
    _TableEntry(("magnesium sulfate", "epsom salt"), "", ("bitter",)),
    _TableEntry(("citric acid",), "", ("sour",)),
    _TableEntry(("acetic acid", "ethanoic acid"), "", ("sour",)),
    _TableEntry(("lactic acid",), "", ("sour",)),
    _TableEntry(("sodium chloride", "nacl", "table salt"), "", ("salty",)),
    _TableEntry(("potassium chloride", "kcl"), "", ("salty",)),
    _TableEntry(("monosodium glutamate", "msg", "sodium glutamate",
                 "glutamate"), "", ("umami",)),
    _TableEntry(("inosinic acid", "imp", "inosine monophosphate"),
                "", ("umami",)),
    _TableEntry(("guanylic acid", "gmp", "guanosine monophosphate"),
                "", ("umami",)),
)


def _taste_table_lookup(compound):
    if not isinstance(compound, str) or not compound.strip():
        return None
    name = _normalise_name(compound)
    for entry in TASTE_TABLE:
        if name in entry.names:
            return entry
    return None


# ------------------------------------------------------------------
# TASTE — structural heuristics
#
# Standard gustatory-chemistry family rules: sugars and polyols
# are sweet; alkaloids are bitter; carboxylic acids are sour;
# alkali-metal salts are salty; free glutamate / aspartate is
# umami. Name rules fire on names, structure rules on
# SMILES/formula-like input; the basis is recorded either way.
# ------------------------------------------------------------------

def _taste_heuristics(compound):
    s = compound.strip()
    name = _normalise_name(compound)
    found = []

    def add(qualities):
        for q in qualities:
            if q not in found:
                found.append(q)

    # Alkali-metal salts -> salty (formula-like input: NaCl is
    # the table's, KBr and kin land here).
    if re.match(r"^(Na|K|Li)(Cl|Br|I|F|SO4|CO3|NO3)", s):
        add(("salty",))
    # Free glutamate / aspartate -> umami (name rule).
    if "glutamate" in name or "glutamic" in name:
        add(("umami",))
    if "aspartate" in name or "aspartic" in name:
        add(("umami",))
    # Sugars and polyols -> sweet (name rules: -ose, -itol).
    if name.endswith("ose") or name.endswith("itol"):
        add(("sweet",))
    if _looks_like_smiles(s):
        # Carboxylic acids -> sour (terminal C(=O)O, and not an
        # ester: C(=O)O followed by carbon is the ester rule).
        if (re.search(r"C\(=O\)O$", s) or "C(=O)[OH]" in s) \
                and not re.search(r"C\(=O\)O[Cc]", s):
            add(("sour",))
        # Polyols -> sweet: a carbon chain carrying >= 3
        # hydroxyl branches and nothing else functional.
        if s.count("(O)") >= 3 and "C(=O)" not in s and "N" not in s:
            add(("sweet",))
        # Alkaloids -> bitter: ring nitrogen(s) in a polycyclic
        # structure of >= 10 carbons (nicotine is the shape;
        # aromatic carbons count too).
        ring_closures = sum(s.count(d) for d in "123456789")
        carbons = s.count("C") + s.count("c")
        if ("n" in s or "N" in s) and carbons >= 10 \
                and ring_closures >= 4 and "sweet" not in found:
            add(("bitter",))
    return tuple(found)


TASTE_RESIDUE = (
    "The chemical composition of any actual substance in "
    "solution — there is no electronic tongue; nothing here "
    "samples or responds to a real sample",
    "Intensity and concentration-dependence — the model names "
    "qualities, not strengths, thresholds, or aftertastes",
    "Compounds outside the reference table and heuristic "
    "coverage — returned as NO_PREDICTION, never invented",
)


def predict_taste(compound):
    """Predict taste qualities for one compound (name or structure).

    Same contract as predict_odor: PREDICTED with a named
    basis, or NO_PREDICTION. Never invents a quality.
    """
    entry = _taste_table_lookup(compound)
    if entry is not None:
        return PredictionResult(
            sense="taste",
            outcome="PREDICTED",
            descriptors=entry.descriptors,
            basis="reference_table",
            input=str(compound),
            caveats=(DIGITAL_CAVEAT,),
            residue=TASTE_RESIDUE,
        )
    if isinstance(compound, str) and compound.strip():
        qualities = _taste_heuristics(compound)
        if qualities:
            return PredictionResult(
                sense="taste",
                outcome="PREDICTED",
                descriptors=qualities,
                basis="heuristic",
                input=compound,
                caveats=(DIGITAL_CAVEAT,
                         "Family-level heuristic prediction — "
                         "coarser than a reference-table entry."),
                residue=TASTE_RESIDUE,
            )
    return PredictionResult(
        sense="taste",
        outcome="NO_PREDICTION",
        descriptors=(),
        basis="none",
        input=str(compound),
        caveats=(DIGITAL_CAVEAT,
                 "No reference-table entry and no structural "
                 "heuristic covers this compound; the channel "
                 "returns NO_PREDICTION rather than an invented "
                 "quality."),
        residue=TASTE_RESIDUE,
    )
