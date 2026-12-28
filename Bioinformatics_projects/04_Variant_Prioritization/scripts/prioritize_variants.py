import csv
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define input and output files
input_file = BASE_DIR / "data" / "annotated_variants.tsv"
output_file = BASE_DIR / "results" / "prioritized_variants.tsv"

# Define consequence-based priority rules
priority_rules = {
    "frameshift_variant": "HIGH",
    "stop_gained": "HIGH",
    "missense_variant": "MODERATE",
    "synonymous_variant": "LOW"
}

# Read and validate annotated variants
prioritized_variants = []

required_columns = [
    "CHROM", "POS", "REF", "ALT",
    "GENE", "CONSEQUENCE"
]

with open(input_file, "r") as file:

    reader = csv.DictReader(file, delimiter="\t")

    # Check required columns
    if not reader.fieldnames:
        raise ValueError("Input file is empty or missing a header")

    missing_columns = [
        column for column in required_columns
        if column not in reader.fieldnames
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    for row in reader:

        # Check for missing consequence
        consequence = row["CONSEQUENCE"].strip()

        if not consequence:
            print(f"Warning: Missing consequence at {row['CHROM']}:{row['POS']}")
            priority = "UNKNOWN"
        else:
            priority = priority_rules.get(consequence, "UNKNOWN")

        row["PRIORITY"] = priority

        prioritized_variants.append(row)

# Define priority ranking
priority_order = {
    "HIGH": 1,
    "MODERATE": 2,
    "LOW": 3,
    "UNKNOWN": 4
}

# Sort variants by priority
prioritized_variants.sort(
    key=lambda row: priority_order[row["PRIORITY"]]
)
# Write prioritized variants
with open(output_file, "w", newline="") as file:

    fieldnames = [
        "CHROM", "POS", "REF", "ALT",
        "GENE", "CONSEQUENCE", "PRIORITY"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames,
        delimiter="\t"
    )

    writer.writeheader()
    writer.writerows(prioritized_variants)
# Generate priority summary
summary_file = BASE_DIR / "results" / "priority_summary.tsv"

priority_counts = {
    "HIGH": 0,
    "MODERATE": 0,
    "LOW": 0,
    "UNKNOWN": 0
}

# Count variants in each priority category
for row in prioritized_variants:
    priority = row["PRIORITY"]
    priority_counts[priority] += 1

# Write summary report
with open(summary_file, "w", newline="") as file:

    writer = csv.writer(file, delimiter="\t")

    writer.writerow(["PRIORITY", "VARIANT_COUNT"])

    for priority, count in priority_counts.items():
        writer.writerow([priority, count])

print("Variant prioritization completed!")
print("Total variants:", len(prioritized_variants))
print("Output saved:", output_file)

# Generate priority summary
summary_file = BASE_DIR / "results" / "priority_summary.tsv"

priority_counts = {
    "HIGH": 0,
    "MODERATE": 0,
    "LOW": 0,
    "UNKNOWN": 0
}

# Count variants in each priority category
for row in prioritized_variants:
    priority = row["PRIORITY"]
    priority_counts[priority] += 1

# Write summary report
with open(summary_file, "w", newline="") as file:

    writer = csv.writer(file, delimiter="\t")

    writer.writerow(["PRIORITY", "VARIANT_COUNT"])

    for priority, count in priority_counts.items():
        writer.writerow([priority, count])
