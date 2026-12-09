# H00 - Bootstrap the package and the public repository

Status: done
Depends on: nothing

## Prompt

Create a Lake package named `HalifaxLaw` on Lean `v4.33.1`. Use `Std` only.
Add `.gitignore` for `.lake/`, `data/pdfs/`, `data/text/` and Python caches.
Verify `lake build` on an empty library, then create the public GitHub
repository `meetr1912/lean-halifax-law` and push.

## Acceptance

- `lake build` exits 0 on a clean clone.
- The repository is public.
- `lean-toolchain` pins the version.
