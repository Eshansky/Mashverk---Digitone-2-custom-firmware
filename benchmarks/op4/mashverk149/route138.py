from pathlib import Path
exec(Path(__file__).with_name('control136.py').read_text().split('a=step()')[0])
def group(t,mask):
 a=mask&255;b=mask>>8
 u.mem_write(snd(t)+86,bytes([71,66,33,a,(a+17*b+53)&127,b]))
def check(f,expected):
 assert f[22]==np.bitwise_or.reduce(list(expected.values())),(hex(f[22]),expected)
 assert len(pair(f))==2*len(expected)
 for i in pair(f):
  tag=f[84+i*73:84+(i+1)*73];t=f[1325+i]
  assert t in expected
  assert tag[35]==0x4752 and not ((1<<(tag[32]>>11))&int(tag[34]))
  assert int(tag[34])|(1<<(int(tag[32])>>11))==expected[t]
  assert (tag[36]&15) in pair(f) and (tag[36]&15)!=i
group(1,65535);machine(4,4);source(1,3)
check(step(),{1:65535-2-16})
machine(2,19);source(2,3);visit();group(1,0x8016);group(2,0x223)
check(step(),{1:0x8008,2:0x229})
source(1,15);check(step(),{1:0x8000,2:0x229})
source(1,4);check(step(),{1:0x8000,2:0x229})
source(1,8);check(step(),{1:0x8100,2:0x229})
u.mem_write(snd(1)+90,b'\xfe')
check(step(),{1:0x0100,2:0x229})
print('PASS multi-BUS, valid sources, duplicate/invalid SRC, stale marker fallback')
