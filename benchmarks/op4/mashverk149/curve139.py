from pathlib import Path
exec(Path(__file__).with_name('panels138.py').read_text().split('for k in (6,7,8):')[0])
press(yes)
for _ in range(9):press(up)
for _ in range(8):press(down)
press(yes)
assert ids()==[402,404,405,408,403,407,406,409]
def rat(n):
 setval(403,n);assert (row(snd)[9]&127)==n
 return {(x,h) for x,h in pixels(handler()) if 22<=x<=44 and 6<=h<=24}
frames={}
for n in range(128):
 q=10+(60*n+63)//127
 glyph=rat(n)
 assert len(glyph)>50 and len(glyph)<130
 if q in frames:assert frames[q]==glyph
 frames[q]=glyph
print('Ratios',len(frames),'distinct',len(set(map(frozenset,frames.values()))))
assert len(frames)==len(set(map(frozenset,frames.values())))==61
for q in [10,15,17,28,40,56,60,70]:
 print(q,len(frames[q]))
active=[10,13,15,20,25,30,40,48,50,60,65,70]
import zlib
def chunk(k,d):return struct.pack('>I',len(d))+k+d+struct.pack('>I',zlib.crc32(k+d))
a=set()
for i,q in enumerate(active):
 for x,h in frames[q]:a.add((x-22+26*(i%6),24-h+21*(i//6)))
W,H,S=154,40,6
data=b''.join((bytes(1)+b''.join(bytes([250 if (x,h) in a else 16])*S for x in range(W)))*S for h in range(H))
(y/'RAT139.png').write_bytes(bytes.fromhex('89504e470d0a1a0a')+chunk(b'IHDR',struct.pack('>IIBBBBB',W*S,H*S,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
print("PASS ratio art 128 raw values, 61 distinct frames")
