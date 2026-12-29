"""Derive the shared tables from HW81. Only cost records from the identical image are eligible."""
from pathlib import Path
import hashlib,json,sys
D=Path('../builds/HW82/checks')
A=Path('../builds/HW81/checks')
BASE='44a40f66bf9b6da25bc0932ccd76aacada57b3b1781336a92879b2b1f394b96d'
def rows(f):
 return [json.loads(x) for x in f.read_text().splitlines() if x.startswith('{')]
def calibrate():
 assert hashlib.sha256(Path('../builds/HW81/DN2-HW81-OS1.11.syx').read_bytes()).hexdigest()==BASE
 key='DSP '+hashlib.sha256(Path('../backups/pre-hw82/op4.bin').read_bytes()).hexdigest()
 sets=[A/'stress81.log']+[D/f'heavy-{k}.log' for k in range(5,15)]
 costs={i:{} for i in range(5,15)}
 def add(i,costs_in_set,tag):
  d=costs[i]
  d[tag]=max(d.get(tag,0),max(costs_in_set))
 for f in sets:
  assert f.read_text().splitlines()[0]==key
  for x in rows(f):
   assert len(x['costs'])==(40 if f==sets[0] else 112)
   add(x['ty'],x['costs'],'stress' if f==sets[0] else 'extended')
 for a,tag in [(A,'poly'),(D,'dense')]:
  logs=sorted(a.glob('81-*-*.log'))
  if tag=='dense': logs=[p for p in logs if '-dense-' in p.name]
  assert len(logs)==(14 if a==A else 16),(tag,len(logs))
  for f in logs:
   lines=f.read_text().splitlines()
   assert BASE in lines[0] and lines[-1]=='DONE',str(f)
   for x in rows(f):
    for slot,cost,skip in x['measured']:
     if not skip:add(x['types'][slot],[cost],tag)
 for k,rec in costs.items():
  assert len(rec)==4,(k,rec)
 return costs
if __name__=='__main__':
 costs=calibrate()
 peaks={t:max(v.values()) for t,v in costs.items()}
 for t,v in costs.items():
  w=(peaks[t]*5+3)//4
  print(t, list(v.values()),peaks[t],w,min(16,320000//w))
 if '--apply' in sys.argv:
  (D/'calibration.json').write_text(json.dumps(costs,indent=2)+'\n')
  path=Path('scripts/hw21_weights.py')
  current=path.read_text()
  assert current==Path('../backups/pre-hw82/hw21_weights.py').read_text()
  names=['PERC','OP-4','WAVE','CHIP','CZ PHASE','WEST','SNARE','METAL','EP-73','KICK']
  body=''.join(f'    {k}: {v},  # {names[k-5]}\n' for k,v in peaks.items())
  path.write_text('"""HW82. Peak per voice from measure82.py on HW81, plus 25% rounded up.\nShared by the kit selector and the fixed SHARC slot accounting only.\n"""\npeaks={\n'+body+'}\n'+current[current.index('weights={'):])
