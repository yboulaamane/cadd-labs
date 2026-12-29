<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yboulaamane/cadd-labs/9511d2ca7745654a14df4026a0d1ab6d5b817468/assets/logo-dark.png">
    <img src="https://raw.githubusercontent.com/yboulaamane/cadd-labs/9511d2ca7745654a14df4026a0d1ab6d5b817468/assets/logo.png" alt="CADD Labs" width="248">
  </picture>
</p>

Hands-on Jupyter notebooks for computer-aided drug design (CADD): cheminformatics, machine learning, molecular modeling and simulation.

**34 notebooks** · [Google Colab](https://colab.research.google.com/) · Python

## Notebooks

| Area | Notebooks |
| --- | --- |
| **Chemical data & cheminformatics** | [Compound retrieval](public_compound_data.ipynb) · [Data & similarity](molecular_data_similarity.ipynb) · [Tanimoto](Tanimoto_similarity.ipynb) · [Chemical space (t-SNE)](t-SNE_visualizing_chemical_space.ipynb) · [Chem Atlas](chem-atlas.ipynb) |
| **QSAR & machine learning** | [QSAR validation](qsar_model_validation.ipynb) · [Scaffold Safari](scaffold-safari.ipynb) · [Potency Oracle](potency-oracle.ipynb) · [Boost and Seek](boost-and-seek.ipynb) · [Fingerprint CNN](cnn_fingerprints_vs.ipynb) · [Image CNN](cnn_images_vs.ipynb) · [Bit vs Pixel](bit-vs-pixel.ipynb) · [SHAP Sleuth](shap-sleuth.ipynb) · [Graph Gang](graph-gang.ipynb) · [Active learning](active_learning.ipynb) |
| **Structure-based design** | [Structure prediction](structure_prediction.ipynb) · [AutoDock Vina](docking_autodock_vina.ipynb) · [Protein–ligand interactions](protein_ligand_interactions.ipynb) · [Pharmacophores](pharmacophore_modeling.ipynb) · [Dock and Tell](dock-and-tell.ipynb) · [Docking & simulation review](docking_simulation_review.ipynb) |
| **Molecular design & ADMET** | [Drug-likeness & ADMET](admet_druglikeness.ipynb) · [Molecular generation](molecular_generation.ipynb) · [Reaction informatics](reaction_informatics.ipynb) |
| **Molecular dynamics & free energy** | [GROMACS MD](MD-simulation-Gromacs.ipynb) · [Trajectory Tales](trajectory-tales.ipynb) · [Conformer Zoo](conformer-zoo.ipynb) · [Trajectory diagnostics](trajectory_diagnostics.ipynb) · [Free-energy methods](free_energy_methods.ipynb) |
| **ML fundamentals** | [NumPy & TensorFlow](numpy_tf.ipynb) · [TensorFlow neural network](NN_tf.ipynb) · [Keras neural network](NN_keras.ipynb) · [CIFAR-10 CNN](CNN.ipynb) · [ROC curves](plot_roc_curve_visualization_api.ipynb) |

## Getting started

Start with [Molecular data & similarity in Colab](https://colab.research.google.com/github/yboulaamane/cadd-labs/blob/main/molecular_data_similarity.ipynb), or open the repository's notebooks from Colab's GitHub tab.

For the lightweight demos locally (Python 3.12):

```bash
git clone https://github.com/yboulaamane/cadd-labs.git
cd cadd-labs
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-smoke.txt jupyterlab
jupyter lab
```

Research workflows may require prepared public or private inputs in `data/`, GPU tools, or specialized MD and docking environments. Some teaching demos use synthetic data.

Run `python tests/smoke_test.py` to validate the lightweight workflows.

<details>
<summary>Sources and credits</summary>

- [ChEMBL](https://www.ebi.ac.uk/chembl/) data uses [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
- PCA and t-SNE: adapted from Pat Walters' [visualizing chemical space notebook](https://github.com/PatWalters/workshop/blob/master/predictive_models/2_visualizing_chemical_space.ipynb).
- Docking: [AutoDock Vina](https://vina.scripps.edu/) and [Meeko](https://github.com/forlilab/Meeko). Interactions: [ProLIF](https://prolif.readthedocs.io/). ADMET: [ADMET-AI](https://github.com/swansonk14/admet_ai).
- GROMACS: Justin Lemkul's [lysozyme in water tutorial](http://www.mdtutorials.com/gmx/lysozyme/index.html).
- ROC: scikit-learn's [ROC Curve with Visualization API example](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_roc_curve_visualization_api.html) (BSD 3-Clause, copyright the scikit-learn developers).

</details>
