"""Measure the uploaded package separately from runtime address space."""
from pathlib import Path
import struct,json
from dnfw.firmware.load import load
from dnfw.mods import platform
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw import safety
import live77_dsp as pf, diff54 as df, fast81 as ff, west_layout as west
import peq70,lpg_dsp,cz17_layout,chip_layout,op4_filter,hw21_weights as W
from verify92 import SHA
import hashlib
root=Path('../builds/HW92')
p=Path('../benchmarks/op4')
raw=(root/'DN2-HW92-OS1.11.syx').read_bytes()
assert hashlib.sha256(raw).hexdigest()==SHA
fw=load(raw).container
img=fw.find(7).unpack()
assert img==(p/'op4.bin').read_bytes()
def gap(label,left,right):
 assert right>=left
 print(label,hex(left),hex(right),right-left)
def span(label,start,data,end):
 assert bs.read_span(img,start,len(data))==data
 print(label,len(data),end-start,end-start-len(data))
 assert start+len(data)<=end
code=(p/'op4-code.bin').read_bytes()
table=peq70.bank+lpg_dsp.bank+cz17_layout.bank+chip_layout.bank+op4_filter.bank+D._perc_sine()[:257*4]+(p/'tables.bin').read_bytes()
e=D.PERC_L2_LOAD+len(D.objects()['perc'])
span('synth',D.PERC_L2_LOAD,code,pf.BASE)
parts=pf.parts()
for (pc,obj,lab),end in zip(parts,[pf.FILTER,pf.MAIN,None]):
 span(lab,D.PERC_L2_LOAD+(pc-D.PERC_SW)*2,obj,pf.SAVE if not end else D.PERC_L2_LOAD+(end-D.PERC_SW)*2)
gap('PERFORM state',pf.SAVE,pf.LUT)
gap('LUT pad',pf.LUT+2048,ff.EXP)
span('after EXP',ff.EXP,D._perc_tables()[:2052],e-len(table))
span('tables',e-len(table),table,e)
span('meter',D.SMP_L2_LOAD,(p/'hw41/meter.bin').read_bytes(),df.BASE-128)
span('DIFF',df.BASE,b''.join(df.objects()),df.STATE)
gap('after DIFF',df.END,0x200b3400)
span('filters',0x200b3400,(p/'hw41/lpg.bin').read_bytes(),west.BASE-128)
span('WEST',west.BANK,west.bank,D.PVMIX_L2_LOAD)
main,parts=platform.split(fw.find(3).unpack())
chunks=sorted((c.load,len(c.image),c.bss,c.image) for tag,v in parts if tag==platform.area.CODE for c in [platform.area.CodeChunk.unpack(v)])
for i,(a,size,bss,blob) in enumerate(chunks):
 if a==0x46ac0000:
  assert struct.pack('>15I',*([0]*5+list(W.weights.values()))) in blob
  assert chunks[i+1][0]==0x46af0000
  gap('CF UI',a+size+bss,chunks[i+1][0])
print('Guard slot weights',W.weights)
print('SHARC unpacked',len(img),1048575-len(img))
print('USB',sum(101 for b in raw.split(b'\xf0')[1:] if b[5]==126))
print('PERFORM stereo ring bytes',pf.N*8)
