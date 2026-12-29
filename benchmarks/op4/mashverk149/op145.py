from bench144 import *
from timed117 import *
from patches82 import dense,patch82
from dnfw.waverider import dsp as D
import local127 as cand
import op4_layout as layout
class old:
 p=cand.p.parent/'wt144'
 dsp=(p/'final7.bin').read_bytes()
print('images',sha256(old.dsp).hexdigest(),sha256(cand.dsp).hexdigest())
s=(cand.p.parent/'opt122c/compare.py').read_text()
exec(s[s.index('def packed('):s.index("if __name__==")])
for key in ('stress','random','sweep','all','stock','fm','serial','cenv','wave','mute'):checkpair(key,6,192)
print('PASS OP-4 1920 pairs')
