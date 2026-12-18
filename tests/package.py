from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256
import re, sys, ssl

root = Path(__file__).resolve().parents[1]
src = root / "SiriV4"
names = """auth4.py local4.py retry4.py seal.py start.py ca.pem four.js template.txt
LICENSE LICENSE.nacl LICENSE.upstream LICENSE.pure LICENSE.certifi README.md""".split()
blocked = re.compile(rb"-----BEGIN [^-]*PRIVATE KEY|pair=[a-f0-9]{64}|oaiapp_[a-zA-Z0-9_-]{8,}|eyJ[A-Za-z0-9_-]{10,}\.eyJ|Bearer [A-Za-z0-9_.-]{24,}", re.I)
if not ssl.create_default_context(cafile=str(src/"ca.pem")).get_ca_certs():
    raise ValueError("Missing trust anchors")
for name in names:
    f = src / name
    if f.is_symlink() or blocked.search(f.read_bytes()):
        raise ValueError("Unsafe package entry: "+name)
if b'pair=PAIRHEX' not in (src/"template.txt").read_bytes():
    raise ValueError("Expected a pairing placeholder")
if len(sys.argv) == 2:
    target = Path(sys.argv[1])
    with ZipFile(target, "x") as z:
        for name in sorted(names):
            info = ZipInfo("SiriV4/"+name, (2026, 1, 1, 0, 0, 0))
            z.writestr(info, (src/name).read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(target) as z:
        assert not z.testzip() and len(z.namelist()) == len(names)
        for name in names:
            assert z.read("SiriV4/"+name) == (src/name).read_bytes()
    print(sha256(target.read_bytes()).hexdigest())
print("PASS package allowlist and credential checks")
