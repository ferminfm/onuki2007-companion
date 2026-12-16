# Onuki 2007 Guided Derivation Companion

This directory is an original guided-derivation companion for Akira Onuki's 2007
Physical Review E paper on dynamic van der Waals theory.

The original paper is required reading. This companion does not reproduce the
paper and does not replace it. It uses Onuki's section order and equation
numbers as navigation aids, then provides original derivations, notation
crosswalks, assumptions, boundary branches, and finite verification checks.

Companion coverage: Section II.A derives the local van der Waals thermodynamic
baseline, coexistence conditions, interface profile, and surface-tension
identity used by the later sections. Section II.B contains an original
derivation guide for the gradient entropy/energy functionals, the relation
`M=CT+K`, the generalized chemical-potential variation, and the entropy
variation boundary term. Section II.C covers equilibrium conditions,
the one-dimensional interface branch, surface tension, and the natural wall
density boundary condition. Section II.D covers the local hydrodynamic
balance-law, energy, entropy-production, pressure-tensor, diagonal
gradient-pressure, local flux-gauge, and boundary-dependent global-entropy
bookkeeping. Appendix A derives the reversible stress tensor from virtual
displacement and records the stress-divergence sign convention. Appendix B
records the scaling definitions, the scaled continuity and momentum
bookkeeping, and the printed-versus-dimensional-source B3 pressure-tensor
branches. It also derives the scaled total-energy density, local energy
equation, and density boundary condition in Appendix B, while keeping global
wall/surface transfer separate. The unpublished simulation-code branch remains
unresolved.

Section III gives a simulation reading guide for method assumptions, finite
estimates, and scenario boundaries without numerical reproduction. The final
summary provides navigation.
Appendix E records an inspected-primary-source reconstruction of Korteweg's
1901 capillary stress and a conditional local tensor crosswalk to Onuki.  It
keeps the source transcription, modern notation, constitutive assumptions,
nonisothermal residual, and non-equivalent energy/entropy/wall objects separate.

## Source-Use Policy

* Equations are cited by source number, not copied as a substitute for the
  source.
* Quotations are avoided except for minimal bibliographic or equation-label
  references.
* Explanatory prose is original and written as a study guide.
* Any future derivation must reconstruct the calculations independently and cite
  the source equation numbers being explained.
* See the [source-use policy](SOURCE_USE_POLICY.md) and the
  [hand-calculation standard](docs/hand-calculation-standard.md).

## Source access and reuse

Consult the original works listed in the [bibliography](references/onuki2007_companion.bib)
for the cited equations and page references. Source PDFs and scans are excluded.
See [reuse and attribution](REUSE_STATUS.md) for citation and redistribution guidance.

## Reuse terms

Different licenses apply to different kinds of material:

| Material | License |
|---|---|
| Explanatory text: manuscript sources and Markdown documentation | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Original TikZ figures | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Software: Python, shell, Wolfram Language and Lean code, tests, build and workflow configuration | [MIT](https://opensource.org/license/mit) |
| Check maps, manifests and bibliography | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |

The [LICENSE](LICENSE) file contains the CC BY 4.0 license text, and [reuse and attribution](REUSE_STATUS.md) gives the full scope of each license, attribution guidance and third-party exclusions. The full license texts are in [license-texts/](license-texts/), and [REUSE.toml](REUSE.toml) records the license of each file with SPDX identifiers. These licenses cover only the author's original contributions; cited publications and dependencies keep their own rights.

## Build and verification

See the [prerequisites](docs/prerequisites.md) and
[reproducibility guide](REPRODUCIBILITY.md) for setup and optional tools.

```bash
make setup-python
. .venv/bin/activate
make verify-open
make manuscript
```

The manuscript build writes an untracked `main.pdf`. The
[verification index](docs/verification-index.md) links the derivations to
scripts. The [check map](docs/check-map.csv) lists selected entry points and
their scope. Run `make python-list` to see all Python checks.

The Python suite uses SymPy, Pint, and pytest to check finite identities,
dimensions, and estimates in Sections II.A/II.B/II.C/II.D, Appendices A and B,
Section III, and the Appendix E comparison. Run `bash scripts/run_verification.sh`
to include [Wolfram traces](docs/wolfram/suite-guide.md) when available.
The [Lean project](docs/formal/theorem-index.md) checks finite component
identities and implications for the Korteweg reconstruction.

See the [limitations](docs/bounded-limitations.md) for the printed and
dimensional-source B3 branches, the unresolved simulation-code question,
and the distinction between local flux identities and global wall transfer.
These checks do not reproduce simulations or prove the continuum model.
