from pathlib import Path
from candidate114 import check
p=Path(__file__).resolve().parent
dsp=(p/'final7.bin').read_bytes()
