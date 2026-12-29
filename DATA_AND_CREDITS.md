# Data, dependencies and credits

## Data and reproducibility

- **MAO-B tutorials:** t-SNE, the two CNNs and pharmacophore screening use IC50 and Ki values from [ChEMBL2039](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL2039). Docking and interaction examples download [PDB 2V5Z](https://www.rcsb.org/structure/2V5Z); GROMACS uses [PDB 1AKI](https://www.rcsb.org/structure/1AKI). ChEMBL data is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
- **Public-data research workflows:** chem-atlas, scaffold-safari, potency-oracle, boost-and-seek, bit-vs-pixel and shap-sleuth require prepared tables from ChEMBL 37, [B3DB](https://github.com/theochem/B3DB), MoleculeNet (BBBP, BACE) and [COCONUT](https://coconut.naturalproducts.net/), retrieved on 15 December 2026. Each notebook documents its sources and label rules.
- **Private-data workflows:** graph-gang, conformer-zoo, trajectory-tales and dock-and-tell retain saved outputs. Rerunning them requires authorized project inputs, which are not included.
- **Teaching demonstrations:** several use small synthetic examples for method validation and instruction, not biological predictions or production simulations.

Local inputs and outputs belong in the git-ignored `data/` and `results/` directories. Use `python scripts/data_inventory.py` for a local-only checksum inventory. See [MIGRATION.md](MIGRATION.md) for what must be backed up separately.

## Dependencies

[requirements-smoke.txt](requirements-smoke.txt) supports the lightweight teaching workflows. The smoke suite validates 10 notebooks, executes nine offline defaults and checks the local-CSV QSAR fixture. It does not rerun historical public-data research, GPU models or private-data workflows.

[requirements.txt](requirements.txt) and the notebooks' setup cells list research dependencies. Use separate compatible environments for heavy MD, GPU and docking packages. For the GROMACS notebook, install GROMACS with `conda install -c conda-forge gromacs`. For protein–ligand MD of your own system, see [GMXFlow](https://github.com/yboulaamane/GMXFlow).

## Credits

- PCA and t-SNE: adapted from Pat Walters' [visualizing chemical space notebook](https://github.com/PatWalters/workshop/blob/master/predictive_models/2_visualizing_chemical_space.ipynb).
- Docking: [AutoDock Vina](https://vina.scripps.edu/) and [Meeko](https://github.com/forlilab/Meeko). Interactions: [ProLIF](https://prolif.readthedocs.io/). ADMET: [ADMET-AI](https://github.com/swansonk14/admet_ai).
- GROMACS: Justin Lemkul's [lysozyme in water tutorial](http://www.mdtutorials.com/gmx/lysozyme/index.html).
- ROC: scikit-learn's [ROC Curve with Visualization API example](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_roc_curve_visualization_api.html) (BSD 3-Clause, copyright the scikit-learn developers).
