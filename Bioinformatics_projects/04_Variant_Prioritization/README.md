# Project 4: Variant Prioritization Mini-Pipeline

## Overview
A Python-based mini-pipeline that prioritizes annotated genetic variants according to their predicted functional consequences.

The project demonstrates how Python can be used to process genomic annotation data and assign preliminary priority levels.

## Objectives
- Read annotated variants from a TSV file.
- Assign priority levels based on variant consequences.
- Generate a prioritized variant report.
- Practice Python dictionaries, file handling and data transformation.

## Technologies Used
- Python 3
- Linux
- CSV module
- pathlib

## Project Structure

```text
04_Variant_Prioritization/
├── data/
│   └── annotated_variants.tsv
├── scripts/
│   └── prioritize_variants.py
├── results/
│   └── prioritized_variants.tsv
└── README.md
```

## Input Data

The input file contains:
- CHROM: Chromosome
- POS: Genomic position
- REF: Reference allele
- ALT: Alternate allele
- GENE: Associated gene
- CONSEQUENCE: Predicted functional consequence

## Prioritization Rules

| Variant consequence | Priority |
|---|---|
| frameshift_variant | HIGH |
| stop_gained | HIGH |
| missense_variant | MODERATE |
| synonymous_variant | LOW |
| Other consequences | UNKNOWN |

## Workflow

## Workflow

1. Read annotated variants from the input TSV file.
2. Validate required input columns.
3. Check for missing consequence annotations.
4. Assign priority levels using a Python dictionary.
5. Sort variants by priority (HIGH, MODERATE, LOW, UNKNOWN).
6. Generate a prioritized variant report.
7. Count variants in each priority category.
8. Generate a priority summary report.

## Output Files

**1. prioritized_variants.tsv**

Contains the original variant annotations, an additional PRIORITY column, and variants sorted by priority.

**2. priority_summary.tsv**

Contains the total number of variants assigned to each priority category.

Example:

| Priority | Variant count |
|---|---:|
| HIGH | 3 |
| MODERATE | 1 |
| LOW | 1 |
| UNKNOWN | 0 |

## Additional Features

- Priority-based sorting using Python's `sort()` and `lambda`.
- Variant counting using dictionaries.
- Input validation for required columns.
- Handling of missing consequence annotations.
- UNKNOWN classification for unrecognized consequences.

## Execution

Run the following command from the repository root:

```bash
python
