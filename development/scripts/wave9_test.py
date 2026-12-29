from wave_test import *
import sys
anchors=[0,18,36,54,72,90,108,127]
def run(tag,items):
 changes=[]
 for v in items:
  x=w.defaults.copy();x[0]=v;x[22]=0
  if tag=='open':
   x[2]=x[6]=127
   x[7]={36:72,54:88,72:67}.get(v,36)
  changes.append(x)
 rows=[]
 def capture(st):
  def val(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  r=[val(64+i)*val(39) for i in range(32)]
  assert all(map(math.isfinite,r)) and .01<max(map(abs,r))<4,(tag,len(rows),r)
  rows.append(r)
  if len(rows)%8==0:print(tag,len(rows),flush=True)
 x,steps=play(mem,changes[0],len(changes),changes=changes,capture=capture)
 assert len(set(map(tuple,rows)))==len(rows)
 (out/'hw9'/f'{tag}.json').write_text(json.dumps(rows))
 print(tag,max(steps))
if sys.argv[1]=='open':run('open',anchors)
else:run('sweep',list(range(128)))
