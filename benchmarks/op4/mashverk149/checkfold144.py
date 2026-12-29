from bench144 import *
a=json.loads((root144/'ref144.json').read_text())
for args in [(6,16,10,0x6000),(10,12,0,0x6000),(20,16,10,0x6000)]:
 r=trial(local127,*args);k='-'.join(map(str,args));print(k,a[k][:4],r[:4],r[4]==a[k][4]);assert r[4]==a[k][4]
