from compare116 import *
import candidate116 as fw
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
import struct
first,second=new(),chosen()
cp1,cp2=capture(first),capture(second)
mem=second.s.mem
home=p.parent/'resources113a'
marks={a:0x3dabcdef for pa,pb in [(0x2e5248,0x2e5400),(0x200ac8c0,0x200ac900),(0x200adc60,0x200adf80),(0x200e9090,0x200e9400)] for a in range(pa,pb,4)}
assert all(not mem.r(a) for a in marks)
for a,v in marks.items():mem.w(a,v)
src=(home/'route_compare.py').read_text()
hist=[]
exec(src[src.index('stream=list'):src.index(' frame=f.to_bytes()')]+"""
 frame=setup(f,i).to_bytes()
 a=meter(first,frame);b=meter(second,frame)
 hist.append([cycles(a),cycles(b),*a,*b])
 main,tracks=verify(first,second,cp1,cp2)
 for j,row in enumerate(tracks):
  if np.any(row):seen.add(t[j])
 assert all(mem.r(a)==v for a,v in marks.items()),i
""")
assert len(seen)==15
print('All legacy 15 engines incl TWIN, 160 blocks bit identical. L1/L2 scratch isolation PASS.')
print('avg',np.mean(hist,axis=0).round(1),'peak',np.max(hist,axis=0)[:2])
