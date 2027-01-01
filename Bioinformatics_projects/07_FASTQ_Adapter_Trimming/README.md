# Project 07: FASTQ Adapter Trimming Pipeline

## Overview
A Python-based bioinformatics mini-pipeline that detects and removes adapter sequences from FASTQ sequencing reads. It performs basic FASTQ validation, adapter trimming, and before-and-after quality metrics reporting.

## Objectives
- Understand sequencing adapter contamination.
- Parse and validate FASTQ files.
- Detect adapter sequences in DNA reads.
- Remove adapter sequences and corresponding quality scores.
- Generate trimming statistics.

## Project Structure

```text
07_FASTQ_Adapter_Trimming/
├── data/
│   └── sample.fastq
├── scripts/
│   └── adapter_trimming.py
├── results/
│   └── trimmed.fastq
└── README.md
```

## Adapter Sequence

`AGATCGGAAGAGC`

An illustrative Illumina adapter sequence used for this educational project.

## Workflow

1. Read FASTQ records.
2. Validate FASTQ structure and sequence-quality length consistency.
3. Search for the adapter using Python's `find()` method.
4. Remove the adapter and downstream sequence.
5. Trim corresponding quality characters.
6. Generate before-and-after QC metrics.
7. Write the trimmed FASTQ output.

## Results

| Metric | Before | After |
|---|---:|---:|
| Total reads | 5 | 5 |
| Total bases | 127 | 88 |
| Average read length | 25.4 | 17.6 |

- Reads trimmed: 3
- Bases removed: 39
- Adapter removal verified: Yes
- FASTQ sequence-quality validation: Passed

## Technologies
- Python 3
- Linux / Ubuntu
- FASTQ
- pathlib
- Python string operations

## Execution

```bash
python3 scripts/adapter_trimming.py
```

Run from the project directory's parent, using the full relative path if needed.

## Concepts Learned
- FASTQ parsing
- Sequencing adapter contamination
- Adapter detection and trimming
- Phred quality-score correspondence
- NGS preprocessing
- QC metrics

## Limitations
This implementation uses exact adapter matching. It does not support partial matching, mismatches, quality-based trimming, paired-end coordination, or minimum-length filtering.

Production tools such as Cutadapt and fastp provide more advanced trimming capabilities.

## Project Type
Educational bioinformatics pipeline developed for hands-on learning and portfolio development.
