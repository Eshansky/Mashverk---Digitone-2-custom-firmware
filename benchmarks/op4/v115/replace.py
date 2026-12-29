from bankemu import *
d=Disk();mark(d)
g=Emu(d,real=True);g.boot()
for label,x in [('ONE',fixture(8064)),('REMOVE',fixture(10064)),('TWIN-TEST',fixture(6000))]:
 upload(g,x,('/'+label+'\0').encode())
prev=fixture(6000)
assert g.ask(0x20,b'/REMOVE\0')==b'\1'
n=len(d.w)
for bad in ['00-ONE','01-','64-X','01-TWIN-TEST','03-ONE','03-twin-test','65-TEST','ab-ONE','-1-ONE','03-x/TWIN-TEST','02-REMOVE','02-TWIN-TEST','03-/TWIN-TEST']:
 assert not g.ask(64,be(4064)+b'/TWIN-REPLACE-'+bad.encode()+b'\0')[0],bad
assert n==len(d.w);fetch(g,b'/TWIN-TEST\0',prev)
print('13 missing, out-of-range, wrong name, wrong slot and malformed replacements refused with zero writes PASS')
p=b'/TWIN-REPLACE-03-TWIN-TEST\0'
x=fixture(24064)
assert not g.ask(34,p)[0]
t=reserve(g,p,x);assert g.ask(70,block(t,x[:128]))[0]
assert not g.ask(65,be(t,len(x)))[0]
assert len(d.w)==n;fetch(g,b'/TWIN-TEST\0',prev)
upload(g,x,p)
assert g.ask(34,p)[0]==0 and g.ask(34,b'/TWIN-TEST\0')[0]
fetch(g,b'/TWIN-TEST\0',x)
assert all((a-FIRST)//2048==2 for a,l in d.w[n:])
g=Emu(d,real=True);assert g.boot()[:2]==(4,2)
assert g.ask(124,STATUS)[45:]==be(5,0)
fetch(g,b'/ONE\0',fixture(8064));fetch(g,b'/TWIN-TEST\0',x)
print('03 held across 02 empty, readback, incomplete upload abort and cold recovery PASS')
