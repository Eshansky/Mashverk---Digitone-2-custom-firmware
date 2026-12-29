"""Run the note and lock-trig apply sites, 6 PG controls against free knobs for 640 ticks."""
from transmit146 import *
from unicorn.m68k_const import *
setupfx()
for t in range(2):
 call(env['select97'],snd(t),0,0)
 for p,n in enumerate((0xf0b0,0x0d8a,0xff00,0xf00f)):
  call(env['ext_set'],snd(t),16+p,n)
pg=[(2,16,0,127,1,7),(58,71,55,78,0,5),(0,0,0,127,1,7),(30,35,40,0,0,1)]
for j,vec in enumerate(pg):
 for k,v in zip((0,1,2,3,4,7),vec):assert setlane(0,j,k+2,v)
save()
initial=row(snd(0));work=0x41480000;fp=work+1024;evt=work+200
def hitstep(j,note):
 if j!=4:assert locklist(0,j)==[]
 put(evt+60,snd(0),0)
 put(evt+84,lst if j!=4 else 0)
 put(fp-36,evt)
 for reg,v in [(UC_M68K_REG_A0,evt),(UC_M68K_REG_A1,evt),(UC_M68K_REG_A7,sp),(UC_M68K_REG_D2,0),(UC_M68K_REG_D3,0),(UC_M68K_REG_A6,fp),(UC_M68K_REG_D6,0x400db092)]:u.reg_write(reg,v)
 if note:
  u.emu_start(0x40026bac,0x40026bb2,count=120000)
  assert u.reg_read(UC_M68K_REG_PC)==0x40026bb2 and not rd(sym['fxstate146'])
  u.emu_start(0x40026c24,0x40026c3e,count=120000)
  assert u.reg_read(UC_M68K_REG_PC)==0x40026c3e
 else:
  u.emu_start(0x4002663c,0x40026654,count=120000)
  assert u.reg_read(UC_M68K_REG_PC)==0x40026654
 assert rd(sym['fxstate146'])==(0 if j==4 else 159)
def play(j,note):
 hitstep(j,note)
 vec=pg[j] if j!=4 else [initial[i]>>8 for i in (10,12,11,15,14,8)]
 for k,v in zip((111,113,112,116,115,109),vec):val(1,k,v)
 a=[]
 for i in range(128):
  for t in (0,1):half(0x80005e60+348+146*t,0x4000)
  half(0x80005e60+34,3 if note and i==0 else 0)
  call(env['env_tick'])
  p,q=[r16(0x80005e60+348+146*t)for t in (0,1)]
  assert p==q,(i,j,p,q)
  a.append(p)
 print('step',j,'note',note,'gain',min(a),max(a),'unique',len(set(a)))
 assert row(snd(0))==initial
 return a
series=[play(j,int(j in (0,2,4)))for j in range(5)]
assert len(set(sum(series,[])))>5 and max(series[2])>min(series[2]) and all(min(q)==16384 for q in series[3:])
print('PASS Pulse Gate native note and lock-trig callers, 640 control frames, activation, reset on a note without a list')
