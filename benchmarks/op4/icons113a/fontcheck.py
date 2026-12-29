from names import *
assert file.exists()
print('UI from',hashlib.sha256(file.read_bytes()).hexdigest())
def draw(r):
 u.mem_write(c+32,bytes(1024))
 u.mem_write(0x80065500,r+b'\0')
 call(sy['line111'],c,39,24,0x80065500,len(r),84)
 frame={(x-39,z-24) for x in range(128) for z in range(64) if rd(c+32+8*x+4*(z//32))&(1<<(31-z%32))}
 assert all(0<=x<84 and -1<=z<6 for x,z in frame),(r,frame)
 return frame
def shift(p,d):return {(x+d,y)for x,y in p}
def put_name(s):
 slot(64,s)
 n=call(sy['name110'],64,0x80065500)
 return bytes(u.mem_read(0x80065500,n))
# Calibrate expected horizontal advance from native ASCII-only renderings
ref=draw(b'A');assert max(x for x,z in ref)==2
ref_w=lambda p:max(x for x,z in p)-2
ru=put_name('Шорох')
ru_only=draw(ru)
suffix=draw(b' 05')
assert draw(ru+b' 05')==ru_only|shift(suffix,30)
for i in range(32,127):
 v=bytes([i]);d=ref_w(draw(v+b'A'))
 assert d<=6
 assert draw(v+ru+v)==draw(v)|shift(ru_only,d)|shift(draw(v),d+30),(i,d)
for i in range(128,161):
 v=bytes([i])
 assert len(draw(v*14))==len(draw(v))*14>0
 for j in (b'Z',b'fg',b'I.',b' #f'):
  vj=draw(v+j)
  assert vj==draw(v)|shift(draw(j),6)
for r in ['Шорох 05','Hi-Hat лёд 12','ЁЖ 02 #34','Кик-lp_s', 'ШИМ23ШИМ45','1Ё2Ё3Ё4Ё5Ё6Ё7Ё','6Ъ🐬Тема']:
 draw(put_name(r))
print('Native metrics for all 95 printable ASCII characters, 33 Russian capitals, mixed text spacing and 14-cell boundaries PASS')
