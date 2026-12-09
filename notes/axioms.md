# Axiom footprint

## Method

`tools/axioms.py` generates a probe importing `HalifaxLaw` and prints
`#print axioms` for 17 headline theorems, one or more per module, then
parses the kernel's answer into `HalifaxLaw/Axioms.lean` (GENERATED). The
generator refuses any axiom other than `propext` and `Quot.sound`.
`--check` re-runs the probe and compares.

## Result

- 17 theorems audited.
- 9 depend on no axioms at all, including the catalogue snapshot, the
  Noise A = G identity, the Charter section count and the cross-reference
  audits.
- 8 depend only on `propext`, `Quot.sound`, or both - the standard axioms
  that `simp` and `omega` may use.
- None depends on `sorryAx` or `Classical.choice`.

The per-theorem list is the `entries` definition in
`HalifaxLaw/Axioms.lean`, and `permitted_only` proves every entry stays
inside the permitted set.

## Limits

This establishes what each proof rests on. It does not establish that a
model's legal reading is correct, or that the encoded numbers match the
instrument - that is the job of the source notes and the independent
findings check.
