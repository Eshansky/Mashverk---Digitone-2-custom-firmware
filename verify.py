"""Verify the archive, the immutable build inputs or the regenerated HW149 output."""
from pathlib import Path
from hashlib import sha256
import sys

root=Path(__file__).resolve().parent
def verify(stamp, folder):
    count = 0
    for row in (root/stamp).read_text(encoding='utf-8').splitlines():
        expected, name = row.split('  ',1)
        path=folder/name
        if not path.is_file() or sha256(path.read_bytes()).hexdigest()!=expected:
            raise SystemExit(f'Missing or different file: {path}')
        count += 1
    if not count:
        raise SystemExit(f'No hashes in {stamp}')
    print(f'OK  {stamp}  ({count} files)')

if __name__=='__main__':
    if len(sys.argv)==1:
        verify('SHA256SUMS',root)
    elif sys.argv[1]=='--inputs':
        if sys.version_info<(3,11) or not __debug__:
            raise SystemExit('Use Python 3.11 or newer, without -O')
        verify('BUILD-INPUTS.sha256',root)
    else:
        build=Path(sys.argv[1]).resolve()
        verify('HW149.sha256',build/'benchmarks/op4/mashverk149')
        print(build/'benchmarks/op4/mashverk149/stage/DN2-HW149-OS1.11.syx')
