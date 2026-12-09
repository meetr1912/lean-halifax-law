# H19 - Axiom audit of headline theorems

Status: done - `tools/axioms.py`, `HalifaxLaw/Axioms.lean`
Depends on: H00

## Prompt

Record what each headline theorem trusts. Write `tools/axioms.py`:

1. Run `lake env lean` on a generated probe with `#print axioms <name>` for
   every headline theorem (listed in the tool, one per module).
2. Parse the output into `HalifaxLaw/Axioms.lean` (GENERATED - do not edit):
   per theorem the axiom list, and `def permitted := [propext, Quot.sound]`.
3. Fail if any theorem depends on `sorryAx`, `Classical.choice`, or an axiom
   outside `permitted`; `--check` fails on drift between probe and file.
4. `notes/axioms.md` lists each permitted use with its theorem and why
   (`decide`/`simp` reduction), and any theorem with no axioms.

## Acceptance

- `python tools/axioms.py --check` passes.
- Every headline theorem in every module is listed; a missing one fails.
- `lake build` proves the generated lists; Std only, no `sorry`, no
  `native_decide`.
- The note states that the audit does not establish that a theorem's legal
  reading is correct or that the model matches the instrument - only that
  the kernel proof rests on the listed axioms and no `sorry`.
