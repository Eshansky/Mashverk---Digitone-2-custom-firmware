import json
from pathlib import Path
p=Path(__file__).resolve().parent
a,b=[json.loads((p/(f+'144.json')).read_text()) for f in ['ref','new']]
bad=[k for k in a if a[k][4]!=b[k][4] or b[k][3]==0]
print('count',len(b),'different/silent',bad)
print('skips',[(k,b[k][2])for k in a if b[k][2] or a[k][2]])
print('min,max saving pp',min((round(a[k][0]-b[k][0],4),k)for k in a),max((round(a[k][0]-b[k][0],4),k)for k in a))
print('highest',max((b[k][1],k)for k in a))
assert not bad and len(b)==39
