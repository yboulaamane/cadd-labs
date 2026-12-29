"""Run offline teaching notebook code cells in isolated working directories.

Heavy GPU/external-data notebooks are intentionally excluded: see README and
MIGRATION.md for their data and runtime contracts.
"""
import argparse
import os
from pathlib import Path
import tempfile
import nbformat

os.environ.setdefault("MPLBACKEND", "Agg")
ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    "structure_prediction.ipynb", "molecular_generation.ipynb", "public_compound_data.ipynb",
    "reaction_informatics.ipynb", "active_learning.ipynb",
    "free_energy_methods.ipynb", "trajectory_diagnostics.ipynb",
    "molecular_data_similarity.ipynb", "docking_simulation_review.ipynb",
)
ARCHIVED = ("qsar_model_validation.ipynb", "insilicobench.ipynb")


def compile_notebook(path):
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    for i, cell in enumerate(notebook.cells):
        if cell.cell_type == "code":
            compile(cell.source, f"{path.name}:cell:{i+1}", "exec")
    return notebook


def run_notebook(path, *, local_qsar=False):
    notebook = compile_notebook(path)
    namespace = {"__name__": "__main__"}
    previous = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="cadd-labs-test-") as directory:
        try:
            os.chdir(directory)
            if local_qsar:
                # A non-scientific fixture spanning >=5 scaffolds; never used as a model result.
                import csv
                from rdkit import Chem
                from rdkit.Chem import Descriptors
                smiles = ["c1ccccc1", "Cc1ccccc1", "Oc1ccccc1", "c1ccncc1", "Cc1ccncc1",
                          "C1CCCCC1", "CC1CCCCC1", "c1ccoc1", "Cc1ccoc1", "c1ccsc1",
                          "Cc1ccsc1", "CCC", "CCO", "CCN", "c1ccc2ccccc2c1"]
                with open("fixture.csv", "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["smiles", "target"])
                    writer.writerows((v, Descriptors.MolLogP(Chem.MolFromSmiles(v))) for v in smiles)
            for i, cell in enumerate(notebook.cells):
                if cell.cell_type == "code":
                    source = cell.source
                    if local_qsar:
                        source = source.replace('CSV_PATH = ""', 'CSV_PATH = "fixture.csv"')
                    exec(compile(source, f"{path.name}:cell:{i+1}", "exec"), namespace)
            if not any(Path(directory).rglob("*.csv")):
                raise RuntimeError(f"No CSV result written by {path.name}")
            if not any(Path(directory).rglob("*.png")):
                raise RuntimeError(f"No PNG result written by {path.name}")
        finally:
            os.chdir(previous)
    print(f"PASS {path.name}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compile-only", action="store_true")
    args = parser.parse_args()
    for name in (*NOTEBOOKS, *ARCHIVED):
        compile_notebook(ROOT / name)
        print(f"VALID {name}", flush=True)
    if not args.compile_only:
        for name in NOTEBOOKS:
            run_notebook(ROOT / name)

        run_notebook(ROOT / "qsar_model_validation.ipynb", local_qsar=True)
