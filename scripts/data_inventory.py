"""Write a local inventory for data/results backup verification (no network)."""
from pathlib import Path
from hashlib import sha256
import argparse
import json

EXPECTED_PUBLIC_DATA = {
    "chem-atlas": ("nmda.csv", "bbbp.csv", "bace_norm.csv", "abaumannii.csv"),
    "scaffold-safari": ("tdo_class.csv","b3db.csv","ache.csv","nmda.csv","mao_select.csv","maob.csv"),
    "potency-oracle": ("abaumannii_pmic.csv","chembl_approved_drugs.csv"),
    "boost-and-seek": ("ido1.csv","tdo_pic50.csv","sirt2_training.csv","chembl_approved_drugs.csv","coconut.csv"),
    "bit-vs-pixel": ("lrrk2.csv","maob.csv","abaumannii.csv","coconut_screen_sample.csv"),
    "shap-sleuth": ("klebsiella.csv","b3db.csv"),
}

def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def inventory(root, destination):
    files=[]
    for area in ("data","results","curated_outputs","insilicobench_runs"):
        location=root/area
        if not location.is_dir():
            continue
        for path in sorted(location.rglob("*")):
            if path.is_file() and not path.is_symlink() and path.resolve()!=destination.resolve():
                files.append({"path":path.relative_to(root).as_posix(),"bytes":path.stat().st_size,"sha256":digest(path)})
    missing={book:[name for name in names if not (root/"data"/name).is_file()]
             for book,names in EXPECTED_PUBLIC_DATA.items()}
    content={"files":files,"missing_public_data":missing,
             "note":"This checks filenames/checksums only; it does not validate scientific completeness or copy anything. The four private-data research notebooks must be checked against their own input descriptions."}
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(content,indent=2)+"\n")
    return content

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    root=args.root.resolve()
    output=(args.output or root/"results"/"data_inventory.json").resolve()
    data=inventory(root,output)
    print(f"{len(data['files'])} files inventoried. Manifest: {output}")
    for notebook, missing in data["missing_public_data"].items():
        print(f"{notebook}: {', '.join(missing) if missing else 'listed public filenames present'}")
