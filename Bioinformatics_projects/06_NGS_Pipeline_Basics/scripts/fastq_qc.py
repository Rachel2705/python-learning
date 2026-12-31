from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
FASTQ_FILE = BASE_DIR / "data" / "sample.fastq"

# Initialize counters
total_reads = 0
total_bases = 0
gc_bases = 0
total_quality = 0
total_quality_chars = 0

# Read FASTQ file
with open(FASTQ_FILE, "r") as file:

    while True:
        header = file.readline()

        if not header:
            break

        sequence = file.readline()
        separator = file.readline()
        quality = file.readline()

        # Check for incomplete records
        if not sequence or not separator or not quality:
            raise ValueError("Incomplete FASTQ record detected")

        header = header.strip()
        sequence = sequence.strip()
        separator = separator.strip()
        quality = quality.strip()

        # Validate FASTQ structure
        if not header.startswith("@"):
            raise ValueError("Invalid FASTQ header")

        if not separator.startswith("+"):
            raise ValueError("Invalid FASTQ separator")

        if len(sequence) != len(quality):
            raise ValueError("Sequence and quality lengths differ")

        # Validate nucleotide characters
        valid_bases = set("ATGCN")

        if not set(sequence.upper()).issubset(valid_bases):
            raise ValueError("Invalid nucleotide character detected")

        # Validate quality characters (Phred+33)
        if any(not 33 <= ord(char) <= 126 for char in quality):
            raise ValueError("Invalid quality character detected")

        # Calculate metrics
        total_reads += 1
        total_bases += len(sequence)

        gc_bases += sequence.upper().count("G")
        gc_bases += sequence.upper().count("C")

        for char in quality:
            total_quality += ord(char) - 33
            total_quality_chars += 1

# Calculate final statistics
if total_reads == 0 or total_bases == 0 or total_quality_chars == 0:
    raise ValueError("FASTQ file contains no valid reads")

average_read_length = total_bases / total_reads
gc_content = (gc_bases / total_bases) * 100
average_quality = total_quality / total_quality_chars

# Print report
print("FASTQ QC Report")
print("----------------")
print("Total reads:", total_reads)
print("Total bases:", total_bases)
print("Average read length:", average_read_length)
print("GC content:", round(gc_content, 2), "%")
print("Average Phred quality:", average_quality)

# Save results
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = RESULTS_DIR / "qc_report.tsv"

with open(OUTPUT_FILE, "w") as output:
    output.write("Metric\tValue\n")
    output.write(f"Total_Reads\t{total_reads}\n")
    output.write(f"Total_Bases\t{total_bases}\n")
    output.write(f"Average_Read_Length\t{average_read_length:.2f}\n")
    output.write(f"GC_Content\t{gc_content:.2f}\n")
    output.write(f"Average_Phred_Quality\t{average_quality:.2f}\n")

print("\nQC report saved to:", OUTPUT_FILE)
