"""Offline reference for the HW45 manual example, dry signal with edge fades."""
from pathlib import Path
src=Path('scripts/west_demo.py').read_text().split("if __name__")[0]
src=src.replace('def render(v,note,n):','def render(v,note,n,ctrl):').replace('  u=lookup(m,q)','  if not i%32:fold,bias=next(ctrl)\n  u=lookup(m,q)')
exec(src)
def trajectory(curve,rand):
 seed=0x3c6ef35f
 up=math.ceil(2**(1+13*24/127))
 hold=math.ceil(2**(13*8/127))
 down=math.ceil(2**(1+13*66/127))
 value=last=0
 for i in range(6000):
  t=i%(up+hold+down)
  u=min(1,(t+1)/2**(1+13*24/127)) if t<up else max(0,1-max(0,t+1-up-hold)/2**(1+13*66/127))
  u-=36/64*u*(1-u)
  if i==0 or t==up+hold+down-1:
   seed^=(seed<<13)&0xffffffff
   seed^=seed>>17
   seed^=(seed<<5)&0xffffffff
   value=max(-1,min(1,value+((seed^0x80000000)-0x80000000)/2**31*91/127))
  last+=(value-last)*2**(-10*55/127)
  yield 28+127*curve*u*36/64,64+last*rand*18
with wave.open('../builds/HW45/WEST.wav','wb') as out:
 out.setparams((1,2,48000,0,'NONE','NONE'))
 for curve,rand in [(0,0),(1,0),(1,1)]:
  pcm=bytearray()
  for i,s in enumerate(render(sc.defaults,48,4500,trajectory(curve,rand))):
   gain=max(0,min(i/480,1,(144000-i)/2400))
   pcm.extend(struct.pack('<h',round(32767*s*gain)))
  out.writeframes(pcm+bytes(12000))
