from testcf145 import *
from unicorn.m68k_const import UC_M68K_REG_A1,UC_M68K_REG_D1,UC_M68K_REG_A2
from live136 import tables
print((y/'stage/SHA256SUMS').read_text())
tables();prep()
# Stock path must replay the overwritten instruction, with its flags.
for n in (-1,0,3):
 u.mem_write(evt,bytes(128));put(evt+32,n&0xffffffff)
 regs=[UC_M68K_REG_A0,UC_M68K_REG_A1,UC_M68K_REG_D0,UC_M68K_REG_D1,UC_M68K_REG_A7]
 init=[evt,0x12345,227,133,sp]
 for r,v in zip(regs,init):u.reg_write(r,v)
 target=0x4002656c if n>=0 else 0x4002657c
 u.emu_start(0x40026566,target,count=3000)
 init[2]=n&0xffffffff
 assert u.reg_read(UC_M68K_REG_PC)==target and [u.reg_read(r) for r in regs]==init
print('PASS inline & indexed non-BUS fallthrough + restored registers')
# Native lock write/list/load. Feed the resulting list into the actual IRQ handler.
src=(y.parent/'insert105/plock_next.py').read_text()
exec(src[src.index("def get16("):src.index("ids=[")])
lst=0x44644400
clear(tab);use(tab)
rows={1:{67:29,68:40,90:76,86:15,43:25},2:{67:77,68:21,90:55,86:111,43:116},3:{67:91,68:17,90:33,86:98,43:82},4:{67:14,68:35,90:39,86:78,43:61}}
for t,row0 in rows.items():
 for slot,v in row0.items():assert write(t,31,slot,v<<8)==1
clear(back);u.mem_write(tmp,bytes(26000));call(0x400de718,tmp,tab);call(0x400de51e,back,tmp);use(back)
for t,row0 in rows.items():
 half(snd(t)+20+2*69,64<<8)
 assert dict(locklist(t,31))=={s:v<<8 for s,v in row0.items()}
 u.mem_write(evt,bytes(128))
 put(evt+4,1);put(evt+16,t,1)
 put(evt+28,pat+27216,31);u.mem_write(pat+27216+31*6,bytes([t,31,61,120,0,0]))
 put(evt+44,snd(t));put(evt+56,0x681);put(evt+84,lst)
 u.reg_write(UC_M68K_REG_A0,evt);u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x40026566,0x40026e50,count=50000)
 assert u.reg_read(UC_M68K_REG_PC)==0x40026e50
u.mem_write(lst,bytes(1636))
a=tick()
for j,r in enumerate(a):
 row0=rows[j+1]
 assert [r[7],r[8],r[4],r[19]&127,r[3]]==[row0[67],row0[68],row0[90]*100,row0[86],row0[43]],r
print('PASS 4 native lists through serialization, indexed event, values copied, unchanged neighbors')
for j in range(1,5):hit(j,full=True)
assert all(r[7]==62 and r[4]==11000 and r[3]==64 for r in tick())
print('PASS next note clears locks')
for i in range(30):tick()
for t in range(1,5):
 for k,v in [(69,90),(71,6),(72,12),(73,0),(74,1),(81,7),(82,1),(83,10),(84,55),(85,4),(91,t%2),(92,1)]:half(snd(t)+20+2*k,v<<8)
 hit(t,full=True)
a=[tick() for _ in range(500)]
for j in range(4):
 vol=[r[j][4] for r in a];fr=[r[j][7]for r in a]
 print('ADSR' if not j%2 else 'AHD',vol[:6],max(vol),vol[-1],min(fr),max(fr))
 assert 0<vol[0]<max(vol) and vol[-1]==0 and len(set(fr))>2
print('PASS ADSR, AHD, filter envelope')
