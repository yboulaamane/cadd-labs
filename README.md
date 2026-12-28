# cadd-labs

Jupyter notebooks for cheminformatics, machine learning for drug discovery, structure-based design
and molecular dynamics. All 24 notebooks sit in the repository root and open in
[Google Colab](https://colab.research.google.com/) with nothing to install beforehand: each one
installs what it needs and downloads its own public data.

## Suggested learning order

Start at the top. The last column points to the more advanced notebook that builds on each tutorial.

### Beginner

| Step | Notebook | Then go deeper with |
| --- | --- | --- |
| 1 | [NumPy and TensorFlow basics](numpy_tf.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/numpy_tf.ipynb) | [Neural network with TensorFlow](NN_tf.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/NN_tf.ipynb) |
| 2 | [Neural network with Keras](NN_keras.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/NN_keras.ipynb) | [CNN on CIFAR-10](CNN.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/CNN.ipynb) |
| 3 | [ROC curve with the visualization API](plot_roc_curve_visualization_api.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/plot_roc_curve_visualization_api.ipynb) | [scaffold-safari](scaffold-safari.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/scaffold-safari.ipynb) |
| 4 | [Tanimoto similarity](Tanimoto_similarity.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/Tanimoto_similarity.ipynb) | [chem-atlas](chem-atlas.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/chem-atlas.ipynb) |
| 5 | [Chemical space with PCA and t-SNE](t-SNE_visualizing_chemical_space.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/t-SNE_visualizing_chemical_space.ipynb) | [chem-atlas](chem-atlas.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/chem-atlas.ipynb) |
| 6 | [Drug-likeness and ADMET](admet_druglikeness.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/admet_druglikeness.ipynb) | |

### Intermediate

| Step | Notebook | Then go deeper with |
| --- | --- | --- |
| 7 | [1D CNN on fingerprints](cnn_fingerprints_vs.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/cnn_fingerprints_vs.ipynb) | [bit-vs-pixel](bit-vs-pixel.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/bit-vs-pixel.ipynb) |
| 8 | [2D CNN on structure images](cnn_images_vs.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/cnn_images_vs.ipynb) | [bit-vs-pixel](bit-vs-pixel.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/bit-vs-pixel.ipynb) |
| 9 | [Pharmacophore modeling](pharmacophore_modeling.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/pharmacophore_modeling.ipynb) | [scaffold-safari](scaffold-safari.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/scaffold-safari.ipynb) |
| 10 | [Molecular docking with AutoDock Vina](docking_autodock_vina.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/docking_autodock_vina.ipynb) | [dock-and-tell](dock-and-tell.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/dock-and-tell.ipynb) |
| 11 | [Protein-ligand interactions](protein_ligand_interactions.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/protein_ligand_interactions.ipynb) | [dock-and-tell](dock-and-tell.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/dock-and-tell.ipynb) |
| 12 | [Protein MD with GROMACS](MD-simulation-Gromacs.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/MD-simulation-Gromacs.ipynb) | [trajectory-tales](trajectory-tales.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/trajectory-tales.ipynb) |

### Advanced

| Step | Notebook | Builds on |
| --- | --- | --- |
| 13 | [chem-atlas](chem-atlas.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/chem-atlas.ipynb) | Tanimoto similarity, PCA and t-SNE |
| 14 | [scaffold-safari](scaffold-safari.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/scaffold-safari.ipynb) | ROC curves, the CNN screening notebooks |
| 15 | [potency-oracle](potency-oracle.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/potency-oracle.ipynb) | scaffold-safari |
| 16 | [boost-and-seek](boost-and-seek.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/boost-and-seek.ipynb) | potency-oracle |
| 17 | [bit-vs-pixel](bit-vs-pixel.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/bit-vs-pixel.ipynb) | 1D and 2D CNN screening notebooks |
| 18 | [shap-sleuth](shap-sleuth.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/shap-sleuth.ipynb) | scaffold-safari |
| 19 | [graph-gang](graph-gang.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/graph-gang.ipynb) | bit-vs-pixel |
| 20 | [dock-and-tell](dock-and-tell.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/dock-and-tell.ipynb) | Docking, protein-ligand interactions |
| 21 | [conformer-zoo](conformer-zoo.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/conformer-zoo.ipynb) | Docking |
| 22 | [trajectory-tales](trajectory-tales.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/trajectory-tales.ipynb) | GROMACS MD |

## What each notebook covers

| Notebook | What it does |
| --- | --- |
| [numpy_tf](numpy_tf.ipynb) | NumPy arrays, broadcasting, matrix multiplication, and TensorFlow tensors |
| [NN_tf](NN_tf.ipynb) | A dense network on MNIST with an explicit `tf.GradientTape` training loop |
| [NN_keras](NN_keras.ipynb) | A dense network on MNIST with the Keras functional API, validation split and dropout |
| [CNN](CNN.ipynb) | A 2D convolutional network on CIFAR-10 images |
| [plot_roc_curve_visualization_api](plot_roc_curve_visualization_api.ipynb) | ROC curves and AUC with scikit-learn, and why ROC-AUC can mislead in virtual screening |
| [Tanimoto_similarity](Tanimoto_similarity.ipynb) | Morgan fingerprints and Tanimoto similarity, for one pair and as a matrix |
| [t-SNE_visualizing_chemical_space](t-SNE_visualizing_chemical_space.ipynb) | PCA and t-SNE maps of MAO-B actives and inactives from ChEMBL |
| [admet_druglikeness](admet_druglikeness.ipynb) | Lipinski and Veber rules, PAINS and Brenk alerts, ADMET-AI predictions |
| [cnn_fingerprints_vs](cnn_fingerprints_vs.ipynb) | 1D CNN on Morgan fingerprints for MAO-B, against a random forest baseline |
| [cnn_images_vs](cnn_images_vs.ipynb) | 2D CNN on drawings of MAO-B structures, against a random forest baseline |
| [pharmacophore_modeling](pharmacophore_modeling.ipynb) | 2D pharmacophore fingerprint and 3D overlay screening of MAO-B compounds |
| [docking_autodock_vina](docking_autodock_vina.ipynb) | Docking into MAO-B (PDB 2V5Z) with a redocking RMSD check |
| [protein_ligand_interactions](protein_ligand_interactions.ipynb) | Interaction fingerprint of safinamide in MAO-B with ProLIF |
| [MD-simulation-Gromacs](MD-simulation-Gromacs.ipynb) | Lysozyme in water, from the crystal structure to RMSD and radius of gyration |
| [chem-atlas](chem-atlas.ipynb) | Fingerprints, descriptors, PCA, t-SNE, clustering and property profiles across datasets |
| [scaffold-safari](scaffold-safari.ipynb) | Random vs scaffold splits, baselines, calibration and conformal prediction |
| [potency-oracle](potency-oracle.ipynb) | Leak-free pIC50 regression, y-randomization and applicability domains |
| [boost-and-seek](boost-and-seek.ipynb) | Optuna-tuned gradient boosting, Williams plots and applicability-domain checks |
| [bit-vs-pixel](bit-vs-pixel.ipynb) | 1D CNN, 2D CNN and random forest compared on random and scaffold splits |
| [shap-sleuth](shap-sleuth.ipynb) | SHAP and LIME explanations, with atom-level maps of fingerprint contributions |
| [graph-gang](graph-gang.ipynb) | Multi-task graph convolutional network on Tox21 nuclear-receptor assays |
| [dock-and-tell](dock-and-tell.ipynb) | Pose RMSD, contact recovery and scoring-function ranking on public PDB complexes |
| [conformer-zoo](conformer-zoo.ipynb) | Clustering of public CYP3A4 crystal conformations and medoid selection |
| [trajectory-tales](trajectory-tales.ipynb) | RMSD, RMSF, radius of gyration, contact maps and essential dynamics |

## Quick mode

Most notebooks define `QUICK_MODE = True` near the top. It keeps a run short enough for a class
(smaller subsets, fewer epochs or trials). Set it to `False` for the full run. In the MAO-B
tutorials that download from ChEMBL, quick mode stops after the first 2,000 activity records.

## Running locally

```bash
pip install -r requirements.txt
jupyter lab
```

[`requirements.txt`](requirements.txt) lists the Python packages used across the notebooks.
The GROMACS notebook also needs GROMACS itself: `conda install -c conda-forge gromacs`.

## Data

- **ChEMBL**: MAO-B (target [CHEMBL2039](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL2039)) activity data in the t-SNE, CNN and pharmacophore tutorials. ChEMBL data is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
- **MoleculeNet** (BBBP, BACE, ESOL, Tox21, ClinTox) and **B3DB**: the advanced notebooks download these public benchmarks directly.
- **RCSB PDB**: structures [2V5Z](https://www.rcsb.org/structure/2V5Z) (MAO-B), [1AKI](https://www.rcsb.org/structure/1AKI) (lysozyme), [1HSG](https://www.rcsb.org/structure/1HSG) (HIV-1 protease), the CYP3A4 crystal structures and the ubiquitin ensemble 2K39.
- **Built-in datasets**: MNIST and CIFAR-10 (Keras), Wine (scikit-learn).

## Credits

- The PCA and t-SNE notebook is adapted from Pat Walters' [visualizing chemical space notebook](https://github.com/PatWalters/workshop/blob/master/predictive_models/2_visualizing_chemical_space.ipynb).
- The docking notebook uses [AutoDock Vina](https://vina.scripps.edu/) and [Meeko](https://github.com/forlilab/Meeko); the interaction notebook uses [ProLIF](https://prolif.readthedocs.io/); the ADMET notebook uses [ADMET-AI](https://github.com/swansonk14/admet_ai).
- The GROMACS notebook follows Justin Lemkul's [lysozyme in water tutorial](http://www.mdtutorials.com/gmx/lysozyme/index.html). For protein-ligand MD of your own system, see [GMXFlow](https://github.com/yboulaamane/GMXFlow).
- The ROC notebook is adapted from the scikit-learn example [ROC Curve with Visualization API](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_roc_curve_visualization_api.html) (BSD 3-Clause, copyright the scikit-learn developers).
