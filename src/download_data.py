"""Download FreshRetailNet-50K from Hugging Face and save each split as parquet.

Source: https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K
(see DATA_REGISTER.md). Files go to data/raw/, which is gitignored.

Run from the repo root:
    python src/download_data.py
"""

from pathlib import Path

import pyarrow.parquet as pq
from datasets import load_dataset

# --- Settings ---------------------------------------------------------------
# WHAT: the Hugging Face dataset ID and the folder where raw files are saved.
# WHY: one place to change them; the folder is relative to the repo root so the
#      script works the same on any machine.
DATASET_ID = "Dingdong-Inc/FreshRetailNet-50K"
REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "raw"

# WHAT: the splits published on the dataset card.
# WHY: we save each one to its own file so the notebook can load them separately.
SPLITS = ["train", "eval"]


def main():
    # WHAT: make sure data/raw/ exists.
    # WHY: a fresh clone only has the .gitkeep placeholder, but be safe.
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    # WHAT: work out which split files are missing.
    # WHY: the download is large, so skip it entirely if both files are already there.
    paths = {split: RAW_DIR / f"{split}.parquet" for split in SPLITS}
    missing = [split for split, path in paths.items() if not path.exists()]

    if not missing:
        print("All split files already exist, skipping download:")
    else:
        # WHAT: download the dataset (all splits) from Hugging Face.
        # WHY: load_dataset returns a dict of splits; Hugging Face caches the
        #      download, so a rerun after a crash does not fetch it again.
        print(f"Downloading {DATASET_ID} ...")
        dataset = load_dataset(DATASET_ID)
        print(f"Splits on Hugging Face: {list(dataset.keys())}")

        # WHAT: save each missing split as a parquet file.
        # WHY: parquet keeps column types and loads fast with pandas or duckdb.
        for split in missing:
            dataset[split].to_parquet(str(paths[split]))
            print(f"Saved {split} -> {paths[split]}")

    # --- Sanity check -------------------------------------------------------
    # WHAT: print row count and file size for each saved file.
    # WHY: confirms the files are there and not empty. Expected (dataset card):
    #      about 4.5M rows in train and 350K in eval.
    for split, path in paths.items():
        n_rows = pq.ParquetFile(path).metadata.num_rows
        size_mb = path.stat().st_size / 1e6
        print(f"  {split:5s}: {n_rows:>10,} rows, {size_mb:,.1f} MB  ({path.name})")


if __name__ == "__main__":
    main()
