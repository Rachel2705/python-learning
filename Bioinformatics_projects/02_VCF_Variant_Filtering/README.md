# VCF Variant Filtering Tool

## 1. Project Overview

This project implements a simple Python-based VCF (Variant Call Format) filtering tool to identify genetic variants that satisfy predefined quality-control criteria.

The script reads a VCF file, extracts variant information, evaluates quality metrics, and generates two output files:

- A filtered VCF containing variants that pass all filtering criteria.
- A TSV summary report containing all processed variants and their filtering status.

This project demonstrates basic VCF parsing, Python scripting, variant quality filtering, and bioinformatics data handling.

## 2. Project Objectives

- Read and process VCF files using Python.
- Extract chromosome, position, reference allele, alternate allele, and quality information.
- Extract read depth (DP) from the INFO field.
- Apply multiple variant quality filters.
- Separate passing and filtered variants.
- Generate structured VCF and TSV output files.

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python 3 | Data processing and filtering |
| Linux / Ubuntu | Command-line environment |
| VCF | Variant input format |
| TSV | Summary report format |
| Git and GitHub | Version control and project hosting |

Python libraries used:
- `csv` – Generate the tab-separated summary report.
- `dict` and built-in file handling – Parse VCF records and INFO fields.

No external Python packages are required.

## 4. Project Directory Structure

```text
02_VCF_Variant_Filtering/
│
├── data/
│   └── sample_variants.vcf
│
├── scripts/
│   └── filter_variants.py
│
├── results/
│   ├── filtered_variants.vcf
│   └── variant_summary.tsv
│
└── README.md
```

## 5. Input Data

The input file is `sample_variants.vcf`.

It contains six illustrative variant records using the GRCh38 reference label.

The VCF fields processed include:

| Field | Description |
|---|---|
| CHROM | Chromosome |
| POS | Genomic position |
| REF | Reference allele |
| ALT | Alternate allele |
| QUAL | Variant quality score |
| FILTER | Variant filtering status |
| INFO | Additional variant information |
| DP | Read depth extracted from INFO |
| GT | Sample genotype |

The input data is synthetic and intended for learning and testing purposes.

## 6. Variant Filtering Criteria

Three quality-control conditions are applied.

| Parameter | Filtering condition | Description |
|---|---|---|
| FILTER | PASS | Variant must have a PASS filter status. |
| QUAL | ≥ 30 | Variant quality score must be at least 30. |
| DP | ≥ 10 | Read depth must be at least 10. |

A variant must satisfy all three conditions to be retained in the filtered VCF.

Variants failing one or more conditions are classified as FILTERED.

## 7. Workflow

1. Read the input VCF file.
2. Identify and preserve VCF metadata and column headers.
3. Parse variant records using tab delimiters.
4. Extract relevant variant information.
5. Convert numerical fields into appropriate data types.
6. Extract read depth from the INFO field.
7. Apply FILTER, QUAL, and DP criteria.
8. Record filtering reasons for rejected variants.
9. Generate the filtered VCF file.
10. Generate the variant summary TSV report.

## 8. Execution

Navigate to the project directory:

```bash
cd Bioinformatics_projects/02_VCF_Variant_Filtering
```

Execute the Python script:

```bash
python scripts/filter_variants.py
```

Expected terminal output:

```text
Variant filtering completed!
Passing variants: 3
Filtered variants: 3
Filtered VCF saved: ../results/filtered_variants.vcf
Summary report saved: ../results/variant_summary.tsv
```

## 9. Output Files

### A. filtered_variants.vcf

Contains:
- Original VCF metadata.
- Original column header.
- Only variants satisfying all three quality filters.

Three variants passed:

| Chromosome | Position | REF | ALT |
|---|---:|---|---|
| chr1 | 101 | A | G |
| chr5 | 520 | A | AT |
| chr7 | 700 | C | G |

### B. variant_summary.tsv

Contains all six processed variants, including:

- Chromosome
- Position
- Reference allele
- Alternate allele
- Quality score
- Read depth
- Filtering status
- Reason for filtering

Expected summary:

| Position | Status | Reason |
|---:|---|---|
| 101 | PASS | None |
| 205 | FILTERED | LOW_QUAL |
| 310 | FILTERED | FILTER_NOT_PASS |
| 450 | FILTERED | LOW_DEPTH |
| 520 | PASS | None |
| 700 | PASS | None |

## 10. Key Python Concepts Demonstrated

- File handling using `open()`.
- Reading files line by line using `for` loops.
- Identifying headers using `startswith()`.
- Parsing tab-delimited records using `split()`.
- Extracting numerical values using `int()` and `float()`.
- Working with Python lists and dictionaries.
- Extracting INFO field annotations.
- Applying conditional filtering using `if` and `else`.
- Writing output files using `writelines()` and `csv.writer()`.

## 11. Project Limitations

- Uses synthetic VCF data rather than real sequencing data.
- Applies illustrative fixed quality thresholds.
- Does not perform variant annotation or pathogenicity classification.
- Does not evaluate population allele frequency or ACMG/AMP evidence.
- Does not replace validated clinical variant-filtering workflows.
- Assumes the required DP field is available in the INFO column.

## 12. Future Improvements

Potential extensions include:

- Processing multiple VCF files.
- Supporting compressed VCF files.
- Adding configurable filtering thresholds.
- Handling missing and malformed VCF fields more robustly.
- Extracting allele frequency and other INFO annotations.
- Integrating tools such as `bcftools` and `cyvcf2`.
- Adding automated tests and validation against real VCF datasets.

## 13. Learning Outcomes

This project provides practical experience in:

- Understanding VCF structure.
- Parsing genomic variant records.
- Extracting sequencing quality metrics.
- Implementing rule-based variant filtering.
- Generating structured bioinformatics reports.
- Developing reproducible command-line Python workflows.

---

**Project Type:** Bioinformatics / Genomic Data Processing  
**Language:** Python  
**Input:** VCF  
**Outputs:** Filtered VCF and TSV summary report  
**Reference Genome Label:** GRCh38
