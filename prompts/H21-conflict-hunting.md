# H21 - Conflict hunting across by-laws, the Charter and policy

Status: open
Depends on: H04, H10, H11
Sources: by-laws in `data/pdf-manifest.csv`; Charter in `data/raw/charter.html`

## Goal

Find rules that cannot all hold at once, and prove each conflict in Lean.
A dangling reference is a defect; a conflict is a contradiction.

## Conflict taxonomy

1. **Contradictory modalities**: one provision prohibits conduct P at a
   time/place, another permits or exempts the same P there.
2. **Competing penalties**: two provisions attach different fine ranges to
   the same conduct (as in the Montreal traffic example).
3. **Mismatched thresholds**: two numbers that jointly govern one decision
   but do not meet (for example an exception longer than the period it
   operates in, or a notice period longer than the ban it precedes).
4. **Cross-instrument conflict**: a by-law requires X while the Charter
   forbids X, or two by-laws impose different duties on the same person.

## Method

1. Extract candidate rules from a bounded slice, with a schema:
   `Rule { instrument, section, modality, subject, time, place, amount }`
   where modality is `Required`, `Prohibited`, `Permitted` or `Exempt`.
2. Encode the slice in `HalifaxLaw/Conflicts.lean`.
3. Define `conflict (r1 r2 : Rule) : Prop`, decidable, with constructors
   mirroring the taxonomy.
4. Prove general theorems (a prohibition and a permission of the same
   conduct at the same time conflict; two penalty ranges that are disjoint
   conflict) and `theorem conflicts_exact : conflictPairs rules = [...] := by decide`.
5. Every conflict names both instruments and quotes both provisions.

## Acceptance

- `lake build` proves the general theorems and the exact conflict list,
  Std only, no `sorry`, no `native_decide`.
- `notes/conflicts.md` lists each conflict with both source links and says
  plainly what is NOT established: that a court would resolve it the same
  way, which provision prevails, or that the conduct is unlawful.
- A "no conflict found" slice is recorded as such, not hidden.
