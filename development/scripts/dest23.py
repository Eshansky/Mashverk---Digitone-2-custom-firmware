from op4_coldfire import *
import west_layout,wave_layout,cz17_layout,chip_layout
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
def run(start,end):
 u.emu_start(start,end,count=500)
 assert u.reg_read(UC_M68K_REG_PC)==end,hex(u.reg_read(UC_M68K_REG_PC))
def masks(rec):
 fp=0x80060000
 u.reg_write(UC_M68K_REG_A7,sp)
 u.reg_write(UC_M68K_REG_A6,fp)
 u.reg_write(UC_M68K_REG_D3,rec)
 run(0x400672da,0x4006732e)
 shown=rd(fp-28)
 put(sp,0,0,rec,0,256)
 run(0x40039a98,0x400399e0)
 knob=rd(sp+16)
 print('rec',rec,'screen',hex(shown),'encoder',hex(knob))
 return shown,knob
for rec,mask in [(78,0x1e00),(88,0xe00),(98,0x600),(324,0x200)]:
 assert masks(rec)==(mask,mask)
import drum_layout
for ty,layout,n in [(7,wave_layout,22),(8,chip_layout,32),(9,cz17_layout,40),(10,west_layout,32)]+[(k,drum_layout,drum_layout.count(k)) for k in (5,11,12)]:
 u.mem_write(0x42431a6c,bytes([12]))
 u.mem_write(kit+52+12*1163+222,bytes([ty]))
 call(sy['wr_names'])
 dst=[]
 for slot in range(25,65):
  rec=call(0x400dc02a,slot,ty,6)
  if call(rd(0x40039572),rec)&512:dst.append(rec)
 assert len(dst)==n
 v=0x80061000
 put(v,v+12,v+12+4*(n+2),v+512,19,*dst,57)
 call(sy['op_sort'],v)
 actual=[rd(v+16+4*j) for j in range(n)]
 assert layout.ids[:n]==actual
 print(ty,n,[bytes(u.mem_read(rd(0x468fffcc+id*60+48),8)).split(b'\0')[0].decode() for id in actual])
# Reproduce HW22 with the two versions' modal code and flags, same emulated RAM.
old=load(Path('../builds/HW22/DN2-MINI-HW22-OS1.11.syx').read_bytes())
original=platform.split(old.container.find(3).unpack())[0]
pc=0x40067320
u.mem_write(pc,bytes(original[pc-0x40000400:pc-0x40000400+14]))
u.ctl_remove_cache(pc,pc+14)
assert masks(324)==(0,512)
print("Reproduced HW22 mismatch")
