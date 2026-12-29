"""Exercise the real packed draw code on all track numbers. Monitor the framebuffer limits."""
from pathlib import Path
from artwork import manifest,decode
exec(Path(__file__).with_name('ui.py').read_text().split("show('pg');press(yes)")[0])
from hashlib import sha256
print('Image',sha256(file.read_bytes()).hexdigest())
first,after=c+32,c+1056
u.mem_write(first-12,b'LEFT_PANE_01')
u.mem_write(after,b'RIGHT_PANE02')
def shot():
 frame={(x,63-j)for x,j in pixels(handler())}
 assert bytes(u.mem_read(first-12,12))==b'LEFT_PANE_01' and bytes(u.mem_read(after,12))==b'RIGHT_PANE02'
 return frame
q=decode(manifest['data'][0][1])
r=decode(manifest['states'][0][0][1])
titles=set()
for tr in range(16):
 u.mem_write(0x42431a6c,bytes([tr]))
 before=row(snd)
 assert shot()==q
 press(yes)
 firstshot=shot()
 assert {(x,z) for x,z in firstshot^r if z>=7}==set()
 titles.add(frozenset((x,y) for x,y in firstshot if y<7))
 press(no)
 assert shot()==q and row(snd)==before
assert len(titles)==16,len(titles)
print('16 track headers, 48 intact frame guards and no FX parameter changes on open/cancel PASS')
sy=json.loads((y/'cf/hw41/symbols.json').read_text())
sy0=json.loads((y.parent/'icons113/cf/hw41/symbols.json').read_text())
cf0=platform.split((y.parent/'icons113/cf/cf.bin').read_bytes())[1]
img=next(z.image for _,v in cf0 for z in [platform.area.CodeChunk.unpack(v)] if z.load==0x46ac0000)
def prev_addr(k):return sy0[k]-0x46ac0000
changed=set()
for i,k in enumerate(('PERC','OP-4','WAVE','CHIP','CZ','WEST','SNARE','METAL','EP-73','KICK','TWIN','MIDI')):
 if any(bytes(u.mem_read(sy[key]+i*n,n))!=img[prev_addr(key)+i*n:prev_addr(key)+(i+1)*n] for key,n in [('msi_w',1),('msi_h',1),('msi_bits',176)]):changed.add(k)
assert changed=={'CZ','WEST'},changed
print('Ten remaining icons and dimensions byte-for-byte unchanged PASS')
