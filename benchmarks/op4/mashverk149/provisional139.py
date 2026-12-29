from pathlib import Path
src=Path(__file__).with_name('live133.py').read_text().split('mask=0x405c5600')[0].replace("p/'after-resume.snap'","p/'../wt138/after-resume.snap'").replace('count=500000','count=2000000')
exec(src)
from dnfw.mods import platform
main,chunks=platform.split((p/'cf.bin').read_bytes())
for tag,v in chunks:
 if tag==platform.area.CODE:
  x=platform.area.CodeChunk.unpack(v)
  if x.load==0x46ac0000:u.mem_write(x.load,x.image)
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
def key(v,flags=1):
 for flag in (flags,16):
  u.mem_write(0x405c5600,struct.pack('>III',0,v,flag))
  try:ret=call(ui['live77_event'],0x405c5600,v)
  except:
   pc=u.reg_read(K.UC_M68K_REG_PC);print('PC',hex(pc),'A7',hex(u.reg_read(K.UC_M68K_REG_A7)),bytes(u.mem_read(pc-4,14)).hex())
   raise
  assert ret==1,(v,flag,ret)
def check():
 print('state',struct.unpack('>5IiI',u.mem_read(ui['seq139'],28)))
print('track',read(0x42431a6c,1),hex(ctx),hex(read(read(ctx)+40)))
key(52,3);check();key(13);check();key(10);check()
print('transpose',read(seq+1156,1))
call(0x40054690,ctx,0,1,1)
key(54,3);check();key(14);key(10);check()
print(u.mem_read(seq,4).hex(),u.mem_read(seq+252,4).hex())
