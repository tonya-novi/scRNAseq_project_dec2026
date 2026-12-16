#!/usr/bin/env python3
"""Download the six public GEO files used in RNAseq.ipynb."""

from pathlib import Path
from urllib.request import urlretrieve

BASE = "https://ftp.ncbi.nlm.nih.gov/geo/samples"
FILES = {
    "GSM4186972": [
        "GSM4186972_HTAPP-735-SMP-3841_fresh_channel2_raw_gene_bc_matrices_h5.h5.gz",
        "GSM4186972_metadata_HTAPP-735-SMP-3841_fresh_channel2.csv.gz",
    ],
    "GSM4186973": [
        "GSM4186973_HTAPP-285-SMP-751_fresh_channel1_raw_gene_bc_matrices_h5.h5.gz",
        "GSM4186973_metadata_HTAPP-285-SMP-751_fresh_channel1.csv.gz",
    ],
    "GSM4186974": [
        "GSM4186974_HTAPP-963-SMP-4741_fresh_channel1_raw_gene_bc_matrices_h5.h5.gz",
        "GSM4186974_metadata_HTAPP-963-SMP-4741_fresh_channel1.csv.gz",
    ],
}

out_dir = Path("data/raw")
out_dir.mkdir(parents=True, exist_ok=True)

for gsm, names in FILES.items():
    group = gsm[:-3] + "nnn"
    for name in names:
        url = f"{BASE}/{group}/{gsm}/suppl/{name}"
        destination = out_dir / name
        if destination.exists():
            print(f"Already downloaded: {destination}")
            continue
        print(f"Downloading {name} ...")
        urlretrieve(url, destination)

print("Download complete. Files are in data/raw/")
