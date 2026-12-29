"""Test the original ColdFire driver to command-register and USB chunk boundaries.
Only in-memory hardware models. No hardware port and no block devices."""
from test_rx import *
from survey import KEY,req,PAGES,FIRST,STOP
g=Rig(drivers=True)
u=g.u
u.mem_map(0xfc000000,0x100000)
# While no RTOS tasks contend, allow the lock, controller setup and wait calls to return.
for a in (0x400015a0,0x400016d2,0x401325e4,0x401326aa,0x4000141a):
    u.mem_write(a,b'\x4e\x75')
assert g.mem(0x4012c662,2)==bytes.fromhex('f468')
u.mem_write(0x4012c662,b'\x4e\x71') # cache push on coherent virtual RAM
g.wr(0x4461b6b4,1)
g.wr(0x446478d0,1)
h=[]
def command(u,access,addr,size,value,*_):
    assert size==4 and value==0x123a0036,hex(value)
    dst=g.rd(0xfc045770);start=g.rd(0xfc0cc008)
    assert dst==g.symbols['scratch'] and g.rd(0xfc0cc004)==(128<<16)|512
    assert FIRST<=start<STOP and start%128==0
    h.append(start)
    u.mem_write(dst,b'\xff'*64512+bytes(512)+b'S'+bytes(511))
u.hook_add(uc.UC_HOOK_MEM_WRITE,command,begin=0xfc0cc00c,end=0xfc0cc00c)
pieces=[]
def usb(u,pc,*_):
    sp=u.reg_read(K.UC_M68K_REG_A7)
    count,src,port=struct.unpack('>III',g.mem(sp+4,12))
    assert port==2 and 1<=count<=144
    x=g.mem(src,count)
    if x[0]==0xf0:g.sent.append(b'')
    g.sent[-1]+=x
    pieces.append(count)
u.mem_write(0x401231a4,b'\x4e\x75')
u.hook_add(uc.UC_HOOK_CODE,usb,begin=0x401231a4,end=0x401231a4)
assert g.ask(0x7c,req(0xffffffff))==b'\1'+req(0xffffffff)+be(48340992,PAGES) and not h
for page in (0,1,PAGES//2,PAGES-1):
    a=g.ask(0x7c,req(page))
    assert a==b'\1'+req(page)+be(48340992,PAGES,FIRST+page*128,1,126,1),a
assert not g.ask(0x7c,KEY+be(PAGES))[0]
print("Emulated eSDHC. Original driver issued only CMD18, sectors",list(map(hex,h)), "128 sectors per command. PASS")
assert h==[FIRST,FIRST+128,FIRST+128*(PAGES//2),STOP-128]
pieces.clear()
check(g)
assert len(h)==4 and max(pieces)==144
print('Stock USB writer, subpackets', len(pieces), 'max length',max(pieces), 'No eMMC command during sample operations. PASS')
