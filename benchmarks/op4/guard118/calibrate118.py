"""Measure on the new image and check all voice peaks against the calibration inputs."""
from timed118 import *
import csv
n=p.parent/'weights117'
print('HW118',hashlib.sha256(hw118.syx.read_bytes()).hexdigest())
peak={16:0,17:0};num=0
for k,o in [('cal','calibration'),('edge','edge')]:
 src=(n/(k+'117.py')).read_text().replace('from timed117 import','from timed118 import').replace('Run()','Run(hw118)').replace('hw116.syx','hw118.syx').replace("'HW116'","'HW118'")
 exec(src,{})
 x,y=[list(csv.DictReader((root/(o+'.csv')).open())) for root in [n,p]]
 assert len(x)==len(y)
 for a,b in zip(x,y):
  assert a['id']==b['id'] and a['case']==b['case'] and a['block']==b['block']
  key=int(b['id'])
  costs=[int(v) for name,v in b.items() if name.startswith('cost')and v]
  num+=len(costs)
  peak[key]=max(peak[key],*costs)
  assert all(b[name]==a[name]for name in b if name.startswith('cost'))
assert num==32928 and peak=={16:6815,17:5878}
print('Matched every voice from HW117 calibration',num,peak,'PASS')
