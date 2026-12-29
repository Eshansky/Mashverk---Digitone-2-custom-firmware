from synth_lab import *
from dnfw.mods import platform
from dnfw.waverider import pages, coldfire as cf
from dnfw.mnm import machines as mn
from dnfw.perc import machines as pm
from dnfw.perc import live
s=load(Path('../builds/reference.syx').read_bytes()).container
b,c=platform.split(s.find(3).unpack())
def arrays():
 for t,v in c:
  if t==platform.area.CODE:
   x=platform.area.CodeChunk.unpack(v); yield x.load,x.image
if __name__=='__main__':
 for addr,buf in arrays():
  if any(k in buf for k in (b'SID',b'PWAD',b'SID 6581')):
   print(hex(addr),len(buf))
   for k in [b'SID\0',b'SID 6581',b'PWAD',b'Pulse Width',b'\0PW\0',b'6581\0']:
    print(k,[hex(addr+i) for i in range(len(buf)) if buf.startswith(k,i)][:10])
 raw=s.find(7).unpack()
 for addr in [dsp.MNM_DT_L2,dsp.MNM_SCRATCH_L2,dsp.PERC_L2_LOAD]:
  print(hex(addr),[(hex(x.target),x.count,x.flags) for x in bootstream.walk(raw).blocks if x.target<=addr<x.target+x.count])
 print(pages.mnm_named(0))
 print([s for s in pages.mnm_c_header().splitlines() if 'mnm_choices[' in s or 'mnm_default[' in s][:2])
