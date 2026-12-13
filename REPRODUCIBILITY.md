# Reproducibility Guide

## Quick start

```bash
make setup-python
. .venv/bin/activate
make verify-open
make manuscript
```

`make verify-open` runs the Python/SymPy/Pint scripts and pytest regressions.
`make verify-wolfram` adds the optional local Wolfram checks if WolframKernel
is installed. `make verify-lean` builds the finite Mathlib kernels.
See the [prerequisites](docs/prerequisites.md) for the required tools.

Run `make verify-source-policy` to check tracked files for common secrets,
PDFs and build artifacts. With all open tools installed, use
`bash scripts/verify_clean_clone.sh` to check a clone or a staging tree,
including the Lean build and manuscript.

## Deterministic export

Create a temporary standalone staging tree outside this source tree:

```bash
python3 scripts/export_standalone.py --output /tmp/onuki2007-companion-export
python3 scripts/verify_standalone_export.py --export /tmp/onuki2007-companion-export
```

The exporter copies tracked public sources from a clean checkout and records
their hashes, origins, and a tree digest. `make verify-clean-export` compares
the digests of two independent exports. Use `--allow-dirty` only for a local
preview of uncommitted changes.

## Scope

The companion documents hand derivations and finite checks. Its retained
limitations are listed in `docs/bounded-limitations.md`. The source article and
historically cited literature are not distributed here.
