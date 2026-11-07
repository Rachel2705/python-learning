# Linux Lesson 06: UNIQ

## Overview

`uniq` is a Linux command-line utility used to identify, remove, and count consecutive duplicate lines in a text file.

It is commonly combined with `sort` to identify duplicates throughout a file.

## 1. Basic Syntax

```bash
uniq [OPTIONS] filename
```

## 2. Remove Consecutive Duplicates

```bash
uniq genes.txt
```

Removes repeated adjacent lines but does not detect duplicates separated by other lines.

## 3. Remove All Duplicates

```bash
sort genes.txt | uniq
```

Sorts the file and displays each unique entry once.

## 4. Count Occurrences

```bash
sort genes.txt | uniq -c
```

Displays each unique entry with its occurrence count.

## 5. Display Duplicate Entries

```bash
sort genes.txt | uniq -d
```

Displays only entries occurring more than once.

## 6. Display Unique Occurrences

```bash
sort genes.txt | uniq -u
```

Displays entries occurring exactly once.

## 7. Save Unique Entries

```bash
sort -u variant_genes.txt > unique_genes.txt
```

Creates an alphabetically sorted file containing each gene once.

## 8. Important Options

| Option | Description |
|---|---|
| `-c` | Count occurrences |
| `-d` | Display repeated lines |
| `-u` | Display lines occurring once |
| `-i` | Ignore case differences |

## 9. Bioinformatics Applications

- Identify repeated gene names.
- Count variant records per gene.
- Detect duplicate sample identifiers.
- Generate lists of unique genes.
- Support basic data-cleaning operations.

## 10. Important Note

`uniq` compares complete lines by default, not selected biological fields. For example, two variant records with the same gene but different genomic positions are different lines.

For production WES pipelines, use field-based processing with tools such as `awk`, Python, or pandas when duplicate detection depends on specific columns.

## 11. Key Takeaway

`uniq` is useful for duplicate detection, counting repeated entries, and generating unique lists. Combining `sort` and `uniq` is a fundamental Linux text-processing technique.
