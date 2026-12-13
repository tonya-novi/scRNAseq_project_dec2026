# scRNA-seq loading and quality control

`RNAseq.ipynb` implements the first two project stages for GSM4186972,
GSM4186973, and GSM4186974: reproducible loading of raw 10x matrices and
per-sample quality control. The six GEO source files are kept in `data/raw/`.
If they are not present locally, the notebook downloads them from this
repository and verifies their SHA-256 checksums.

Run the notebook from the repository root. It creates one AnnData object with
sample and sequencing-channel batch fields, unique gene names, and sample-
prefixed cell barcodes. The QC section plots barcode-rank curves and
per-sample distributions of UMIs, genes, and mitochondrial fraction, reports
barcodes removed at each step, and saves the filtered raw-count object to
`results/adata_qc.h5ad`.

The empty-droplet cutoff is an explicit 500-UMI heuristic, not EmptyDrops.
Review the per-sample plots and adjust the thresholds in the notebook if the
distributions indicate a different cutoff.
