import os
import csv

def analyze_fastq(filepath):

    total_reads = 0
    total_bases = 0
    gc_count = 0
    quality_sum = 0
    quality_bases = 0

    with open(filepath, "r") as file:

        while True:

            header = file.readline().strip()

            if not header:
                break

            sequence = file.readline().strip()
            separator = file.readline().strip()
            quality = file.readline().strip()

            if not header.startswith("@"):
                raise ValueError("Invalid FASTQ header")

            if not separator.startswith("+"):
                raise ValueError("Invalid FASTQ separator")

            if len(sequence) != len(quality):
                raise ValueError("Sequence and quality lengths differ")

            total_reads += 1
            total_bases += len(sequence)

            gc_count += sequence.upper().count("G")
            gc_count += sequence.upper().count("C")

            for character in quality:
                quality_sum += ord(character) - 33
                quality_bases += 1

    average_length = total_bases / total_reads if total_reads else 0
    gc_percentage = (gc_count / total_bases) * 100 if total_bases else 0
    average_quality = quality_sum / quality_bases if quality_bases else 0

    return {
        "sample": os.path.basename(filepath),
        "total_reads": total_reads,
        "total_bases": total_bases,
        "average_read_length": round(average_length, 2),
        "GC_percentage": round(gc_percentage, 2),
        "average_phred_quality": round(average_quality, 2)
    }


data_directory = "../data"
results = []

for filename in os.listdir(data_directory):

    if filename.endswith(".fastq"):

        filepath = os.path.join(data_directory, filename)

        result = analyze_fastq(filepath)
        results.append(result)

output_file = "../results/qc_report.tsv"

with open(output_file, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys(),
        delimiter="\t"
    )

    writer.writeheader()
    writer.writerows(results)

print("FASTQ QC analysis completed!")
print(f"Report saved to: {output_file}")
