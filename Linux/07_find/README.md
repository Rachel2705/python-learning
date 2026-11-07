# Linux FIND Command

## Overview
The `find` command searches for files and directories based on names, file types, sizes, modification times, and other conditions.

## Basic Syntax
```bash
find [path] [options] [expression]
```

## 1. Find Files by Name
```bash
find . -name "*.vcf"
find . -name "*.fastq"
find . -name "*.txt"
```

## 2. Find Files and Directories
```bash
find . -type f
find . -type d
```
- `-type f`: Regular files
- `-type d`: Directories

## 3. Case-Insensitive Search
```bash
find . -iname "*.VCF"
```

## 4. Find Files by Size
```bash
find . -type f -size 0
find . -type f -size +1M
find . -type f -size -1M
```
- `0`: Empty files
- `+1M`: Larger than 1 MB
- `-1M`: Smaller than 1 MB

## 5. Find Files by Modification Time
```bash
find . -type f -mtime -1
find . -type f -mtime +7
```
- `-mtime -1`: Modified within the last 24 hours
- `-mtime +7`: Modified more than 7 days ago

## 6. Execute Commands on Matching Files
```bash
find . -name "*.vcf" -exec basename {} \;
```
- `-exec`: Executes a command on each matching file.
- `{}`: Represents the matching file path.
- `\;`: Terminates the command.

## 7. Count Matching Files
```bash
find . -name "*.vcf" | wc -l
```

## Bioinformatics Applications
- Locate VCF files across sample directories.
- Find FASTQ files for sequencing analysis.
- Identify empty files during quality control.
- Locate old or large files for storage management.
- Search for files in large WES and NGS datasets.

## Important Notes
- `.` represents the current directory.
- `..` represents the parent directory.
- Use `-name` for case-sensitive searches and `-iname` for case-insensitive searches.
- Always check the target paths before using `-exec` with commands that modify or delete files.
