# Mini FASTQ Quality Control Pipeline

## Project Overview
A Python-based bioinformatics project that performs basic quality
control analysis on FASTQ sequencing files.

## Objectives
- Parse FASTQ sequencing records.
- Calculate total sequencing reads and bases.
- Calculate average read length.
- Calculate GC content percentage.
- Calculate average Phred quality score.
- Export results into a TSV report.

## Tools and Technologies
- Python 3
- Linux (Ubuntu/WSL)
- FASTQ format
- Git and GitHub

## Project Structure
- data/: Input FASTQ files
- scripts/: Python QC script
- results/: Generated QC report

## Execution

Navigate to the scripts directory:

    cd scripts

Run the pipeline:

    python fastq_qc.py

## Output
The pipeline generates results/qc_report.tsv containing
sample-level sequencing QC metrics.

## Quality Score Encoding
The script assumes Phred+33 encoding.

## Limitations
This is an educational implementation. It performs basic
four-line FASTQ parsing and limited validation. It is not
a replacement for FastQC or a validated clinical QC pipeline.

## Future Improvements
- More robust FASTQ validation
- Per-base quality analysis
- Read quality distribution
- Adapter contamination assessment
- Integration with FastQC and MultiQC
