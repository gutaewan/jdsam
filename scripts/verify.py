"""Validate the extracted release and reproduce every computed result table."""
import hashlib, tempfile, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for line in (root/'SHA256SUMS').read_text(encoding='utf8').splitlines():
    sha,name=line.split('  ',1)
    if hashlib.sha256((root/name).read_bytes()).hexdigest()!=sha:
        raise ValueError('Changed release file: '+name)
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable,str(root/'scripts/reproduce.py'),d],check=True)
    output=list(Path(d).glob('*.csv'))
    if len(output)!=8:raise ValueError('unexpected table count')
    for f in output:
        if f.read_bytes()!=(root/'results'/f.name).read_bytes():raise ValueError(f.name)
print("Verified release hashes and eight regenerated tables.")
