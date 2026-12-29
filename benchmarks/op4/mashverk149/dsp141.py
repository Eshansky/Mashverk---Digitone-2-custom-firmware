from kernel import *
import spec141, wave_osc2, wave_dsp, hashlib
from settings135 import *
from dnfw.perc import costs
def pad(a):return a+bytes(-len(a)%32)
def idle():
 g=z.start('retired');l=live.layout(sin=ft.SINE)
 g.ld(0,l.C['buf']);g.seti(3,0);g.iconst(0,0);g.iconst(5,32)
 g.loop_r(5,None,lambda:g.stpost(3,0));g.jump_abs('',0xbe849d,'rendered silence')
 return loc.asm(g,'retired',D.l2_sw_to_load(0xbe3689))
def build():
 loc.p=p
 old=(p.parent/'wt140r/final7.bin').read_bytes()
 assert hashlib.sha256(old).hexdigest()=='ee0b8bb7175f84aec6980c46f24d8e731bfc3a2c13daa9faab5c0c64125b7ce9'
 bank=bytearray(wave_osc2.expand(Path('scripts/wave_bank.bin').read_bytes()))
 for k in range(8):
  pos=8192+64*k; ptr=struct.unpack_from('<I',bank,pos)[0]
  struct.pack_into('<I',bank,pos,ptr-0x200b1000+wave_dsp.BANK)
 base=D.dm_to_load(wave_dsp.BANK)
 assert bs.read_span(old,base,len(bank))==bank
 fw=bytearray(old)
 for t,q in peak135.items():
  for at,v in [(D.dm_to_load(ft.COST)+4*t,fixed135[t]),(D.WORST_DDR+4*(costs.MNM_BASE+t),q)]:
   bs.write_span(fw,at,struct.pack('<I',v))
 a=D.l2_sw_to_load(0xbe3689);b=D.l2_sw_to_load(0xbe439f)
 assert bs.read_span(fw,a-6,6).hex()=='2006be009f43'
 v=pad(voice());spec=pad(spec141.engine(False));gap=idle()
 assert a+len(gap)<=CODE and CODE+len(v)<=b and len(spec)<=5120
 dst=bytearray();seen=[];skip=False
 for h in bs.walk(fw).blocks:
  t=h.target
  if t==0x200c0000:
   assert h.count==70176 and not h.flags
   z=bs.read_span(fw,t,a-t)+gap
   dst+=bs.block(t,z.ljust(CODE-t,b'\x00')+v)
   end=(b//32)*32
   dst+=bs.block(CODE+len(v),flags=bs.FLAG_FILL,count=end-CODE-len(v))
   dst+=bs.block(end,bytes(b-end)+bs.read_span(fw,b,t+h.count-b))
   seen.append(1)
  elif t==spec141.SPEC:
   assert h.count==4640
   dst+=bs.block(t,spec);seen.append(2)
  elif t==0x200e7c00:
   assert h.count==3680
   dst+=bs.block(t,pad(loc.jump(sw(CODE))));seen.append(3)
  elif base<=t<base+len(bank):
   assert t+h.count<=base+len(bank)
   if not skip:dst+=bs.block(t,flags=bs.FLAG_FILL,count=base+len(bank)-t);skip=True
  else:dst+=fw[h.offset:h.end]
 assert sorted(seen)==[1,2,3] and skip
 out=D._finish(dst)
 assert not any(bs.read_span(out,base,len(bank))) and len(out)<1048576
 print('old WAVE',b-a,'+ L1',len(bank),'CYCLE',len(v),'SPEC',len(spec),'retired',len(gap))
 print('DSP',len(out),'saved',len(old)-len(out),'room',1048575-len(out))
 (p/'final7.bin').write_bytes(out)
if __name__=='__main__':build()
