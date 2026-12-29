from pathlib import Path
from candidate114 import check
p=Path(__file__).resolve().parent
import os
if os.environ.get('BASELINE148'):p=p.parent/'mashverk148'
dsp=(p/'final7.bin').read_bytes()
