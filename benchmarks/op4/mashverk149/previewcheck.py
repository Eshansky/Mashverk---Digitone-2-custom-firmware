"""Exercise the preview cache on the simulated Transfer and +Drive paths."""
from paths129 import *
d=Both();g,x=boot(d)
def test(g,x,j):
 tag,buf=wav(j);check(x,j-1,int(tag[6:11]),buf)
 table=np.frombuffer(buf[64:],dtype='>i2').reshape(-1,2048)
 y=((table[:,np.arange(24)*2048//24].astype(np.int32)+32768)>>12)
 expected=((y[:,::2]<<4)|y[:,1::2]).astype('u1').tobytes()
 actual=g.mem(0x468d3000+768*(j-1),len(expected))
 assert actual==expected,(j,actual[:12],expected[:12])
 print(tag,len(table),'frames PCM and preview PASS')
for j in (1,2,52,128):
 tag,buf=wav(j);send(g,x,'/CYCLE/'+tag,buf);test(g,x,j)
n=d.counts()
g,x=boot(d)
assert n==d.counts()
for j in (1,2,52,128):test(g,x,j)
for off,size,name in [(0x468d3000,98304,'previews'),(0x468a0000,9216,'directory')]:
 (p/(name+'.bin')).write_bytes(g.mem(off,size))
print('Transfer, virtual reboot, unchanged drive PASS')
