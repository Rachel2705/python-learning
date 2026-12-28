import csv
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

input_file = BASE_DIR / "data" / "sample.sam"
output_file = BASE_DIR / "results" / "alignment_qc.tsv"

# Validate input file
if not input_file.exists():
    raise FileNotFoundError(f"SAM file not found: {input_file}")

# Initialize counters
total_reads = 0
mapped_reads = 0
unmapped_reads = 0
duplicate_reads = 0
total_mapq = 0
mapq_zero_reads = 0
mapq_60_reads = 0

# Read SAM file
with open(input_file, "r") as file:

    for line in file:

        # Skip SAM header lines
        if line.startswith("@"):
            continue

        fields = line.strip().split("\t")

        # Validate SAM record
        if len(fields) != 11:
            raise ValueError(f"Invalid SAM record: {line.strip()}")

        flag = int(fields[1])

        if flag < 0:
            raise ValueError(f"Invalid negative FLAG: {flag}")


        total_reads += 1

        # Check unmapped flag (bit 0x4)
        if flag & 4:
            unmapped_reads += 1

        else:
            mapped_reads += 1

            mapq = int(fields[4])
            total_mapq += mapq

            if mapq == 0:
                mapq_zero_reads += 1

            if mapq == 60:
                mapq_60_reads += 1

        # Check duplicate flag (bit 0x400)
        if flag & 1024:
            duplicate_reads += 1

# Validate that SAM file contains reads
if total_reads == 0:
    raise ValueError("SAM file contains no alignment records")
average_mapq = total_mapq / mapped_reads if mapped_reads > 0 else 0

# Calculate mapping percentage
mapping_percentage = (mapped_reads / total_reads) * 100

# Write QC report
with open(output_file, "w", newline="") as file:

    writer = csv.writer(file, delimiter="\t")

    writer.writerow(["METRIC", "VALUE"])
    writer.writerow(["Total_Reads", total_reads])
    writer.writerow(["Mapped_Reads", mapped_reads])
    writer.writerow(["Unmapped_Reads", unmapped_reads])
    writer.writerow(["Duplicate_Reads", duplicate_reads])
    writer.writerow(["Mapping_Percentage", round(mapping_percentage, 2)])
    writer.writerow(["Average_MAPQ", round(average_mapq, 2)])
    writer.writerow(["Mapped_MAPQ_0_Reads", mapq_zero_reads])
    writer.writerow(["Mapped_MAPQ_60_Reads", mapq_60_reads])

print("Alignment QC completed!")
print(f"Total reads: {total_reads}")
print(f"Mapped reads: {mapped_reads}")
print(f"Unmapped reads: {unmapped_reads}")
print(f"Duplicate reads: {duplicate_reads}")
print(f"Mapping percentage: {mapping_percentage:.2f}%")
print(f"Average MAPQ: {average_mapq:.2f}")
print(f"Mapped reads with MAPQ 0: {mapq_zero_reads}")
print(f"Mapped reads with MAPQ 60: {mapq_60_reads}")
