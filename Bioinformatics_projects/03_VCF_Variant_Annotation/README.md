# Project 3: VCF Variant Annotation Mini-Pipeline

## 1. Project Overview

This project demonstrates a basic genomic variant annotation workflow using Python.

The pipeline reads variant information from a VCF file and matches each variant against a separate gene annotation dataset using chromosome, position, reference allele and alternate allele.

The final output is an annotated TSV file containing gene names and predicted variant consequences.

**Note:** All input data and annotations are synthetic and created for educational purposes.

## 2. Objectives

- Read and parse VCF files.
- Understand genomic variant coordinates and alleles.
- Read tab-separated annotation datasets.
- Match variants using chromosome, position, REF and ALT.
- Use Python dictionaries for annotation lookup.
- Generate an annotated TSV report.

## 3. Technologies Used

- Python 3
- Linux / WSL
- CSV module
- pathlib
- Git and GitHub

## 4. Project Structure

```text
03_VCF_Variant_Annotation/
├── data/
│   ├── sample_variants.vcf
│   └── gene_annotations.tsv
├── scripts/
│   └── annotate_variants.py
├── results/
│   └── annotated_variants.tsv
└── README.md
```

## 5. Input Files

### sample_variants.vcf

Contains five synthetic genomic variants with chromosome, position, reference allele, alternate allele, quality score and filter status.

### gene_annotations.tsv

Contains corresponding synthetic annotation records with gene names and variant consequences.

## 6. Annotation Methodology

The Python script performs the following steps:

1. Loads the annotation TSV file using `csv.DictReader`.
2. Creates a dictionary using a four-field variant key:
   - CHROM
   - POS
   - REF
   - ALT
3. Reads the input VCF file line by line.
4. Skips VCF header lines.
5. Extracts variant information.
6. Matches each variant against the annotation dictionary.
7. Assigns the gene name and consequence.
8. Writes the annotated results to a TSV file.

## 7. Matching Logic

The variant matching key is:

```python
key = (chrom, pos, ref, alt)
```

Example:

```python
("chr1", "101", "A", "G")
```

This key is used to retrieve the corresponding gene annotation from the Python dictionary.

## 8. Execution

Run the following command from the project directory:

```bash
python scripts/annotate_variants.py
```

## 9. Output

The pipeline generates:

`results/annotated_variants.tsv`

The output contains:

- CHROM
- POS
- REF
- ALT
- QUAL
- FILTER
- GENE
- CONSEQUENCE

### Expected Results

| Gene | Consequence |
|---|---|
| BRCA1 | missense_variant |
| TP53 | synonymous_variant |
| EGFR | missense_variant |
| APC | stop_gained |
| CFTR | frameshift_variant |

**Execution summary:**
- Total variants: 5
- Annotated variants: 5
- Unannotated variants: 0

## 10. Python Concepts Learned

- File handling using `open()`
- Reading files line by line
- `csv.DictReader()`
- Python dictionaries
- Tuples as dictionary keys
- Conditional statements
- List operations
- Writing TSV files
- Path handling using `pathlib`

## 11. Limitations

This is an educational annotation exercise using a manually created synthetic annotation table.

It does not perform:
- Reference genome alignment
- Transcript-aware consequence prediction
- Clinical variant interpretation
- Pathogenicity classification
- Population frequency annotation

Real-world variant annotation tools include Ensembl VEP and SnpEff.

## 12. Future Improvements

- Integrate Ensembl VEP or SnpEff.
- Add transcript and protein-level annotations.
- Handle unmatched variants.
- Add input validation and error handling.
- Process larger multi-sample VCF files.

## 13. Learning Outcome

This project demonstrates the basic principles of genomic variant annotation, structured data integration, Python dictionary lookups and reproducible bioinformatics scripting.
