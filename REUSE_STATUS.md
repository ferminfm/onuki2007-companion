# Reuse and Attribution

Copyright (c) 2026 Fermin Franco-Medrano for the original contributions in this
repository.

This repository uses different licenses for different kinds of material:

* Explanatory text and figures: Creative Commons Attribution 4.0 International
  (CC BY 4.0). This covers the original manuscript sources and generated
  manuscript (main.tex, preamble.tex, macros.tex, sections/, appendices/), the
  original TikZ figures (figures/), and the Markdown documentation (README and
  other .md files, docs/). The [LICENSE](LICENSE) file contains the CC BY 4.0
  license text.

* Software: MIT License. This covers the original Python, shell, Wolfram
  Language and Lean code, the tests, and the build, packaging and workflow
  configuration (src/, scripts/, tests/, formal/, Makefile, pyproject.toml,
  .github/, CITATION.cff and repository configuration files).

* Check maps, manifests and bibliography: CC0 1.0 Universal (CC0 1.0). This
  covers docs/check-map.csv, docs/formal/theorem-to-paper-map.csv, the JSON
  manifests and schemas in docs/, and references/onuki2007_companion.bib. The
  dependency manifest formal/korteweg1901_mathlib/lake-manifest.json is
  configuration and is MIT.

The full license texts are in the [license-texts/](license-texts/) directory:

* [license-texts/CC-BY-4.0.txt](license-texts/CC-BY-4.0.txt) - https://creativecommons.org/licenses/by/4.0/legalcode
* [license-texts/MIT.txt](license-texts/MIT.txt) - https://opensource.org/license/mit
* [license-texts/CC0-1.0.txt](license-texts/CC0-1.0.txt) - https://creativecommons.org/publicdomain/zero/1.0/legalcode

[REUSE.toml](REUSE.toml) records the license of each file using SPDX
identifiers.

Attribution: when reusing material under CC BY 4.0 or MIT, credit "Fermin
Franco-Medrano, Onuki 2007 Guided Derivation Companion,
https://github.com/ferminfm/onuki2007-companion", keep the license notice, and
indicate changes as the license requires. To cite this companion, use
[CITATION.cff](CITATION.cff). Please cite Onuki's original article (Physical
Review E 75, 036304, 2007) for the source theory.

Third-party material: these licenses cover only rights the author can license.
The cited publications (including Onuki 2007 and Korteweg 1901) are not
distributed here and keep their own rights. Dependencies such as Lean/Mathlib,
SymPy and Pint keep their own licenses. Mathematical facts, ideas and methods
are not restricted by copyright. Source PDFs, scans, and extended third-party
text are not distributed. Obtain the cited works through lawful channels before
relying on their source context.
