# REPRODUCIBILITY

## Goal
Enable reviewers to understand and (where possible) reproduce the paper's pipeline:
1) PSI → SSI semantic transformation
2) STM update/decay (temporal window Δt)
3) Rule-based reasoning + SSI+STM → MITRE ATT&CK mapping
4) Explanation assembly (XAI)

## Minimal reproducibility package (already included)
- Pseudocode: `pseudocode/A1..A4`
- Artifact manifest & hashing: `scripts/make_manifest.py`, `MANIFEST.json`
- Environment spec template: `environment/ENVIRONMENT.md`
- Data availability template: `docs/DATA_AVAILABILITY.md`

## What makes reproduction hard
- **Operational SOC/SIEM telemetry** may be under NDA. In that case:
  - Provide anonymized semantic artifacts (SSI traces, mapping rules, templates)
  - Provide synthetic PSI generators or sample PSI events with scrubbed fields
  - Provide exact rule lists and thresholds used in experiments

## If you provide runnable code (recommended)
Add:
- `src/` with a small CLI:
  - `psi_to_ssi`
  - `stm_update`
  - `attck_map`
- `docs/RUNBOOK.md` with exact commands
- `configs/example.yaml` with parameters (Δt, λ, thresholds)

## Determinism checklist
- Fix random seeds
- Record package versions (`pip freeze`)
- Record OS, CPU, RAM
- Provide test input samples + expected outputs (golden files)
