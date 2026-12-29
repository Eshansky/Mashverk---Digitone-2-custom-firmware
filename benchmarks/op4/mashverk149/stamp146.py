"""Exercise the image decoder in the packaged ColdFire code with a mock panel."""
from lab97 import *
from dnfw.mods import bootscreen as b,platform as plat
from dnfw import bootanim
from brand146 import FRAME_COUNT,wordframe
from mashmark import version,ink
print((y/'stage/SHA256SUMS').read_text().strip())
img=fw.container.find(3).unpack()
for pc,data in plat.runtime(img):u.mem_write(pc,bytes(data))
spec=b.SPEC
pc=spec['intro_va']
assert rd(pc+2)==spec['stamp']
expect=[wordframe(f,b) for f in range(FRAME_COUNT)]
assert bootanim.decode(dict(plat.split(img)[1])[b'ANIZ'])==expect
assert len(set(expect))==FRAME_COUNT and all(ink(j)&{(x,y0) for x in range(128) for y0 in range(52,64)}==version for j in range(FRAME_COUNT))
guard=0x44b00000
put(spec['source_data_ptr'],guard+128)
u.mem_write(guard,b'\x96'*1280)
# Stub panel initialization and blit calls only in this isolated emulator.
u.mem_write(pc+8,bytes.fromhex('4fef003c4e75'))
for a in (0x40114d94,0x401157fc):u.mem_write(a,bytes.fromhex('4e75'))
print(hex(pc),spec['intro_stock'])
frames=[]
def verify(uc,a,*args):
 k=uc.reg_read(UC_M68K_REG_D3)
 frames.append(k)
 assert bytes(uc.mem_read(guard+128,1024))==expect[k]
 assert bytes(uc.mem_read(spec['zst']+16,1024))==expect[k]
u.hook_add(UC_HOOK_CODE,verify,begin=spec['aniz_drawn'],end=spec['aniz_drawn'])
for j in range(175):
 call(pc,j,0,0x44b00500)
 assert frames[-1]==j%FRAME_COUNT
assert bytes(u.mem_read(guard,128))==bytes(u.mem_read(guard+1152,128))==b'\x96'*128
print('PASS all',len(frames),'frame times,',len(set(frames)),'distinct bitmaps, version fixed, bounds intact')
