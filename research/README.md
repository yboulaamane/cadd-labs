# cadd-labs · research notebooks

Ten research notebooks by **Yassir Boulaamane** ([ORCID 0000-0002-2939-7772](https://orcid.org/0000-0002-2939-7772), [GitHub yboulaamane](https://github.com/yboulaamane)).
They sit beside the Colab notebooks in [cadd-labs](https://github.com/yboulaamane/cadd-labs), the companion repository of [Learn CADD](https://learn-cadd.vercel.app/).

Six notebooks that rely on public bioactivity data have been executed end-to-end on ChEMBL 37, MoleculeNet, B3DB, and COCONUT data (0 errors), with a shared RDKit standardisation & deduplication contract, Bemis–Murcko scaffold splits, floor baselines, applicability-domain validation, uncertainty/calibration checks, and a **"What could fool you here?"** callout in every notebook. The four notebooks that require private project data (`graph-gang`, `conformer-zoo`, `trajectory-tales`, `dock-and-tell`) retain their clearly captioned **Saved results** cells copied unchanged from earlier executed runs.

## Notebooks

| # | Notebook | Theme | Execution status | Carried-over cells | Covers |
|---|---|---|---|---:|---|
| 1 | [chem-atlas](./chem-atlas.ipynb) | Mapping the neighbourhood | Executed (NMDA, BBBP, *A. baumannii*, BACE; ASN skipped) | 78 (ASN, B3DB ECFP6 PCA, BACE similarity) | Chemical space: fingerprints, descriptors, PCA, t-SNE, UMAP, k-means, Butina, similarity, property radar |
| 2 | [scaffold-safari](./scaffold-safari.ipynb) | Hunting actives, one scaffold at a time | Executed (TDO, BBB, AChE, NMDA, MAO selectivity, MAO-B) | 0 | QSAR classification across 6 targets; random vs Bemis–Murcko scaffold splits; Dummy & 7-descriptor physchem baselines; bootstrap 95% CIs; Platt/isotonic calibration & inductive split conformal prediction (BBB) |
| 3 | [potency-oracle](./potency-oracle.ipynb) | Predicting pIC50 without fooling yourself | Executed (*A. baumannii* pMIC + ChEMBL approved-drug screening) | 0 | QSAR regression: RDKit standardisation, leakage-free preprocessing, scaffold split, repeated 5×5 CV, Q²F1–F3, CCC, y-randomization (20 shuffles), Williams/kNN AD, screening |
| 4 | [boost-and-seek](./boost-and-seek.ipynb) | Gradient boosting goes screening | Executed (IDO1, TDO, SIRT2 + approved-drug & COCONUT screening) | 0 | Boosted-tree regression (XGBoost, LightGBM, CatBoost), Optuna inner-CV tuning, Dummy(mean) baseline, random vs scaffold splits, Mahalanobis + nearest-neighbour Tanimoto AD validation, library screening |
| 5 | [bit-vs-pixel](./bit-vs-pixel.ipynb) | Fingerprints versus pictures | Executed (LRRK2, MAO-B, *A. baumannii* + COCONUT sample screening) | 0 | 1D-CNN (Morgan) vs 2D-CNN (structure images) vs RF-ECFP4 & Dummy(prior) baselines on both random and Bemis–Murcko scaffold splits, library screening |
| 6 | [graph-gang](./graph-gang.ipynb) | Messages between atoms | Saved results only (private data) | 31 | Multi-task GCN for steroid-receptor selectivity, CheMeleon fine-tuning, NNConv for protein–ligand graphs |
| 7 | [shap-sleuth](./shap-sleuth.ipynb) | Which atoms gave it away | Executed (*K. pneumoniae* RDKit/MACCS/Morgan + B3DB MACCS) | 0 | RDKit standardisation + dedup, random vs scaffold splits, Dummy(prior) baseline, TreeSHAP & LIME on scaffold-split models, ranked numerical per-atom attributions |
| 8 | [conformer-zoo](./conformer-zoo.ipynb) | CYP3A4 in many shapes | Saved results only (private data) | 105 | Zernike and ReOmokage descriptors, embeddings, clustering, medoids, RDF descriptors, site of metabolism |
| 9 | [trajectory-tales](./trajectory-tales.ipynb) | Watching proteins move | Saved results only (private data) | 57 | MD analysis: RMSD, RMSF, Rg, SASA, H-bonds, PCA and FEL, GaMD, MM/PBSA, contacts, fenestration |
| 10 | [dock-and-tell](./dock-and-tell.ipynb) | Where the ligand sits, and what it touches | Saved results only (private data) | 58 | Docking scores and heatmaps, engine comparison, pose RMSD, PLIP interactions, benchmark results |

## Methodological rigour checklist (executed public-data notebooks)

| Notebook | RDKit std + dedup | Scaffold split | Floor baseline(s) | Uncertainty / calibration / conformal | AD validation | Explainability |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| `chem-atlas` | Contract noted (unsupervised) | — | — | — | — | — |
| `scaffold-safari` | ✓ | ✓ (vs random) | Dummy(prior) + 7-desc `PhysChem-RF` | 500× bootstrap 95% CIs, low-n flags, Platt/isotonic calibration + split conformal (BBB) | — | — |
| `potency-oracle` | ✓ | ✓ (vs random + 5×5 CV) | `Baseline(mean)` + 20× y-randomization | Repeated 5×5 CV SD, Q²F1–F3, CCC | Williams + kNN AD | — |
| `boost-and-seek` | ✓ | ✓ (vs random; inner-CV Optuna) | `Dummy(mean)` | Inner-CV R² vs outer test R²/RMSE/MAE | Mahalanobis + max-Tanimoto RMSE check | — |
| `bit-vs-pixel` | ✓ | ✓ (vs random) | `Dummy(prior)` + `RF-ECFP4` | ROC-AUC, PR-AUC, MCC across splits | — | — |
| `shap-sleuth` | ✓ | ✓ (vs random) | `Dummy(prior)` | Random vs scaffold gap | — | TreeSHAP, LIME, ranked numerical atom table |

## Refreshed headline metrics (scaffold splits)

- **`scaffold-safari`** (RF on Morgan ECFP4, scaffold ROC-AUC [95% bootstrap CI] vs `PhysChem-RF` floor):
  - TDO: **0.942** [0.894, 0.976] (vs PhysChem 0.821)
  - BBB (B3DB): **0.795** [0.771, 0.817] (vs PhysChem 0.746; random RF 0.953)
  - AChE: **0.878** [0.855, 0.903] (vs PhysChem 0.759)
  - NMDA: **0.893** [0.789, 0.967] *(flagged low-n: 34 pos / 11 neg)*
  - MAO selectivity: **0.819** [0.751, 0.874] (vs PhysChem 0.708)
  - MAO-B: **0.860** [0.830, 0.892] (vs PhysChem 0.777)
  - **Calibration & split conformal (`BBB` 3-way scaffold split, α = 0.10 / 90% target):** Brier score improves from **0.192** (uncalibrated RF, ECE 0.084) to **0.190** (Platt, ECE 0.076) and **0.190** (Isotonic, ECE 0.076); empirical test coverage rises from **81.2%** (avg set size 1.26, singleton 73.7%) to **83.8%** (Platt, avg size 1.29, singleton 70.8%) and **85.5%** (Isotonic, avg size 1.34, singleton 66.3%, empty sets 0.0%), illustrating coverage shortfall under scaffold shift.
- **`potency-oracle`** (*A. baumannii* pMIC): RF achieves random test R² **0.642** (RMSE 0.559), repeated 5×5 CV R² **0.665 ± 0.018**, scaffold test R² **0.463** (RMSE 0.722, Q²F1 0.492, CCC 0.649) vs `Baseline(mean)` scaffold R² **−0.057** (y-randomization `cRp² = 0.438`).
- **`boost-and-seek`** (best tuned booster per target, scaffold test R² / RMSE vs `Dummy(mean)`):
  - IDO1: LightGBM **0.596** / 0.742 (random 0.661 / 0.636; Dummy −0.003 / 1.169)
  - TDO: XGBoost **0.372** / 0.680 (random 0.618 / 0.531; Dummy −0.036 / 0.873)
  - SIRT2: LightGBM **0.705** / 0.548 (random XGBoost 0.686 / 0.540; Dummy −0.003 / 1.010)
- **`bit-vs-pixel`** (scaffold ROC-AUC — `RF-ECFP4` vs `fingerprint-1D` CNN vs `image-2D` CNN):
  - LRRK2: **0.925** vs **0.857** vs **0.441** (2D-CNN drops from 0.718 random to worse than chance, MCC 0.0)
  - MAO-B: **0.861** vs **0.664** vs **0.703** (2D-CNN MCC 0.0)
  - *A. baumannii*: **0.942** vs **0.805** vs **0.644** (2D-CNN MCC 0.0)
- **`shap-sleuth`** (RF ROC-AUC / MCC, random → scaffold):
  - *K. pneumoniae* (Morgan): **0.998 / 0.952** → **0.969 / 0.814** (RDKit 0.954 / 0.777, MACCS 0.956 / 0.739; Dummy 0.500 / 0.000)
  - B3DB (MACCS): **0.957 / 0.731** → **0.815 / 0.410** (Dummy 0.500 / 0.000)

## Data provenance

All public datasets were retrieved on **15 December 2026** and stored under `data/` (git-ignored). ChEMBL 37 records were pulled from the EBI `/activity` endpoint with exact-relation filter (`standard_relation = '='`), dropping rows flagged *Outside typical range* or *Potential transcription error*, averaging replicates per canonical SMILES, and converting µg/mL MIC values to molar using each compound's molecular weight.

| File | Source & target ID | Activity / label filter | Used in |
|---|---|---|---|
| `tdo_pic50.csv`, `tdo_class.csv` | ChEMBL 37 `CHEMBL2140` (TDO, *H. sapiens*) | IC50; classification: active pIC50 ≥ 6, inactive < 5 | `boost-and-seek`, `scaffold-safari` |
| `ido1.csv` | ChEMBL 37 `CHEMBL4685` (IDO1, *H. sapiens*) | IC50 → pIC50 | `boost-and-seek` |
| `sirt2_training.csv` | ChEMBL 37 `CHEMBL4462` (SIRT2, *H. sapiens*) | IC50 → pIC50 | `boost-and-seek` |
| `ache.csv` | ChEMBL 37 `CHEMBL220` (AChE, *H. sapiens*) | IC50; active ≤ 1000 nM, inactive > 10000 nM | `scaffold-safari` |
| `nmda.csv` | ChEMBL 37 `CHEMBL2094124` (NMDA receptor, *H. sapiens*) | IC50; active ≤ 1000 nM, inactive > 10000 nM | `scaffold-safari`, `chem-atlas` |
| `maob.csv` | ChEMBL 37 `CHEMBL2039` (MAO-B, *H. sapiens*) | IC50; active ≤ 1000 nM, inactive > 10000 nM | `scaffold-safari`, `bit-vs-pixel` |
| `mao_select.csv` | ChEMBL 37 `CHEMBL1951` (MAO-A) + `CHEMBL2039` (MAO-B) | Compounds measured on both; class 1 = pIC50(B) ≥ 6 and ΔpIC50 ≥ 2 | `scaffold-safari` |
| `lrrk2.csv` | ChEMBL 37 `CHEMBL1075104` (LRRK2, *H. sapiens*) | IC50; active pIC50 > 7.5, inactive < 6.5 | `bit-vs-pixel` |
| `abaumannii_pmic.csv`, `abaumannii.csv` | ChEMBL 37 `CHEMBL614425` (*A. baumannii*, organism) | MIC → pMIC; classification: active ≤ 1 µM, inactive ≥ 10 µM | `potency-oracle`, `bit-vs-pixel`, `chem-atlas` |
| `klebsiella.csv` | ChEMBL 37 `CHEMBL350` (*K. pneumoniae*, organism) | MIC → pMIC; active > 6, inactive < 3.4 | `shap-sleuth` |
| `b3db.csv` | B3DB classification (`github.com/theochem/B3DB`) | Published `BBB+/BBB-` labels (7,807 compounds) | `scaffold-safari`, `shap-sleuth` |
| `bbbp.csv`, `bace_norm.csv` | MoleculeNet BBBP (2,050) and BACE (1,513) | As published | `chem-atlas` |
| `chembl_approved_drugs.csv` | ChEMBL 37 `max_phase = 4` small molecules (3,311) | Stands in for DrugBank (not openly downloadable) | `potency-oracle`, `boost-and-seek` |
| `coconut.csv`, `coconut_screen_sample.csv` | COCONUT 12-2026 CSV lite (Lipinski Ro5 subset) | Random 20,000 sample (seed 42); subsample stands in for unavailable coumarinDB | `boost-and-seek`, `bit-vs-pixel` |

## Layout

```
research/         the ten notebooks (this folder)
data/             input files (git-ignored; see Data provenance above)
results/          tables and figures written by the executed notebooks
requirements.txt  Python dependencies
```

## Running

```bash
pip install -r requirements.txt
jupyter lab research/
```
