from pathlib import Path
import json,csv,sys
d=Path('../builds/HW48/checks')
def rows(name,count):
 r=[json.loads(l)for l in (d/(name+'.log')).read_text().splitlines() if l.startswith('{')]
 assert len(r)==count and all(not (x['skips'] or x['bad_raw'] or x['bad_post']) and x['load']<100 for x in r),name
 return r
def measures(tag):
 r={n:[x[0] for x in values] for i in range(4) for n,values in map(json.loads,(d/(tag+str(i)+'.log')).read_text().splitlines())}
 assert len(r)==8 and all(len(v)==40 for v in r.values())
 return r
def compare(a,b):
 assert all(x['dry']==y['dry'] and x['pcm']==y['pcm'] for x,y in zip(a,b))
 print('bit exact, peak loads',max(r['load'] for r in a),max(r['load'] for r in b))
before,after=measures('before'),measures('after')
names='KICK OP-4 WAVE CHIP CZ WEST SNARE METAL'.split()
old={}
exec(Path('../backups/pre-hw48/scripts/hw21_weights.py').read_text(),old)
peak={};report=[]
mix={k:[] for k in range(5,13)}
for j in range(2):
 a,b=rows('refmix'+str(j),6),rows('finalmix'+str(j),6)
 compare(a,b)
 for r in b:
  for i,t in enumerate(r['voice']):mix[5+(j+i)%8].append(t)
for k,name in enumerate(names,5):
 assert (d/(name+'before.pcm')).read_bytes()==(d/(name+'after.pcm')).read_bytes(),name
 assert len((d/(name+'after.pcm')).read_bytes())==40*128
 r=rows('stress'+str(k),7)
 if k in (6,7) and 'pack' not in sys.argv:compare(rows('refstress'+str(k),7),r)
 if k in (11,12):r+=rows('models'+str(k),4)
 saved=min(x-y for x,y in zip(before[name],after[name]))
 assert saved>0
 measured=max(max(after[name]),max(mix[k]),max(max(q['voice']) for q in r))
 # Don't discard an older peak just because this run used a lighter sound.
 peak[k]=max(measured,old['peaks'][k]-saved)
 report.append([name,max(before[name]),max(after[name]),measured,peak[k],old['weights'][k],(peak[k]*5+3)//4,max(x['load']for x in r)])
 print(*report[-1])
if 'pack' in sys.argv:
 p=Path('scripts/hw21_weights.py')
 s=p.read_text().splitlines();s[0]=s[0].replace('HW47','HW48');s[1]='peaks='+repr(peak);p.write_text('\n'.join(s)+'\n')
else:
 import hw21_weights as w
 assert w.peaks==peak
with (d.parent/'HW48-weights.csv').open('w',encoding='utf-8-sig') as f:
 out=csv.writer(f,delimiter=';');out.writerow(['Машина','HW47 одиночный пик','HW48 одиночный пик','HW48 максимум тестов','Пик для расчёта','Вес HW47','Вес HW48','8 голосов с LPG, пик %'])
 out.writerows(report)
print('DSP PASS')
