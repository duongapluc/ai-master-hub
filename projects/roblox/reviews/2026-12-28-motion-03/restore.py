"""Run with Python 3 in a complete local copy of the motion-03 folder."""
from pathlib import Path
from hashlib import sha256
base = Path(__file__).resolve().parent
for line in (base/'SHA256SUMS').read_text().splitlines():
    checksum, filename = line.split('  ',1)
    original = base/filename
    if not original.exists():
        chunks = [base/'archive'/(filename+'.part%02d'%i) for i in range(6)]
        data = b''.join(chunk.read_bytes() for chunk in chunks)
        if sha256(data).hexdigest() != checksum:
            raise ValueError('Invalid parts: '+filename)
        with original.open('xb') as out:
            out.write(data)
    if sha256(original.read_bytes()).hexdigest() != checksum:
        raise ValueError('Checksum failed: '+filename)
    print('OK',filename)
