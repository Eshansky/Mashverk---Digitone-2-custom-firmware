import math,struct,op4_layout as op
labels='TUNE WAVE SYM FOLD BIAS SOFT MIX LEV RATIO FINE MWAV RANGE FM AM TIMB MOD RISE FALL CURV CMOD HOLD RSET CDST CDEP RATE SLEW RBIA RMOD STEP LINK RDST RDEP'.split()
slots=[32,35,36,38,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,37,56,27,57,58,59,60,61,62,63,33,64,30]
ids=[op.ids[x-25] for x in slots]
top=[127,3]+[127]*8+[3,1]+[127]*4+[127,127,127,3,127,1,14,127,127,127,127,4,127,1,14,127]
defaults=[64,0,64,28,64,82,127,94,7,64,0,0,24,0,15,0,12,53,64,0,0,1,1,64,74,0,64,0,42,0,2,64]
span=[op.ranges.get(s,(0,127))[1] for s in slots]
# Keep HW45 encoder values 0..115 and 127. Use 118/121/124 for new routes.
def raw(j,v):
 if j in (22,30):return ((v*127+5)//11 if v<=10 else 115+3*(v-10))<<8
 return round(v*256) if j==0 else ((v*span[j]+top[j]//2)//top[j])<<8
def header(initial=defaults):
 return ''.join('static const unsigned short '+n+'[]={'+','.join(map(str,v))+'};\n' for n,v in [('scids',ids),('scdefault',[raw(i,x) for i,x in enumerate(initial)]),('sctop',top),('scspan',span)])+'static const char *const sclabels[]={'+','.join('"'+x+'"' for x in labels)+'};\n'
def plot():return ''
BASE=BANK=0x200b5000
N=128
def make(w,h):
 def sample(i):
  x=math.tau*i/N
  if not w:return math.sin(x)
  if w==1:return sum((-1)**(k//2)*math.sin(k*x)/k**2 for k in range(1,h+1,2))
  return sum(math.sin(k*x)/k for k in range(1,h+1,1 if w==2 else 2))
 y=list(map(sample,range(N)))
 return [x/max(map(abs,y)) for x in y]+[0.]
tables=[make(w,h) for h in (16,8,4,2,1) for w in range(4)]
bank=b''.join(struct.pack('<129f',*t) for t in tables)
