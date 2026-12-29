from pathlib import Path
exec(Path(__file__).with_name('pages127.py').read_text().split('images=[]')[0])
import drum_layout as dr
exec((y.parent/'ui121/proof119.py').read_text().split("print('SysEx'")[1].split('def paint(')[1].split("aa=[")[0].replace('start115[t-16]','start115[1]').join(['def paint(','']))
frames=[]
for v in (0,24,63,96,127):
 pics=[paint(17,0,{6:v}),paint(12,1,{14:v})]
 frames+=pics
 crop=lambda s:{(x,z)for x,z in s if 75<=x<=95 and 7<=z<24}
 a,b=map(crop,pics);print(v,len(a),len(b),len(a^b))
 assert a and a==b,(v,a^b)
print('PASS shared INH art')
png('inh140',frames,2,4)
