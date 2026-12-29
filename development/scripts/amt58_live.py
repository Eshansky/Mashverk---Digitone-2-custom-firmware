"""Reproduce the fractional mirror fault on the real frame copy and SHARC."""
from pathlib import Path
src=Path('scripts/op4_coldfire.py').read_text()+'\n'+Path('scripts/panel48.py').read_text().split('total=0')[0].replace('from op4_coldfire import *','')
src+='\ndef select(t):'+Path('scripts/snap55_panel.py').read_text().split('def select(t):')[1].split('event(17,1)')[0]
src+='\nselect(6)'+Path('scripts/amt58_cf.py').read_text().split('select(6)')[1].split('for wave in range')[0]
import op4_test as o
v=bytearray(o.patch)
v[:8]=bytes([7,0,0,0,64,0,64,0])
for i in range(4):v[8+i*8:16+i*8]=bytes([0,3,64,127 if i==0 else 0,0,0,90,127])
v[40:48]=bytes([0,0,0,0,64,64,64,64])
def test(source,old):
 d={};exec(source,d)
 for j,(slot,*_) in enumerate(o.params):d['u'].mem_write(d['snd']+20+2*slot,o.packed(j,v).to_bytes(2,'big'))
 seq=[]
 for k,n in enumerate([0,0,0,0,22,44,66,100,127,193,245,0,0,0,0,0]):
  d['u'].mem_write(d['snd']+80,bytes([k*4,0]))
  word=d['frame'](n)[10:12]
  assert word==bytes([4*k,n if old else 0]),(k,word)
  seq.append(int.from_bytes(word,'big'))
 print('wave IDs',old,[min(9,w&127) for w in seq],flush=True)
 return seq
a=test(src.replace('OP4-HW63-candidate.syx','HW57/DN2-HW57-OS1.11.syx').replace('../benchmarks/op4/hw41/symbols.json','../backups/pre-hw58/symbols.json'),True)
b=test(src,False)
import inspect
code=inspect.getsource(o.play).replace('        r.state.pc_sw=dsp.PERC_SW','''        key=M.FRAME+M.frame_offset(30)
        poke(r.state,key,(word(r.state,key)&0xffff0000)|seq[i])
        r.state.pc_sw=dsp.PERC_SW''').replace('assert abs(got-patch[i])<=1','assert i==5 or abs(got-patch[i])<=1')
ctx=dict(vars(o));exec(code,ctx)
def sound(seq):
 ctx['seq']=seq
 return ctx['play'](o.mem,v,len(seq))[0]
ref=sound([0]*len(a));before=sound(a);after=sound(b)
print('ALGO8 peak',max(map(abs,ref)),max(abs(x-y) for x,y in zip(before,ref)),max(abs(x-y) for x,y in zip(after,ref)),flush=True)
assert ref==after and before!=ref and any(ref)
v[0]=0;v[19]=86
assert sound(b)!=sound([0]*len(b))
print('ALGO 8 clean, ALGO 1 AMT active PASS')
