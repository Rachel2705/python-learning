# Linux RSYNC Command

## What is RSYNC?
RSYNC synchronizes files and directories locally or between remote systems. It transfers only new or changed files, making it useful for large datasets.

## Commands Practised

- rsync -av source/ destination/ : Copy source directory contents.
- rsync -av source destination2/ : Copy the source directory itself.
- rsync -avn source/ destination/ : Preview synchronization (dry run).
- rsync -av --delete source/ destination/ : Delete destination files absent from source.
- rsync -av --progress source/ destination/ : Display transfer progress.
- ls -R : Display directory contents recursively.
- ls -lh : Display file sizes in human-readable format.

## Important Options

- -a : Archive mode.
- -v : Verbose output.
- -n : Dry run.
- --delete : Delete destination-only files.
- --progress : Display transfer progress.
- -z : Compress data during network transfer.

## Bioinformatics Applications

- Synchronize FASTQ, BAM, VCF and analysis output files.
- Transfer sequencing data to remote compute servers.
- Maintain backups of genomic datasets.
- Transfer files securely using SSH.

## Important Notes

- source/ copies directory contents.
- source (without trailing slash) copies the directory itself.
- Always use dry-run (-n) before risky operations such as --delete.
- Verify source and destination paths before synchronizing production data.
