# RUNBOOK (placeholder)

If/when you add runnable code, document exact commands here.

Example:
1) Create env:
   python -m venv .venv && . .venv/bin/activate
   pip install -r requirements.txt

2) Run PSI→SSI:
   python -m src.cli psi_to_ssi --input data/samples/psi_sample_01.json --out out/ssi_01.json

3) Run ATT&CK mapping:
   python -m src.cli attck_map --ssi out/ssi_01.json --stm out/stm.json --out out/hypotheses.json
