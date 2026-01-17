from abc import ABC, abstractmethod
import bz2
import compression.zstd as zstd


class Compressor(ABC):
    
    @abstractmethod
    def compress(self, source_path, dest_path):
        pass
    
    @abstractmethod
    def decompress(self, source_path, dest_path):
        pass


class ZstdCompressor(Compressor):
    
    def compress(self, source_path, dest_path):
        with open(source_path, 'rb') as src, open(dest_path, 'wb') as dst:
            data = src.read()
            compressed = zstd.compress(data)
            dst.write(compressed)
    
    def decompress(self, source_path, dest_path):
        with open(source_path, 'rb') as src, open(dest_path, 'wb') as dst:
            data = src.read()
            decompressed = zstd.decompress(data)
            dst.write(decompressed)


class Bz2Compressor(Compressor):
    
    def compress(self, source_path, dest_path):
        with open(source_path, 'rb') as src, bz2.open(dest_path, 'wb') as dst:
            dst.write(src.read())
    
    def decompress(self, source_path, dest_path):
        with bz2.open(source_path, 'rb') as src, open(dest_path, 'wb') as dst:
            dst.write(src.read())