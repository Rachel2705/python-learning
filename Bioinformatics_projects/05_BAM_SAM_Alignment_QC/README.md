# BAM/SAM Alignment Quality Control Pipeline

## Project Overview

A Python-based mini-pipeline for calculating alignment quality control (QC) metrics from a SAM (Sequence Alignment/Map) file.

The pipeline processes alignment records, identifies mapped and unmapped reads, detects duplicate reads, evaluates mapping quality (MAPQ), and generates a tab-separated QC report.

## Project Structure

```text
05_BAM_SAM_Alignment_QC/
├── data/
│   └── sample.sam
├── scripts/
│   └── alignment_qc.py
├── results/
│   └── alignment_qc.tsv
└── README.md
```

## QC Metrics

| Metric | Description |
|---|---|
| Total Reads | Total alignment records |
| Mapped Reads | Reads successfully mapped |
| Unmapped Reads | Reads not mapped to the reference |
| Duplicate Reads | Reads flagged as duplicates |
| Mapping Percentage | Percentage of mapped reads |
| Average MAPQ | Average mapping quality of mapped reads |
| MAPQ 0 Reads | Mapped reads with MAPQ 0 |
| MAPQ 60 Reads | Mapped reads with MAPQ 60 |

## Technical Concepts

- SAM file structure and mandatory alignment fields
- SAM FLAG bitwise operations (`0x4`, `0x400`)
- Mapping Quality (MAPQ)
- Python file handling and validation
- CSV/TSV report generation
- Path management using `pathlib`

## Execution

Run the pipeline from the repository root:

```bash
python Bioinformatics_projects/05_BAM_SAM_Alignment_QC/scripts/alignment_qc.py
```

## Output

The pipeline generates:

`results/alignment_qc.tsv`

The report contains alignment statistics and mapping quality metrics.

## Validation

The script includes checks for:
- Missing input files
- Malformed SAM records
- Negative FLAG values
- Empty SAM files

## Limitations

- Uses a small synthetic SAM dataset.
- Does not directly process binary BAM files.
- Does not replace production-grade tools such as SAMtools or Pysam.
- MAPQ interpretation depends on the aligner.

## Future Improvements

- Add direct BAM processing using Pysam.
- Calculate insert-size statistics.
- Evaluate properly paired reads.
- Generate more comprehensive alignment QC reports.
