"""Compare the actual two packaged versions. Check the allowed change set."""
from candidate129 import *
from dnfw.mods import platform,bootscreen
from dnfw import bootanim
from brand146 import wordframe, FRAME_COUNT
older=p.parent/'mashverk148'
old=(p.parents[2]/'builds/HW146/Mashverk-1.0.0-DN2.syx').read_bytes()
assert hashlib.sha256(old).hexdigest()=='9298effbc6a6f9b730f561b32a63f51e858014df479125e469279f77e0d6ca02'
a,b=load(old).container,load(syx.read_bytes()).container
for i in [2,4,5,7,8]:assert a.find(i)==b.find(i),i
assert b.find(7).unpack()==dsp and (older/'final7.bin').read_bytes()==dsp
print('HW146 section identity 2,4,5,7,8 PASS. SHARC SHA256',hashlib.sha256(dsp).hexdigest())
c,d=platform.split(a.find(3).unpack());e,f=platform.split(b.find(3).unpack())
assert len(c)==len(e) and len(d)==len(f)
delta=[platform.BASE+j for j,(u,v) in enumerate(zip(c,e)) if u!=v]
assert all(any(off<=x<off+4 for off in (0x4012095c,0x4002e466)) for x in delta)
changed=[]
for (t,x),(u,y) in zip(d,f):
 assert t==u
 if x==y:continue
 if t==b'ANIZ':
    frames=bootanim.decode(y)
    assert len(frames)==FRAME_COUNT and all(wordframe(i,bootscreen)==frame for i,frame in enumerate(frames))
    assert x[:183]==y[:183] and len(bootanim.decode(x))==len(frames)
    changed.append('caption')
 else:
    assert t==platform.area.CODE
    first,second=map(platform.area.CodeChunk.unpack,(x,y))
    assert first.load==second.load==0x46860000 and first.bss+len(first.image)==second.bss+len(second.image)
    assert second.image==(p/'twin.bin').read_bytes()
    changed.append('receiver')
    print('Receiver',len(first.image),'->',len(second.image),'zero fill',second.bss)
assert sorted(changed)==['caption','receiver']
print('PASS same layout, UI code, guard, synths, DSP, 58 frames match, changed',changed,'main pointer deltas',list(map(hex,delta)))
print('Verified packaged HW147',hashlib.sha256(syx.read_bytes()).hexdigest())
