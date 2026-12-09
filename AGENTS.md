# Standing rules for agents working in this repository

## Goal

Kernel-checked facts about Halifax Regional Municipality law: structural
audits of published texts, and small rule models whose readings and limits
are written down.

## Build

Windows development, Linux CI. Prepend elan's bin directory to PATH if needed.

```sh
lake build
python tools/catalogue.py --check
python -m unittest discover -s tools -p 'test_*.py'
```

Or run the whole set, with correct arguments and exit codes, as one command:

```sh
python tools/verify_all.py
```

## Proof rules

- Lean 4, pinned in `lean-toolchain`. Do not change the pin casually.
- `Std` only. No Mathlib, no extra dependencies.
- No `sorry`. No `native_decide`. `decide`, `omega`, `simp` and `rfl` are fine.
- Every theorem must build before it is committed. A claim without a green
  `lake build` is not done.
- Prefer general statements over examples, but keep the model honest: if a
  boundary reading is an interpretation, say so.

## Legal-source rules

- Every model cites instrument, section and URL in its module docstring.
- Quote the operative words in a comment or note. Do not paraphrase silently.
- State what the model does NOT establish (liability, enforcement, court
  outcome, exemptions).
- Never commit by-law or statute PDFs. `data/pdfs/` and `data/text/` are
  git-ignored. Record URL and SHA-256 instead.
- Do not describe this repository as an official consolidation.

## Generated files

- Files headed `GENERATED - do not edit` are produced by a tool.
- Change the tool, then regenerate. Commit tool and output together.
- `data/catalogue.csv` comes from `tools/catalogue.py`.
- `HalifaxLaw/Catalogue/Snapshot.lean` comes from
  `tools/generate_catalogue_lean.py`.

## Adding a rule model

1. Download the PDF (`tools/pdfs.py --only <number>`), extract the text.
2. Write the Lean model with the section numbers, the quoted words, and a
   `Limits` paragraph.
3. Add a note under `notes/` with the source link and the theorems proved.
4. Add the module to `HalifaxLaw.lean` and run `lake build`.
