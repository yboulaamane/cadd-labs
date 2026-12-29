# Notebook consolidation and data-retention checklist

CADD Labs is the canonical version-controlled notebook collection. InSilicoBench is the reproducible benchmark within it; it does not replace the specialized research notebooks.

## Migrated curated notebooks

The following four source notebooks retain their original code, markdown and citations. Cached outputs/execution metadata were cleared; this is a source migration, not a byte-for-byte archival backup.

| Original curated notebook | Canonical CADD Labs file |
| --- | --- |
| InSilicoBench – ADMET and Docking | [insilicobench.ipynb](insilicobench.ipynb) |
| 01 – Molecular data and similarity | [molecular_data_similarity.ipynb](molecular_data_similarity.ipynb) |
| 02 – QSAR and model validation | [qsar_model_validation.ipynb](qsar_model_validation.ipynb) |
| 03 – Docking and simulation review | [docking_simulation_review.ipynb](docking_simulation_review.ipynb) |

## Method coverage, not byte equivalence

| Topic | Main notebook(s) to maintain |
| --- | --- |
| Compound retrieval, QC, file conversion, similarity and chemical spaces | public_compound_data, molecular_data_similarity, chem-atlas, Tanimoto_similarity |
| Classification, calibration, uncertainty and BBB | scaffold-safari, admet_druglikeness, insilicobench |
| Regression, domain, validation, boosting and screening | potency-oracle, boost-and-seek, qsar_model_validation |
| CNNs, graph models and explainability | bit-vs-pixel, graph-gang, shap-sleuth |
| Docking, comparison of scores, interactions and pharmacophore | docking_autodock_vina, dock-and-tell, protein_ligand_interactions, pharmacophore_modeling |
| MD, conformers, contacts, DCCM and free energies | MD-simulation-Gromacs, trajectory-tales, conformer-zoo, trajectory_diagnostics, free_energy_methods |
| Structure prediction and confidence | structure_prediction (external GPU predictors, local quality review) |
| Reaction graphs, enumerative design and selection | reaction_informatics, molecular_generation, active_learning |

## What is reproducible and what needs external inputs

- The seven new teaching notebooks have offline defaults. Some are deliberately synthetic numerical/chemical examples; they are not validated endpoint models, clinical evidence, trained generative AI, real predictive structures or protein–ligand free-energy calculations.
- The four migrated notebooks preserve the original source; the benchmark and QSAR default download public data at runtime, and the benchmark pins an x86-64 Linux toolchain. The existing setup is retained rather than quietly changing dependencies or results.
- The six public-data research notebooks (chem-atlas, scaffold-safari, potency-oracle, boost-and-seek, bit-vs-pixel, shap-sleuth) require the prepared, git-ignored input tables documented in their provenance sections. A live database query may not reproduce a historical ChEMBL release or preprocessing result.
- graph-gang, conformer-zoo, trajectory-tales and dock-and-tell include retained historical outputs and require authorized private project inputs. Their merged source is not proof that all underlying analyses can be reproduced without those original trajectories, parameters, tables and configuration files.
- External predictor installations, checkpoints and MSAs are separate from the CPU structure-confidence tutorial. The included command examples link to upstream documentation and have not been executed by the CPU smoke test.
- General external tutorials and specialist workflows are not wholesale copied here. Preserve any customized versions and applicable third-party licenses. A conceptual replacement is not an exact backup of an original notebook.

## Before removing legacy cloud copies

1. Confirm this repository's current commit and retain a local clone (or a separate Git backup).
2. Keep any project-specific original source or figures not demonstrably represented by the consolidated notebooks. Retain the original .ipynb if its embedded outputs matter.
3. Back up the entire authorized data/results workspaces separately from Git. In particular keep simulation trajectories, topologies, parameters, original assay tables, exact dataset snapshots, model checkpoints, logs and screening libraries. Include relevant input/output metadata and permissions; do not make confidential datasets public.
4. Run `python scripts/data_inventory.py` from the clone to create a local checksum inventory of actual data/results files. Compare it to your other backup; don't treat an empty inventory as proof of backup.
5. Verify the needed older notebook against its successor and rerun with the original data where possible. If it cannot be rerun, retain the original in a private archive.
6. Delete duplicates only after verifying recovery. This repository does not certify every legacy notebook, original output or private dataset as safe to discard.

No Drive files are removed by this repository or its tests.
