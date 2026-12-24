import csv
from pathlib import Path

# Find the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output file paths
input_file = BASE_DIR / "data" / "sample_variants.vcf"
output_vcf = BASE_DIR / "results" / "filtered_variants.vcf"
output_report = BASE_DIR / "results" / "variant_summary.tsv"

# Store VCF headers and variant results
headers = []
results = []
passing_variants = []

# Read the VCF file
with open(input_file, "r") as file:

    for line in file:

        # Preserve VCF header lines
        if line.startswith("#"):
            headers.append(line)
            continue

        # Separate columns using tabs
        fields = line.strip().split("\t")

        chrom = fields[0]
        pos = fields[1]
        ref = fields[3]
        alt = fields[4]
        qual = float(fields[5])
        filter_status = fields[6]

        # Extract read depth from INFO
        info = dict(
            item.split("=", 1)
            for item in fields[7].split(";")
            if "=" in item
        )

        dp = int(info.get("DP", "0"))

        # Apply quality filters
        reasons = []

        if filter_status != "PASS":
            reasons.append("FILTER_NOT_PASS")

        if qual < 30:
            reasons.append("LOW_QUAL")

        if dp < 10:
            reasons.append("LOW_DEPTH")

        # Determine final status
        if not reasons:
            status = "PASS"
            passing_variants.append(line)
        else:
            status = "FILTERED"

        results.append([
            chrom, pos, ref, alt, qual, dp,
            status, ";".join(reasons) if reasons else "None"
        ])

# Write filtered VCF
with open(output_vcf, "w") as file:
    file.writelines(headers)
    file.writelines(passing_variants)

# Write variant summary report
with open(output_report, "w", newline="") as file:

    writer = csv.writer(file, delimiter="\t")

    writer.writerow([
        "CHROM", "POS", "REF", "ALT",
        "QUAL", "DP", "STATUS", "REASON"
    ])

    writer.writerows(results)

print("Variant filtering completed!")
print("Passing variants:", len(passing_variants))
print("Filtered variants:", len(results) - len(passing_variants))
print("Filtered VCF saved:", output_vcf)
print("Summary report saved:", output_report)
