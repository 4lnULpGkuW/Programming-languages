import os
import sys
import time
from pathlib import Path
from cli import CLIParser


def main():
    cli = CLIParser()
    args = cli.parse_args()
    
    try:
        if args.command == 'compress':
            compress(cli, args)
        elif args.command == 'decompress':
            decompress(cli, args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def compress(cli: CLIParser, args):
    source = args.source
    destination = args.destination
    
    if not os.path.exists(source):
        raise FileNotFoundError(f"Source not found: {source}")
    
    compressor = cli.get_compressor(destination)
    
    temp_tar = None
    if os.path.isdir(source):
        print(f"Creating tar archive from directory: {source}")
        temp_tar = cli.create_tar(source)
        source = temp_tar
    
    start_time = time.time() if args.benchmark else None
    
    cli.show_spinner("Compressing")
    
    try:
        compressor.compress(source, destination)
        
        cli.stop_spinner()
        
        source_size = os.path.getsize(temp_tar if temp_tar else args.source if os.path.isfile(args.source) else source)
        dest_size = os.path.getsize(destination)
        ratio = (1 - dest_size / source_size) * 100 if source_size > 0 else 0
        
        print(f"✓ Compression completed: {destination}")
        print(f"  Original size: {format_size(source_size)}")
        print(f"  Compressed size: {format_size(dest_size)}")
        print(f"  Compression ratio: {ratio:.1f}%")
        
        if args.benchmark:
            elapsed = time.time() - start_time
            print(f"  Execution time: {elapsed:.2f}s")
    
    finally:
        if temp_tar and os.path.exists(temp_tar):
            os.remove(temp_tar)


def decompress(cli: CLIParser, args):
    source = args.source
    destination = args.destination
    
    if not os.path.exists(source):
        raise FileNotFoundError(f"Archive not found: {source}")
    
    compressor = cli.get_compressor(source)
    
    start_time = time.time() if args.benchmark else None
    
    cli.show_spinner("Decompressing")
    
    try:
        temp_file = source + ".tmp"
        
        compressor.decompress(source, temp_file)
        
        if cli.is_tar_file(temp_file):
            print(f"\nExtracting tar archive to: {destination}")
            cli.extract_tar(temp_file, destination)
            os.remove(temp_file)
        else:
            if os.path.isdir(destination):
                final_path = os.path.join(destination, Path(source).stem)
            else:
                final_path = destination
            
            os.makedirs(os.path.dirname(final_path) or '.', exist_ok=True)
            os.replace(temp_file, final_path)
            destination = final_path
        
        cli.stop_spinner()
        
        source_size = os.path.getsize(source)
        
        print(f"✓ Decompression completed: {destination}")
        print(f"  Archive size: {format_size(source_size)}")
        
        if args.benchmark:
            elapsed = time.time() - start_time
            print(f"  Execution time: {elapsed:.2f}s")
    
    except Exception as e:
        if os.path.exists(temp_file):
            os.remove(temp_file)
        raise


def format_size(size_bytes: int) -> str:
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


if __name__ == '__main__':
    main()