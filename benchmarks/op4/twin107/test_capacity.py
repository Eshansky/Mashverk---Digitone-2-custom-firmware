from test_rx import *
g=Rig()
x=fixture(480064)
count=CAP//len(x)
for j in range(count):
    upload(g,x,('/sample%d\0'%j).encode())
    if j%5==0:print('Full-length clips',j+1,flush=True)
remaining=CAP-count*len(x)
assert g.ask(5)==b'\1'+be(0,remaining,0,CAP)
assert not g.ask(0x40,be(len(x))+b'/wontfit\0')[0]
upload(g,fixture(remaining),b'/last\0')
assert g.ask(5)[1:9]==bytes(8)
assert not g.ask(0x40,be(66)+b'/over\0')[0]
assert g.mem(BANK,CAP)==x*count+fixture(remaining)
assert not g.disk
print('Pool exactly full:',count,'x 5s +',remaining,'bytes. RAM guard bytes intact, no MMC access, no wrap. PASS')
