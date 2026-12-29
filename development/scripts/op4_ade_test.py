from op4_test import *
from dnfw.perc import guard as G
v=bytearray(patch)
v[:8]=bytes([7,0,1,0,64,100,64,1])
v[40:44]=bytes(4)
for i in range(4):v[8+8*i:16+8*i]=bytes([1,87,64,100 if i==0 else 0,3,0,0,i*40])
r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
h.mem.w.clear();h.set_mnm(6,[]);h._half(2,60<<8)
for i,(slot,*_) in enumerate(params):h._half(M.frame_offset(slot),packed(i,v))
for a,k in (h.words|h.mem.w).items():poke(r.state,a,k)
for a,k in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,k)
def f(a):return struct.unpack('<f',struct.pack('<I',word(r.state,a)))[0]
for b in range(15):
 r.state.pc_sw=dsp.PERC_SW
 poke(r.state,G.BLOCKS,b+1);poke(r.state,P.TRIG_WORD,int(b in (0,14))<<16);poke(r.state,P.TRIG_WORD+4,int(b==1))
 assert fx.run(r,100000,fx.Fixups(),[dsp.PING_SW])[0]=='stop'
 state=dsp.MNM_RENDER_DM+512
 env=[f(state+24*i+12) for i in range(4)]
 delay=[word(r.state,state+24*i+20) for i in range(4)]
 print(b,delay,env,flush=True)
 if b in (0,14):assert env==[0]*4 and delay==[16]*4
 if b==1:assert all(abs(x-16/36)<.0002 for x in env)
 if b==13:assert all(abs(x-i*40/127)<.0001 for i,x in enumerate(env))
