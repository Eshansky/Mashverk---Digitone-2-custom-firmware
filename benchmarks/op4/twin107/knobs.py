from lab107 import *
src=Path('scripts/panel48.py').read_text().split('total=0')[0].replace("Path('../benchmarks/op4/hw41/symbols.json')","(y/'cf/hw41/symbols.json')")
exec(src)
ty=15;slots=dr.slots;oid=dr.ids
u.mem_write(snd+222,bytes([ty]));call(sy['wr_names'])
for j in (1,5):
 for x in range(128):
  for d in (-1,1):
   got=turn(j,x<<8,d);assert got==min(127,max(0,x+d))*256,(j,x,d,got)
for j in (7,):
 for x in (0,64,127):
  for d in (-1,1):assert turn(j,x<<8,d)==(127 if d>0 else 0)*256
event(17,1)
for j in (1,5):
 for x in range(128):
  for d in (-1,1):assert turn(j,x<<8,d)==(127-x)*256
for j in (0,4):
 for x,up,down in ((67,76,64),(64,76,52),(61,64,52)):
  assert turn(j,x<<8,1)==up*256 and turn(j,x<<8,-1)==down*256
event(17,0)
print('SMP +/- 64, FUNC reverse both, two octave snaps, loop toggle PASS')
src=Path('scripts/ep49_frame.py').read_text()
exec(src[src.index('mirror='):src.index('N=w.count')])
for x in range(128):
 vals=[int(v*256) for v in (x+.25 if x<127 else x,127-x,x,x,x,127-x,x,127*(x%2))]
 for j,val in enumerate(vals):call(0x40037b74,ps,oid[j],val,0,0,1,1)
 data=frame()
 for j,val in enumerate(vals):assert data[slots[j]-25]==val,(x,j,data[slots[j]-25],val)
print('Set -> actual frame: 8 x 128 values PASS')
