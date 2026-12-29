from bankemu import *
d=Disk();mark(d)
g=Emu(d);assert g.boot()[:2]==(4,2)
x=fixture(480064);n=CAP//len(x);rem=CAP-n*len(x)
for i in range(n):
 y=x[:80]+be(i)+x[84:]
 upload(g,y,('/long%d\0'%i).encode())
 if i%5==0:print('clips',i+1)
assert not g.ask(64,be(len(x))+b'/too-big\0')[0]
upload(g,fixture(rem),b'/last\0')
assert not g.ask(64,be(66)+b'/extra\0')[0]
content=g.mem(BANK,CAP);digest=hashlib.sha256(content).hexdigest()
del g;gc.collect()
g=Emu(d)
r=g.boot();assert r[:2]==(4,2) and r[4]==n+1 and r[6]==CAP,r
assert g.mem(BANK,CAP)==content and not g.ask(64,be(66)+b'/extra\0')[0]
assert g.ask(5)[1:9]==bytes(8)
print('Full bank,',n,'x 5 seconds +',rem,'bytes; all',CAP,'bytes exact',digest,'no write on reboot PASS')
