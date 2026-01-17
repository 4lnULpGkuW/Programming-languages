import argparse
import os
import tarfile
import threading
import time
import sys
from pathlib import Path
from compressor import Compressor, ZstdCompressor, Bz2Compressor


class CLIParser:
    
    def __init__(self):
        self.parser = self._create_parser()
        self._spinner_running = False
        self._spinner_thread = None
    
    def _create_parser(self) -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(
            description='File archiver utility with zstd and bz2 support',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s compress file.txt archive.bz2
  %(prog)s compress mydir/ archive.zst --benchmark
  %(prog)s decompress archive.bz2 output/
  %(prog)s decompress archive.zst file.txt -b
            """
        )
        
        subparsers = parser.add_subparsers(dest='command', help='Commands', required=True)
        
        compress_parser = subparsers.add_parser('compress', help='Compress file or directory')
        compress_parser.add_argument('source', help='Source file or directory')
        compress_parser.add_argument('destination', help='Destination archive (.zst or .bz2)')
        compress_parser.add_argument('-b', '--benchmark', action='store_true',
                                    help='Show execution time')
        
        decompress_parser = subparsers.add_parser('decompress', help='Decompress archive')
        decompress_parser.add_argument('source', help='Source archive (.zst or .bz2)')
        decompress_parser.add_argument('destination', help='Destination file or directory')
        decompress_parser.add_argument('-b', '--benchmark', action='store_true',
                                      help='Show execution time')
        
        return parser
    
    def parse_args(self):
        return self.parser.parse_args()
    
    def get_compressor(self, filename: str) -> Compressor:
        ext = Path(filename).suffix.lower()
        if ext == '.zst':
            return ZstdCompressor()
        elif ext == '.bz2':
            return Bz2Compressor()
        else:
            raise ValueError(f"Unsupported extension: {ext}. Use .zst or .bz2")
    
    def create_tar(self, source_dir: str) -> str:
        tar_path = f"{source_dir.rstrip('/')}.tar"
        with tarfile.open(tar_path, 'w') as tar:
            tar.add(source_dir, arcname=os.path.basename(source_dir))
        return tar_path
    
    def extract_tar(self, tar_path: str, dest_dir: str) -> None:
        os.makedirs(dest_dir, exist_ok=True)
        with tarfile.open(tar_path, 'r') as tar:
            tar.extractall(dest_dir)
    
    def is_tar_file(self, filepath: str) -> bool:
        try:
            with tarfile.open(filepath, 'r'):
                return True
        except (tarfile.TarError, OSError):
            return False
    
    def show_spinner(self, message: str = "Processing"):
        def spin():
            spinners = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
            idx = 0
            while self._spinner_running:
                sys.stdout.write(f'\r{spinners[idx]} {message}...')
                sys.stdout.flush()
                idx = (idx + 1) % len(spinners)
                time.sleep(0.1)
            sys.stdout.write('\r' + ' ' * (len(message) + 10) + '\r')
            sys.stdout.flush()
        
        self._spinner_running = True
        self._spinner_thread = threading.Thread(target=spin, daemon=True)
        self._spinner_thread.start()
    
    def stop_spinner(self):
        self._spinner_running = False
        if self._spinner_thread:
            self._spinner_thread.join(timeout=0.5)