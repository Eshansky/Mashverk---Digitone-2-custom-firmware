"""Count the resources of the actual HW69a and HW70 images."""
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.mods import platform
from dnfw.image import bootstream
from dnfw.waverider import dsp as D
import hw21_weights as W,struct
import lpg_dsp,cz17_layout,chip_layout,op4_filter,eq69,peq70,west_layout
b=Path('../backups/pre-hw70')
new=Path('../benchmarks/op4')
stock=load(Path('../firmware/cache/dn2.syx').read_bytes()).container
for rev,src,path in ((69,b,Path('../builds/HW69a/DN2-HW69a-OS1.11.syx')),(70,new,Path('../builds/OP4-HW70-candidate.syx'))):
 raw=path.read_bytes()
 fw=load(raw).container
 x=fw.find(7).unpack()
 main,parts=platform.split(fw.find(3).unpack())
 print('HW',rev,'syx',len(raw),'section 7',len(x),'limit',2**20-1,'margin',2**20-1-len(x))
 table=(eq69.bank if rev==69 else peq70.bank)+lpg_dsp.bank+cz17_layout.bank+chip_layout.bank+op4_filter.bank+D._perc_sine()[:257*4]+(new/'tables.bin').read_bytes()
 code=(src/'op4-code.bin').read_bytes()
 size=len(D.objects()['perc'])
 assert x==(src/'op4.bin').read_bytes()
 assert bootstream.read_span(x,D.PERC_L2_LOAD,size)==code.ljust(size-len(table),b'\0')+table
 flt=(src/'hw41/lpg.bin').read_bytes()
 print('L2 synth',size,'code',len(code),'data',len(table),'free',size-len(code)-len(table))
 print('L2 filter used',len(flt),'free with 128 guard',west_layout.BASE-0x200b3400-len(flt)-128)
 print('L2 WEST tail',D.PVMIX_L2_LOAD-west_layout.BANK-len(west_layout.bank))
 code_chunks=[]
 for tag,v in parts:
  if tag!=platform.area.CODE:continue
  c=platform.area.CodeChunk.unpack(v)
  code_chunks.append((c.load,len(c.image),c.bss))
  if c.load==0x46ac0000:assert struct.pack('>15I',*([0]*5+list(W.weights.values()))) in c.image
 for i,(a,s,ram) in enumerate(sorted(code_chunks)):
  print(hex(a),s,ram)
  if i+1<len(code_chunks):assert a+s+ram<=sorted(code_chunks)[i+1][0]
 if rev==69:prev=dict((platform.area.CodeChunk.unpack(v).load,v) for tag,v in parts if tag==platform.area.CODE)
 else:print('modified CF regions',[hex(platform.area.CodeChunk.unpack(v).load) for tag,v in parts if tag==platform.area.CODE and prev[platform.area.CodeChunk.unpack(v).load]!=v])
print('weights',W.weights)
