from op4_coldfire import *
from unicorn import UC_HOOK_CODE
old=load(Path('../builds/HW41/DN2-HW41-OS1.11.syx').read_bytes())
assert Path('../benchmarks/op4/op4.bin').read_bytes()==fw.container.find(7).unpack()
def parts(f):
 base,cs=platform.split(f.container.find(3).unpack())
 return base,{platform.area.CodeChunk.unpack(v).load:v for t,v in cs if t==platform.area.CODE},[(t,v) for t,v in cs if t!=platform.area.CODE]
a,b,c=parts(old);x,y,z=parts(fw)
last=load(Path('../builds/HW43/DN2-HW43-OS1.11.syx').read_bytes())
m,n,o=parts(last)
assert o==z and n.keys()==y.keys()
diff=[hex(i+0x40000400) for i in range(len(x)) if m[i]!=x[i]]
print(diff)
for k in n:
 if n[k]!=y[k]:
  a1,a2=[platform.area.CodeChunk.unpack(r[k]).image for r in (n,y)]
  print(hex(k),len(a1),len(a2),[(hex(i+k),v,w) for i,(v,w) in enumerate(zip(a1,a2)) if v!=w][:12])
assert n[0x46900000]==y[0x46900000]
print("Parameter table unchanged")
table=0x46900000
prev=platform.area.CodeChunk.unpack(b[table]).image
fixed=platform.area.CodeChunk.unpack(y[table]).image
assert prev[:320*60]==fixed[:320*60]
obj=0x80020000;vt=obj+256;buf=obj+1024
put(obj,vt);put(vt+36,obj+512);put(obj+512,0x70014e75)
def format_one(v):
 u.mem_write(buf,bytes(64))
 call(0x40036692,obj,331,v<<8,buf)
 return bytes(u.mem_read(buf,64)).split(b'\0')[0]
u.mem_write(table,prev)
try: format_one(0x37)
except Exception:
 assert u.reg_read(UC_M68K_REG_PC)==0x4d4f4420
 print('HW41 DAMP reproduced P4D4F4420')
else:raise AssertionError
u.mem_write(table,fixed)
for v in range(128):
 out=format_one(v)
 assert out.strip()==str(v).encode(),(v,out)
print('HW44 DAMP 128 real formatter calls OK')
# Stock cell, simulated page object and canvas. Stop at the photographed
# return PC immediately after the indirect formatter call.
page=obj+2048
put(page,page+256)
put(page+256+0xc4,page+512)
u.mem_write(page+512,b'\x20\x3c'+struct.pack('>I',obj)+b'\x4e\x75')
put(vt+0x5c,0x40036692)
def cell(i,v):
 put(sp,0x80001000,page,0,0,0,i,v<<8,0,0,0,1,0)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x4006448a,0x400645ce,count=50000)
 assert u.reg_read(UC_M68K_REG_PC)==0x400645ce
 return bytes(u.mem_read(sp-16,16)).split(b'\0')[0]
u.mem_write(table,prev)
try:cell(331,55)
except Exception:
 assert u.reg_read(UC_M68K_REG_PC)==0x4d4f4420
 assert rd(u.reg_read(UC_M68K_REG_A7))==0x400645ce
 print('HW41 return PC matched')
else:raise AssertionError
u.mem_write(table,fixed)
for v in range(128):
 desc=call(0x400c24b0,6)
 i=rd(desc+8+6*4)
 assert i==331
 out=cell(i,v)
 assert out.strip()==str(v).encode(),(v,out)
print('HW44 LPG cell passed 128 values')
for i in range(321,331):
 assert bytes(u.mem_read(rd(0x468fffcc+i*60+44),8))==b'MOD ENV\0'
for k in range(8):
 i=rd(desc+8+4*k)
 for v in (0,64,127):
  print(k,i,v,cell(i,v))
print('LPG 8 cells OK')
