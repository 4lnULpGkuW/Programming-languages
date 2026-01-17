# Archiver

## Usage

```bash
python archiver.py <command> <source> <destination> [options]
```

## Options

| Option | Short | Description |
|--------|-------|-------------|
| `--benchmark` | `-b` | Show execution time |
| `--help` | `-h` | Show help message |

## Examples

**Compress file with bz2:**
```bash
$ python archiver.py compress document.txt archive.bz2 --benchmark
⠋ Compressing...
✓ Compression completed: archive.bz2
  Original size: 1.2 MB
  Compressed size: 345.6 KB
  Compression ratio: 71.2%
  Execution time: 0.87s
```

**Compress directory with zstd:**
```bash
$ python archiver.py compress project/ backup.zst -b
Creating tar archive from directory: project/
⠙ Compressing...
✓ Compression completed: backup.zst
  Original size: 15.3 MB
  Compressed size: 4.1 MB
  Compression ratio: 73.2%
  Execution time: 2.45s
```

**Decompress file:**
```bash
$ python archiver.py decompress archive.bz2 restored.txt --benchmark
⠹ Decompressing...
✓ Decompression completed: restored.txt
  Archive size: 345.6 KB
  Execution time: 0.34s
```

**Decompress directory:**
```bash
$ python archiver.py decompress backup.zst restored_project/ -b
⠸ Decompressing...
Extracting tar archive to: restored_project/
✓ Decompression completed: restored_project/
  Archive size: 4.1 MB
  Execution time: 1.23s
```

## Project Structure

- `compressor.py` - Compressor abstract class and implementations
- `cli.py` - CLIParser for argument parsing and operations
- `archiver.py` - Main entry point