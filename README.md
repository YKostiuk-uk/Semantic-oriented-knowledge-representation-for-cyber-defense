# Semantic-oriented knowledge representation for cyber defense (reproducibility package)

This repository is a **reproducibility & artifacts package** for the paper:

**"СЕМАНТИЧНО ОРІЄНТОВАНИЙ МЕТОД ПОДАННЯ ЗНАНЬ У СИСТЕМАХ ШТУЧНОГО ІНТЕЛЕКТУ ДЛЯ КІБЕРЗАХИСТУ"**

## What is included
- **Pseudocode** for key algorithms (PSI→SSI, STM update/decay, SSI+STM→MITRE ATT&CK mapping, XAI explanation assembly).
- **Reproducibility checklist** (what to run, what to report, what is deterministic).
- **Environment spec** (Python version, package list, seed policy).
- **Data statement** template (public datasets + NDA notes for SOC data).
- **Artifact inventory** and hashing script.
- Folders for **code**, **configs**, **data placeholders**, **figures**, and **paper**.

> Tip: after you upload this repository to GitHub, create a **Release** (e.g., `v1.0.0`) and (optionally) archive it on **Zenodo** to get a DOI.

## Quick start
1. Read **docs/REPRODUCIBILITY.md**
2. Insert pseudocode permalinks into the paper: see **docs/PSEUDOCODE_LINKING.md**
3. If you add runnable code, update:
   - `requirements.txt`
   - `environment/ENVIRONMENT.md`
   - `docs/RUNBOOK.md`

## Directory structure
```
.
├─ pseudocode/              # Algorithms A1–A4 (Markdown)
├─ docs/                    # Reproducibility docs, templates, checklists
├─ environment/             # Environment + dependency information
├─ configs/                 # Example configs (placeholders)
├─ data/                    # Public dataset instructions + placeholders
├─ scripts/                 # Helper scripts (hashing, manifest)
├─ figures/                 # Figures used in paper (placeholders)
└─ paper/                   # Paper source (DOCX/PDF) and supplementary materials
```

## Citation
See `CITATION.cff`.

## License
See `LICENSE`. (You can change it if your venue requires another.)
