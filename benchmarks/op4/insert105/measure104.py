from release97 import *
import sys
y=TEST
if CANDIDATE.exists():assert load(CANDIDATE.read_bytes()).container.find(7).unpack()==(OUT/'op4.bin').read_bytes()
sys.path.insert(0,str(y.parent/'anlg96'))
s=(y.parent/'anlg96/frame.py').read_text()
s=s.replace("out/'op4.bin'","out/'cf/op4.bin'").replace("ver=sys.argv[1]","ver='96'").replace('if n==1:np.savez','if False:np.savez').replace('hw=ver,','hw=105,machine=kind,')
# Start on a committed control frame. Instantiate the delay read and write banks
# as already primed in this timing test; test live acquisition separately.
s=s.replace('  r=m4.unpack_call',"""   if kind==1:f.param(t,65,0xff53)
   elif kind>=2:
    cfg=values[kind]
    tag=0x4100|((kind-2)<<12)
    phase=(b+7)%8
    f.param(t,65,tag|(phase<<9)|cfg[(phase+7)%8])
    if not b:
     def put(k,v):wr(state,0x200de000+t*256+4*k,v)
     put(0,tag);put(1,tag|0xe00);put(2,1)
     for j in range(8):
      put(3+j,cfg[(j+7)%8]);put(11+j,cfg[j])
     put(19,0x3f800000);put(29,734357+t)
     if kind>=4:put(24,1);put(25,131072);put(26,320);put(36,1)
   else:f.param(t,65,0)
  r=m4.unpack_call""")
s=s.replace('  cut=rd(r,G.SKIPMASK)',"""  if kind>=2:
   for j in range(n):
    assert rd(r,0x200de000+256*j+8)==1
    assert rd(r,0x200de000+256*j+80)==0x3f800000
  cut=rd(r,G.SKIPMASK)""")
s=s[:s.index('for n in ([int(x)')]+'''
values={2:[91,88,42,57,80,20,64,127],5:[10,33,64,28,0,1,100,127]}
for n in [int(sys.argv[1])]:
 for kind in [int(j) for j in sys.argv[2:]] or [0,2,5,1]:
  for amt in ([0,127] if n==16 else [0]):run(n,amt)
undo()
print("PASS")
'''
s=s.replace('clock=st[2]+ec.MEM_SCALE','print(dict(ins=st[2],L1=counts["L1"],L2=counts["L2"],DDR=counts["DDR"]));clock=st[2]+ec.MEM_SCALE')
exec(compile(s,'cost105.py','exec'))
