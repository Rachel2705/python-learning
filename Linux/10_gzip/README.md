# Linux GZIP Command

## What is GZIP?
GZIP (GNU zip) is a Linux utility used to compress individual files and reduce storage space. Compressed files usually have the .gz extension.

## Commands Practised

1. gzip file - Compresses a file and removes the original by default.
2. gzip -k file - Compresses a file while keeping the original.
3. gunzip file.gz - Decompresses a GZIP file.
4. gzip -d file.gz - Another method to decompress a GZIP file.
5. zcat file.gz - Displays compressed file contents without extracting.
6. gzip -t file.gz - Checks the integrity of a compressed file.
7. ls -lh - Displays file sizes in human-readable format.

## Bioinformatics Applications

- Compress FASTQ sequencing files.
- Compress VCF variant files.
- Compress TSV and other analysis files.
- Reduce storage requirements when transferring genomic data.
- Read compressed files using zcat without extracting them.

## GZIP vs TAR

- GZIP compresses individual files.
- TAR combines multiple files and directories into one archive.
- TAR.GZ combines TAR archiving with GZIP compression.
