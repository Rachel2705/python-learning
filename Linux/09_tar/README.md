# Linux TAR Command

## What is TAR?
TAR stands for Tape Archive. It combines multiple files and directories into one archive.

## TAR Options
- -c: Create an archive
- -x: Extract an archive
- -t: List archive contents
- -v: Verbose output
- -f: Specify archive filename
- -z: Gzip compression
- -C: Specify extraction directory

## 1. Create an uncompressed archive
tar -cvf sequencing_data.tar samples/

## 2. List archive contents
tar -tvf sequencing_data.tar

## 3. Extract an archive
tar -xvf sequencing_data.tar -C extracted/

## 4. Create a compressed archive
tar -czvf sequencing_data.tar.gz samples/

## 5. List compressed archive contents
tar -tzvf sequencing_data.tar.gz

## 6. Extract a compressed archive
tar -xzvf sequencing_data.tar.gz -C extracted_gz/

## 7. Archive multiple directories
tar -czvf project_backup.tar.gz samples/ reports/

## 8. Restore a backup
mkdir -p project_restore
tar -xzvf project_backup.tar.gz -C project_restore/

## TAR vs TAR.GZ
- TAR: Combines files without compression.
- TAR.GZ: Combines files and compresses them using gzip.

## Bioinformatics Applications
- Archiving FASTQ sequencing files.
- Backing up BAM and VCF files.
- Packaging reference genome directories.
- Transferring pipeline results.
- Creating backups of analysis directories.
