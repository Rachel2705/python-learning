
import csv
from pathlib import Path

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define input and output files
vcf_file = BASE_DIR / "data" / "sample_variants.vcf"
annotation_file = BASE_DIR / "data" / "gene_annotations.tsv"
output_file = BASE_DIR / "results" / "annotated_variants.tsv"

# Store gene annotations
annotations = {}

with open(annotation_file, "r") as file:
    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:
        key = (
            row["CHROM"],
            row["POS"],
            row["REF"],
            row["ALT"]
        )

        annotations[key] = (
            row["GENE"],
            row["CONSEQUENCE"]
        )

# Annotate VCF variants
results = []

with open(vcf_file, "r") as file:

    for line in file:

        if line.startswith("#"):
            continue

        fields = line.strip().split("\t")

        chrom = fields[0]
        pos = fields[1]
        ref = fields[3]
        alt = fields[4]
        qual = fields[5]
        filter_status = fields[6]

        key = (chrom, pos, ref, alt)

        gene, consequence = annotations.get(
            key,
            ("Not_annotated", "Not_annotated")
        )

        results.append([
            chrom, pos, ref, alt,
            qual, filter_status,
            gene, consequence
        ])

# Write annotated output
with open(output_file, "w", newline="") as file:

    writer = csv.writer(file, delimiter="\t")

    writer.writerow([
        "CHROM", "POS", "REF", "ALT",
        "QUAL", "FILTER", "GENE", "CONSEQUENCE"
    ])

    writer.writerows(results)

print("Variant annotation completed!")
print("Total variants:", len(results))
print("Annotated variants:", sum(
    row[6] != "Not_annotated" for row in results
))
print("Output saved:", output_file)
