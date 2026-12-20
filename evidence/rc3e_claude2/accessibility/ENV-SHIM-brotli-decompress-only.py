"""ENVIRONMENT SHIM (not part of source tree): decompress-only 'brotli' using Node's official zlib Brotli decoder."""
import subprocess
def decompress(data):
    r=subprocess.run(['node','-e',"const z=require('zlib');const c=[];process.stdin.on('data',d=>c.push(d)).on('end',()=>process.stdout.write(z.brotliDecompressSync(Buffer.concat(c))))"],input=bytes(data),capture_output=True,check=True)
    return r.stdout
def compress(*a,**k): raise NotImplementedError('shim is decompress-only')
__version__='shim-node-zlib'
