"""Execute the guard prologue of HW87 with explicit SHARC clock histories."""
import synth_lab as lab
from synth_lab import load, sharcldr, sharc_run, hashlib
from dnfw.perc import guard as G
from dnfw.image import bootstream
from dnfw.waverider import dsp
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke,word
from verify87 import CANDIDATE,SHA
fx.bind('../emulator/digikit-6f812e9/tools')
assert __debug__
data=CANDIDATE.read_bytes()
assert hashlib.sha256(data).hexdigest()==SHA
stream=load(data).container.find(7).unpack()
code=bootstream.read_span(stream,dsp.PERC_L2_LOAD,65348)
start=bytes.fromhex('08102d003ce109102d0004e008112d0004e0')
end=bytes.fromhex('800f000000112d00d4e008102d0000e008112d00d8e0')
assert code.count(start)==code.count(end)==1
begin=dsp.PERC_SW+code.index(start)//2
stop=dsp.PERC_SW+code.index(end)//2
mem=sharcldr.LoadedMemory.from_stream(stream)
fix=fx.Fixups()
fix.hooks={}
P=666667
mask=0xffffffff
calls=0
def fresh():
 return sharc_run.Runner(mem,begin,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
def tick(r,mark,after,own):
 global calls
 for a,v in [(G.MARK0,mark),(G.MARK,mark+2350),(G.AFTER,after)]:
  poke(r.state,a,v&mask)
 r.state.pc_sw=begin
 status,pc,count=fx.run(r,250,fix,[stop])
 assert status=='stop',(status,pc,count)
 poke(r.state,G.OURS_END,(mark+2350+own)&mask)
 calls+=1
 return tuple(word(r.state,k) or 0 for k in (G.LIMIT,G.TAIL))
def cold(p):
 return min(288000,p-p//10-312000) if 600000<=p<=733000 else 288000
for p in (0,42,599999,600000,620000,655359,666666,666667,666668,700000,733000,733001,999999,0xfffa0000):
 for stale in (0,123456,0xfffe0000):
  r=fresh()
  assert tick(r,p,stale,155000)==(cold(p),0),(p,stale)
print('Cold entry, stale AFTER and rejected periods PASS')
for tail in (0,1,160000,320000,339943,450000,458333,470000):
 r=fresh()
 now=P
 after=0xffffff00
 assert tick(r,now,after,155000)==(288000,0)
 now+=P;after+=155000+tail
 accepted=tail if 0<tail<P//2+P//8+P//16 else 0
 eased=accepted-accepted//4096
 predicted=min(401040,max(P-P//10-eased,P//4)) if eased else 288000
 assert tick(r,now,after,100000)==(predicted,eased),(tail,predicted,eased)
print('Partial samples, AFTER wraparound, first valid tail and normal ceiling PASS')
for offset in (0,0xffd00000):
 r=fresh()
 prior=offset
 if prior:poke(r.state,G.PREV,prior)
 after=0
 for i in range(6):
  prior+=P
  assert tick(r,prior,after,175000)==(288000,0)
 for delta in (10000,175000,175000+501000):
  prior+=P;after+=delta
  assert tick(r,prior,after,175000)==(288000,0)
 prior+=P;after+=175000+339943
 first=339943-339943//4096
 assert tick(r,prior,after,175000)==(P-P//10-first,first)
 prior+=2*P
 assert tick(r,prior,after,175000)==(P-P//10-first,first)
 prior+=P
 eased=first-first//4096
 assert tick(r,prior,after,175000)==(P-P//10-eased,eased)
print('Repeated no idle, invalid tail, timer wrap, first good measurement, late frame, decay PASS')
print('SHARC guard',hex(begin),hex(stop),calls,'calls PASS',SHA)
