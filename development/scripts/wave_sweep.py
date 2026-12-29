from wave_test import *
import sys
dest=out/sys.argv[1]
bank={}
for mix in (0,80):
 changes=[];names=[]
 for j in range(8):
  for v in (0,32,64,96,127):
   x=w.defaults.copy();x[22]=mix;x[j]=v;changes.append(x);names.append(f'{mix}-{j}-{v}')
 def capture(st):
  def val(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  name=names.pop(0)
  row=[val(64+i)*val(39) for i in range(32)]
  assert all(map(math.isfinite,row)) and max(map(abs,row))>0,name
  bank[name]=row
  if name.endswith('-127'):print(name,round(max(map(abs,row)),4),flush=True)
 x,steps=play(mem,changes[0],len(changes),changes=changes,capture=capture)
 for i in range(40):
  name=list(bank)[-40+i]
  if mix:assert bank[name]==bank['0'+name[2:]]
 (dest/f'pcm{mix}.json').write_text(json.dumps(x))
 (dest/'sweep.json').write_text(json.dumps(bank))
