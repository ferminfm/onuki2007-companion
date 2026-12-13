#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"

# See docs/verification-index.md for finite checks and their scope.
PYTHONPATH=src python3 -m onuki2007_companion.cli python-all
python3 -m pytest -q

if command -v WolframKernel >/dev/null 2>&1; then
  WolframKernel -script scripts/wolfram/section_iia_vdw_baseline_checks.wls
  WolframKernel -script scripts/wolfram/section_iib_gradient_entropy_checks.wls
  WolframKernel -script scripts/wolfram/section_iic_equilibrium_wall_checks.wls
  WolframKernel -script scripts/wolfram/appendix_a_reversible_stress_checks.wls
  WolframKernel -script scripts/wolfram/section_iid_hydrodynamic_balance_checks.wls
  WolframKernel -script scripts/wolfram/section_iid_p1_pressure_expansion_checks.wls
  WolframKernel -script scripts/wolfram/appendix_b_scaling_definitions_checks.wls
  WolframKernel -script scripts/wolfram/appendix_b_momentum_b3_checks.wls
  WolframKernel -script scripts/wolfram/appendix_b_b3_typo_candidate_checks.wls
  WolframKernel -script scripts/wolfram/appendix_b_energy_boundary_checks.wls
  WolframKernel -script scripts/wolfram/appendix_b_transition_trace.wls
  WolframKernel -script scripts/wolfram/section_iii_simulation_estimates_checks.wls
  WolframKernel -script scripts/wolfram/korteweg1901_tensor_trace.wls
  WolframKernel -script scripts/wolfram/korteweg_onuki_crosswalk_checks.wls
elif command -v wolframscript >/dev/null 2>&1; then
  wolframscript -file scripts/wolfram/section_iia_vdw_baseline_checks.wls
  wolframscript -file scripts/wolfram/section_iib_gradient_entropy_checks.wls
  wolframscript -file scripts/wolfram/section_iic_equilibrium_wall_checks.wls
  wolframscript -file scripts/wolfram/appendix_a_reversible_stress_checks.wls
  wolframscript -file scripts/wolfram/section_iid_hydrodynamic_balance_checks.wls
  wolframscript -file scripts/wolfram/section_iid_p1_pressure_expansion_checks.wls
  wolframscript -file scripts/wolfram/appendix_b_scaling_definitions_checks.wls
  wolframscript -file scripts/wolfram/appendix_b_momentum_b3_checks.wls
  wolframscript -file scripts/wolfram/appendix_b_b3_typo_candidate_checks.wls
  wolframscript -file scripts/wolfram/appendix_b_energy_boundary_checks.wls
  wolframscript -file scripts/wolfram/appendix_b_transition_trace.wls
  wolframscript -file scripts/wolfram/section_iii_simulation_estimates_checks.wls
  wolframscript -file scripts/wolfram/korteweg1901_tensor_trace.wls
  wolframscript -file scripts/wolfram/korteweg_onuki_crosswalk_checks.wls
else
  printf '%s\n' "Wolfram unavailable; symbolic companion checks skipped"
fi
