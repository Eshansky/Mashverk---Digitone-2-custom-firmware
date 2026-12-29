"""Independent (Python Digikit) check of the exact startup code in the new .syx.
Keep the same audio snapshot and post slice as the established timing harness.
Runs through the stereo-buffer boundary to see stock paired pointer writes too.
"""
import candidate114 as pack
from pathlib import Path
from dnfw.firmware.load import load
import sys,inspect,hashlib
from mix_defaults import setup
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke,word
from synth_lab import sharcldr,sharc_run
import numpy as np
root=pack.p
folder=root.parent/'resources113a'
ver=sys.argv[1]
suite=sys.argv[2]
firmware=pack.syx if ver=='114' else root.parents[2]/'builds/HW113a/DN2-HW113a-OS1.11.syx'
sec=load(firmware.read_bytes()).container.find(7).unpack()
def simulate_init(stream):
 # Model-specific paired-store strides are preserved in each run.
 r=sharc_run.Runner(sharcldr.LoadedMemory.from_stream(stream),0x1c14b2,regs={'M6':1,'M14':1,'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for t in range(16):poke(r.state,pack.primary+4*t,pack.old+128*t)
 status,pc,n=fx.run(r,1500,fx.Fixups(),[0x1c1581])
 assert status=='stop' and pc==0x1c1581
 return r,n
def apply_init(r):
 fx.bind('../emulator/digikit-6f812e9/tools')
 a,u=simulate_init(load((root.parents[2]/'builds/HW113a/DN2-HW113a-OS1.11.syx').read_bytes()).container.find(7).unpack())
 b,v=simulate_init(sec)
 assert v-u==(18 if ver=='114' else 0)
 for t in range(16):
  main=pack.primary+4*t
  paired=pack.mirror+(t//2)*16+4*(t%2)
  expect=pack.pointer(t) if t>=8 and ver=='114' else pack.old+128*t
  for loc in (main,paired):
   assert word(a.state,loc)==pack.old+128*t and word(b.state,loc)==expect
   assert word(r.state,loc)==word(a.state,loc),(t,hex(loc),word(r.state,loc),word(a.state,loc))
   if word(a.state,loc)!=word(b.state,loc):poke(r.state,loc,word(b.state,loc))
 print('Digikit actual init site, stock copy and pointer tables PASS',u,v,flush=True)
if __name__=='__main__':
 sys.argv=sys.argv[2:]
 if suite in ('instruments','mixed'):
  s=(folder/('instruments.py' if suite=='instruments' else 'route_fractional.py')).read_text()
  s=s[:s.index('firmware=root')] + s[s.index('import inspect'):]
  s=s.replace('top=reg(initr','apply_init(initr)\ntop=reg(initr').replace("initr,common=init('113a')","initr,common=init(ver)").replace("hw='experiment' if 'opt' in sys.argv else '113a'",'hw=ver')
  s=s.replace('  r=m4.unpack_call','  setup(f,b)\n  r=m4.unpack_call')
  s=s.replace('  cut=rd(r,G.SKIPMASK)', '''  cut=rd(r,G.SKIPMASK)
  assert not cut
  addrs=buf(r,0x254a60,16)
  for t in range(8,16):assert addrs[t]==(pack.pointer(t) if ver=='114' else pack.old+128*t)
  vals=sum([buf(r,z0,32) for z0 in addrs],[])+buf(r,0x268438,64)
  hf=hashlib.sha256(struct.pack("<576I",*vals)).hexdigest()
  valid=int(np.isfinite(np.array(vals,dtype="<u4").view("<f4")).all())
''').replace('skip=cut,','skip=cut,hf=hf,finite=valid,')
  exec(s)
 elif suite=='va':
  TEST=root.parent/'icons113a'
  OUT=TEST/'cf'
  CANDIDATE=firmware
  driver=(root.parent/'insert105/measure104.py').read_text().replace('from release97 import *','')
  driver=driver.replace("if CANDIDATE.exists():assert load(CANDIDATE.read_bytes()).container.find(7).unpack()==(OUT/'op4.bin').read_bytes()","assert load(CANDIDATE.read_bytes()).container.find(7).unpack()==sec")
  driver=driver.replace("exec(compile(s,", '''s=s.replace('hw=105,','hw="'+version+'",').replace("initr,common=init('95a')", initcode).replace("(out/'cf/op4.bin').read_bytes()","sec").replace("presets=m4.init_sound","apply_init(initr)\\npresets=m4.init_sound")
exec(compile(s,''')
  initcode="""exec(inspect.getsource(init).replace("pkg=Path(f'../builds/OP4-HW{ver}-candidate.syx')","pkg=CANDIDATE"))
initr,common=init(version)"""
  # The oscillator harness reuses ver for the oscillator model.
  version=ver
  driver=driver.replace("ver='96'","oscver='96'").replace("s=s.replace('hw=105,',","s=s.replace("+'"if ver==", "if oscver==").replace(\'hw=105,\',')
  __file__=str(TEST/'measure104.py')
  exec(driver)
