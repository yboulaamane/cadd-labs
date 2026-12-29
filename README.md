# cadd-labs

Jupyter notebooks for cheminformatics, machine learning for drug discovery, structure-based
design and molecular dynamics, all in the repository root. The teaching notebooks can be opened in
[Google Colab](https://colab.research.google.com/); their setup cells install required packages and the
public examples document their inputs. Most of the new examples can also run entirely offline once
packages are installed. The research notebooks, such as
chem-atlas and scaffold-safari, read prepared tables from a local `data/` folder; see
[Data](#data).

## Notebooks

### Cheminformatics and chemical space

| Notebook | What it does | Runtime |
| --- | --- | --- |
| [Tanimoto similarity](Tanimoto_similarity.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/Tanimoto_similarity.ipynb) | Morgan fingerprints and Tanimoto similarity, for one pair and as a similarity matrix | CPU |
| [Chemical space with PCA and t-SNE](t-SNE_visualizing_chemical_space.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/t-SNE_visualizing_chemical_space.ipynb) | Projects MAO-B actives and inactives from ChEMBL onto two dimensions | CPU |
| [chem-atlas](chem-atlas.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/chem-atlas.ipynb) | Chemical space mapping with fingerprints, descriptors, PCA, t-SNE, UMAP, k-means, Butina clustering and property radars | CPU |

### Structure-based design and ADMET

| Notebook | What it does | Runtime |
| --- | --- | --- |
| [Molecular docking with AutoDock Vina](docking_autodock_vina.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/docking_autodock_vina.ipynb) | Docks inhibitors into MAO-B (PDB 2V5Z), with a redocking RMSD check and a score table | CPU |
| [Protein-ligand interactions](protein_ligand_interactions.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/protein_ligand_interactions.ipynb) | Interaction fingerprint of the MAO-B site with ProLIF, as a table, 2D diagram and 3D view | CPU |
| [Pharmacophore modeling](pharmacophore_modeling.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/pharmacophore_modeling.ipynb) | Features of a known inhibitor, then 2D and 3D pharmacophore screening with enrichment | CPU |
| [Drug-likeness and ADMET](admet_druglikeness.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/admet_druglikeness.ipynb) | Lipinski/Veber rules, PAINS/Brenk alerts and ADMET-AI predictions | CPU |
| [dock-and-tell](dock-and-tell.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/dock-and-tell.ipynb) | Docking score heatmaps, engine comparison, pose RMSD, PLIP interactions and benchmarks (saved outputs, private data) | CPU |

### Machine learning for activity prediction

| Notebook | What it does | Runtime |
| --- | --- | --- |
| [1D CNN on fingerprints](cnn_fingerprints_vs.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/cnn_fingerprints_vs.ipynb) | Classifies MAO-B actives and inactives from Morgan fingerprints, against a random forest baseline | CPU |
| [2D CNN on structure images](cnn_images_vs.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/cnn_images_vs.ipynb) | The same task from 2D drawings of the structures | CPU or GPU |
| [scaffold-safari](scaffold-safari.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/scaffold-safari.ipynb) | Multi-target classification across 6 targets on random vs Bemis–Murcko scaffold splits, with baselines, bootstrap 95% CIs, calibration and split conformal prediction | CPU |
| [potency-oracle](potency-oracle.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/potency-oracle.ipynb) | Leakage-free pIC50/pMIC regression with repeated 5×5 CV, Q²F1–F3, CCC, y-randomization, Williams and kNN applicability domains, and approved-drug screening | CPU |
| [boost-and-seek](boost-and-seek.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/boost-and-seek.ipynb) | Optuna-tuned XGBoost, LightGBM and CatBoost on random and scaffold splits, applicability-domain validation and library screening | CPU |
| [bit-vs-pixel](bit-vs-pixel.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/bit-vs-pixel.ipynb) | 1D CNN (Morgan) vs 2D CNN (structure images) vs an RF-ECFP4 baseline on random and scaffold splits | CPU or GPU |
| [shap-sleuth](shap-sleuth.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/shap-sleuth.ipynb) | TreeSHAP, LIME and ranked per-atom attributions on scaffold-split random forest models | CPU |
| [graph-gang](graph-gang.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/graph-gang.ipynb) | Multi-task GCN, CheMeleon fine-tuning and NNConv on protein–ligand graphs (saved outputs, private data) | CPU or GPU |

### Molecular dynamics and conformers

| Notebook | What it does | Runtime |
| --- | --- | --- |
| [Protein MD with GROMACS](MD-simulation-Gromacs.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/MD-simulation-Gromacs.ipynb) | Lysozyme in water, from the crystal structure to a 1 ns trajectory, its RMSD and radius of gyration | GPU |
| [trajectory-tales](trajectory-tales.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/trajectory-tales.ipynb) | MD trajectory analysis: RMSD, RMSF, Rg, SASA, H-bonds, PCA and free-energy landscapes, GaMD, MM/PBSA and contacts (saved outputs, private data) | CPU |
| [conformer-zoo](conformer-zoo.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/conformer-zoo.ipynb) | CYP3A4 conformer space: Zernike and ReOmokage descriptors, embeddings, clustering, medoids, RDF descriptors and site of metabolism (saved outputs, private data) | CPU |

For protein-ligand MD of your own system, see [GMXFlow](https://github.com/yboulaamane/GMXFlow).

### General machine learning

| Notebook | What it does | Runtime |
| --- | --- | --- |
| [NumPy and TensorFlow basics](numpy_tf.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/numpy_tf.ipynb) | NumPy arrays and basic TensorFlow operations | CPU |
| [Neural network with TensorFlow](NN_tf.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/NN_tf.ipynb) | A dense network on MNIST digits, written with low-level TensorFlow | CPU |
| [Neural network with Keras](NN_keras.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/NN_keras.ipynb) | A dense network on MNIST digits, written with the Keras functional API | CPU |
| [CNN on CIFAR-10](CNN.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/CNN.ipynb) | A convolutional network that classifies CIFAR-10 images | CPU or GPU |
| [ROC curve with the visualization API](plot_roc_curve_visualization_api.ipynb) <br> [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/plot_roc_curve_visualization_api.ipynb) | scikit-learn example comparing ROC curves of classifiers on the wine dataset | CPU |

## Extended CADD workflows and the benchmark

These notebooks complement the original research collection. The seven offline teaching examples
write tables and figures under `results/`. Some default examples are synthetic; their purpose is
method validation and instruction, not a biological prediction or a production simulation.

| Notebook | Workflow | Default runtime |
| --- | --- | --- |
| [InSilicoBench](insilicobench.ipynb) | Pinned benchmark: redocking, contacts, replica RMSD, solubility, hERG and mitochondrial toxicity, DeLong and applicability domain, PK, ChEMBL, local 2D/3D similarity; CSV/PDF/ZIP export | Linux x86-64 / Colab CPU, public downloads |
| [Molecular data and similarity](molecular_data_similarity.ipynb) | Import or demo compound lists, standardization audit, radius-2 vs radius-3 Morgan similarity | CPU, offline demo |
| [QSAR and model validation](qsar_model_validation.ipynb) | ESOL or user endpoint CSV, random vs scaffold folds, descriptor/fingerprint regressors | CPU, public download or local CSV |
| [Docking and simulation review](docking_simulation_review.ipynb) | Saved public redocking example, replica RMSD diagnostics, optional CSV input | CPU, offline demo |
| [Structure prediction and confidence](structure_prediction.ipynb) | FASTA/Boltz input, pLDDT/PAE import, separate AlphaFold/ColabFold, Boltz-2 and BioEmu2 instructions | CPU review; external GPU prediction |
| [Compound retrieval and formats](public_compound_data.ipynb) | Optional public PubChem CIDs, parent standardization, descriptor audit, SDF round-trip | CPU, offline demo |
| [Constrained molecular design](molecular_generation.ipynb) | Reaction-rule enumeration, property objectives, diversity selection and SDF export | CPU, offline demo |
| [Reaction informatics](reaction_informatics.ipynb) | Mapped reaction SMARTS/SMILES graph audit, formed/broken bonds and template disconnection hypotheses | CPU, offline demo |
| [Active learning](active_learning.ipynb) | Equal-budget random vs forest-disagreement acquisition with a fixed scaffold holdout (synthetic labels) | CPU, offline demo |
| [Free-energy methods](free_energy_methods.ipynb) | FEP, TI and umbrella sampling/WHAM with a synthetic analytic reference | CPU, offline demo |
| [Trajectory diagnostics](trajectory_diagnostics.ipynb) | DCCM, RMSF, contact occupancy and optional real-trajectory DSSP | CPU, synthetic demo or local trajectory |

To open a notebook in Colab, use `https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/<notebook>.ipynb`.
GPU predictors, real simulation inputs and the private research datasets require their own authorized
environments and inputs. **See [MIGRATION.md](MIGRATION.md) before retiring any older notebook copies.**

## Data

- **MAO-B tutorials** (t-SNE, the two CNNs and the pharmacophore screen) download IC50 and Ki
  values for human monoamine oxidase B ([CHEMBL2039](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL2039))
  from ChEMBL. The docking and interaction notebooks download the MAO-B structure
  [2V5Z](https://www.rcsb.org/structure/2V5Z), and the GROMACS notebook downloads
  [1AKI](https://www.rcsb.org/structure/1AKI).
- **Public-data research notebooks** (chem-atlas, scaffold-safari, potency-oracle,
  boost-and-seek, bit-vs-pixel, shap-sleuth) read prepared tables from a local `data/` folder
  (git-ignored). They come from ChEMBL 37, [B3DB](https://github.com/theochem/B3DB),
  MoleculeNet (BBBP, BACE) and [COCONUT](https://coconut.naturalproducts.net/), retrieved on
  15 December 2026; each notebook lists its sources and label rules. They write tables and
  figures to `results/` (git-ignored).
- **Private-data notebooks** (graph-gang, conformer-zoo, trajectory-tales, dock-and-tell) need
  project data that is not in the repository. They keep their captioned saved outputs, and
  read inputs from `data/` when rerun.

ChEMBL data is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Running locally

For the lightweight, offline teaching notebooks, use a separate Python 3.12 environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-smoke.txt
python -m pip install jupyterlab
jupyter lab
```

The offline smoke suite validates the 11 added notebooks and executes the nine offline defaults plus the local-CSV QSAR fixture. It does not rerun InSilicoBench, the six historical public-data research notebooks, the GPU models or the private-data notebooks:

```bash
python tests/smoke_test.py
python scripts/data_inventory.py  # local-only checksums; no upload
```

For research notebook dependencies, consult `requirements.txt` and the notebook setup cells. Install heavy MD, GPU and docking packages in their own compatible environments rather than forcing everything into one Python environment.

[`requirements.txt`](requirements.txt) lists the Python packages used across the notebooks.
The Colab notebooks also install what they need in their first cells. For the GROMACS
notebook: `conda install -c conda-forge gromacs`.

## Credits

* The PCA and t-SNE notebook is adapted from Pat Walters'
  [visualizing chemical space notebook](https://github.com/PatWalters/workshop/blob/master/predictive_models/2_visualizing_chemical_space.ipynb).
* The docking notebook uses [AutoDock Vina](https://vina.scripps.edu/) and
  [Meeko](https://github.com/forlilab/Meeko); the interaction notebook uses
  [ProLIF](https://prolif.readthedocs.io/); the ADMET notebook uses
  [ADMET-AI](https://github.com/swansonk14/admet_ai).
* The GROMACS notebook follows Justin Lemkul's
  [lysozyme in water tutorial](http://www.mdtutorials.com/gmx/lysozyme/index.html).
* The ROC notebook is the scikit-learn documentation example
  [ROC Curve with Visualization API](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_roc_curve_visualization_api.html)
  (BSD 3-Clause, copyright the scikit-learn developers).

