"""Temporary SHARC experiment only. No changes are written to either firmware."""
from bench135 import *
from dnfw.image import bootstream as bs
from pathlib import Path
import inspect,hashlib,sys,types
top=Path(__file__).resolve().parent
sys.path.insert(1,str(top.parent/'opt124d'))
import inserts124 as ins
ins.loc115.p=top
old=ins.effect(False,0xbed4d3)
assert bs.read_span(local127.dsp,ins.FOLD,len(old))==old
print('BASE',hashlib.sha256(local127.dsp).hexdigest(),len(old))
def make(amount,cut):
 # one sample return from output post DC & TONE immediately before the fold,
 # after drive gain and envelope, independent of dry/wet. Store after filtering.
 code=inspect.getsource(ins.effect)
 code=code.replace("f(2,2,'*',3);r(3,32);",f"""f(2,2,'*',3)
   r(1,26);fc(12,{.46*amount});f(1,1,'*',12);f(2,2,'+',1);r(3,32);""")
 code=code.replace("fc(2,.46);f(1,14,'*',2);",f"""r(1,26);f(2,14,'-',1);fc(12,{float(1-np.exp(-np.pi*2*cut/48000))});f(2,2,'*',12);f(1,1,'+',2);w(26,1)
   fc(2,.46);f(1,14,'*',2);""")
 env=dict(ins.__dict__);exec(code,env)
 raw=env['effect'](False,0xbed4d3)
 print('prototype length',len(raw),'vs',len(old),'budget',1024)
 assert len(raw)<=1024
 fw=bytearray(local127.dsp)
 from dnfw.waverider import dsp as D
 h,=[h for h in bs.walk(fw).blocks if h.target==ins.FOLD]
 assert not h.flags and h.count==768
 fw=D._finish(fw[:h.offset]+bs.block(ins.FOLD,raw.ljust(832,b'\0'))+fw[h.end:])
 assert bs.read_span(fw,ins.FOLD,len(raw))==raw
 return type('Prototype',(),dict(p=top,dsp=bytes(fw)))
def trial(fw,n):
 x=Run(fw);put(x.x,0,np.concatenate([tone(),-tone()]));put(x.x,127,tone())
 c=[];a=[]
 for j in range(74):
  vals={0:69.22,2:71,4:0,5:48,6:96,7:8,8:49.13,9:72,10:47,11:127,12:2,13:92,14:34,15:6,17:46,18:127,19:127,20:110,22:51}
  value,_,mask=play(x,j,[18]*n,fl=10,fx=0x6000,controls=vals)
  assert not mask and not x.r(G.BLOWN_COUNT)
  c.append(value);a.append(floats(x,0x257ee8,64*n))
 assert np.isfinite(a).all() and np.max(np.abs(a))>0
 print(n,'mean/peak',np.round([np.mean(c[22:]),max(c)],4),'abs',np.max(np.abs(a)),flush=True)
 return np.array(a),np.array(c)
for n in (1,16):
 a,c=trial(local127,n)
 for depth,cut in [(0,5000),(.8,8000),(.8,800)]:
  z,d=trial(make(depth,cut),n)
  delta=(d-c)[22:]
  print('feedback',depth,'cut',cut,'delta mean/peak',delta.mean(),delta.max(),'diff',np.max(abs(a-z)))
  assert np.array_equal(a,z)==(depth==0)
print('PASS offline WAVEFOLD proof only')
