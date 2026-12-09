# Prompt backlog

Each file is a self-contained task prompt for a Lean session. Status is
either `done` (the theorem builds in this repository), `open` (not started)
or `partial`.

Rules that apply to every prompt are in `AGENTS.md`. In short: Lean 4 pinned,
`Std` only, no `sorry`, no `native_decide`, every legal claim cites its
instrument and section, and a task is done only when `lake build` is green
and the result is written down.

Order: H00-H03 are infrastructure, H04 and H10-H12 are the open structural
work, H05-H09 are rule models, H13 is the release.
