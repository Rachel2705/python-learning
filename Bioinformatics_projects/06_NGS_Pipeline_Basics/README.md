# Project 06: NGS Pipeline Basics – FASTQ Quality Control

## Overview

A Python-based mini-pipeline for performing basic quality control
(QC) on FASTQ sequencing data.

The pipeline parses FASTQ records, calculates sequencing metrics,
validates input records, and generates a QC report in TSV format.

## Project Structure

```text
06_NGS_Pipeline_Basics/
├── data/
│   └── sample.fastq
├── scripts/
│   └── fastq_qc.py
├── results/
│   └── qc_report.tsv
└── README.md
