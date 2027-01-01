from pathlib import Path

# Define project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define input and output files
INPUT_FILE = BASE_DIR / "data" / "sample.fastq"
OUTPUT_FILE = BASE_DIR / "results" / "trimmed.fastq"

# Illumina adapter sequence
ADAPTER = "AGATCGGAAGAGC"

def read_fastq(file_path):

    records = []

    with open(file_path, "r") as file:

        while True:

            header = file.readline().strip()

            if not header:
                break

            sequence = file.readline().strip()
            separator = file.readline().strip()
            quality = file.readline().strip()

            if not sequence or not separator or not quality:
                raise ValueError("Incomplete FASTQ record")

            if not header.startswith("@"):
                raise ValueError("Invalid FASTQ header")

            if not separator.startswith("+"):
                raise ValueError("Invalid FASTQ separator")

            if len(sequence) != len(quality):
                raise ValueError("Sequence and quality lengths do not match")

            records.append((header, sequence, quality))

    return records


def trim_adapters(records):

    trimmed_records = []
    trimmed_reads = 0
    removed_bases = 0

    for header, sequence, quality in records:

        adapter_position = sequence.find(ADAPTER)

        if adapter_position != -1:

            removed_bases += len(sequence) - adapter_position

            sequence = sequence[:adapter_position]
            quality = quality[:adapter_position]

            trimmed_reads += 1

        trimmed_records.append((header, sequence, quality))

    return trimmed_records, trimmed_reads, removed_bases

    with open(file_path, "r") as file:

        while True:

            header = file.readline().strip()

            if not header:
                break

            sequence = file.readline().strip()
            separator = file.readline().strip()
            quality = file.readline().strip()

            if not sequence or not separator or not quality:
                raise ValueError("Incomplete FASTQ record")

            if not header.startswith("@"):
                raise ValueError("Invalid FASTQ header")

            if not separator.startswith("+"):
                raise ValueError("Invalid FASTQ separator")

            if len(sequence) != len(quality):
                raise ValueError("Sequence and quality lengths do not match")

            records.append((header, sequence, quality))

    return records

def calculate_metrics(records):

    total_reads = len(records)
    total_bases = sum(len(sequence) for _, sequence, _ in records)

    average_length = total_bases / total_reads if total_reads else 0

    return total_reads, total_bases, average_length


def main():

    original_records = read_fastq(INPUT_FILE)

    trimmed_records, trimmed_reads, removed_bases = trim_adapters(original_records)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w") as output:

        for header, sequence, quality in trimmed_records:

            output.write(f"{header}\n")
            output.write(f"{sequence}\n")
            output.write("+\n")
            output.write(f"{quality}\n")

    before = calculate_metrics(original_records)
    after = calculate_metrics(trimmed_records)

    print("\nFASTQ Adapter Trimming Report")
    print("-----------------------------")
    print("Reads before trimming:", before[0])
    print("Reads after trimming:", after[0])
    print("Reads trimmed:", trimmed_reads)
    print("Bases before trimming:", before[1])
    print("Bases after trimming:", after[1])
    print("Bases removed:", removed_bases)
    print("Average read length before:", round(before[2], 2))
    print("Average read length after:", round(after[2], 2))
    print("\nTrimmed FASTQ saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
