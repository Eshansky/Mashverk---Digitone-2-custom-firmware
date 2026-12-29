from paths129 import *
import bank_time as bt
d=Both();g,x=boot(d)
r=g.ask(1,b'')
assert r[:1]==b'+' and r.endswith(b'Digitone II\0')
send(g,x,'/TWIN/Test',em.fixture(242),False)
send(g,x,'/CYCLE/Test',wav(1)[1])
n=d.counts()
g,x=boot(d)
t,c=bt.banks(g.ask)
assert t[4]==t[5]==c[4]==1 and c[0]==6
bt.monitor(g.ask,bt.time.monotonic())
assert d.counts()==n
print('Read-only timer in emulated device PASS')
