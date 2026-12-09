# H13 - Release v0.1.0

Status: done - v0.1.0 and v0.2.0 published; CI green
Depends on: H02, H05-H09 (done); CI

## Prompt

Finish the release:

1. Add `.github/workflows/check.yml`: checkout, `leanprover/lean-action@v1`
   with `build: true`, Python setup, unit tests, `catalogue.py --check`, and
   a grep that fails on `sorry` or `native_decide`.
2. Add unit tests for the catalogue parser and the lookup tool.
3. Ensure every number in the README is produced by a tool, not typed.
4. Tag `v0.1.0` and publish it with `gh release create`.

## Acceptance

- The CI badge is green on `main`.
- `gh release view v0.1.0` exists.
- A fresh clone builds and passes the checks.
