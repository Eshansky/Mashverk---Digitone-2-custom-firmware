from pathlib import Path
exec(Path(__file__).with_name("matrix145.py").read_text().split('for note in [False,True]')[0])
import op4_layout as op,op4_filter as cfilt,bench144
f=np.geomspace(125,8000,193)
z=np.exp(-2j*np.pi*f/48000)
pink=20*np.log10(abs(.23*(.1848+.099046/(1-.99765*z)+.2965164/(1-.963*z)+1.05269/(1-.57*z))))
def res(v):
 a,b,c=cfilt.coeff(v);d=pink-20*np.log10(abs((a+b*z)/(1-c*z)))
 return np.std(d),v,cfilt.frequency(v),np.mean(d),np.max(abs(d-d.mean()))
print('pink dB/oct', (pink[-1]-pink[0])/6)
r,k,hz,lev,d=min(res(v)for v in range(64))
print('best LP 125..8000 Hz, error std, value, Hz, gain, max abs dB:',list(map(float,(r,k,hz,lev,d))))
def preset(t,b,i=0):
 assert t==6
 v=[7,96,0,4,70,95,64,1]+[0,7,64,94,0,0,1,100]*4+[wave]*4+fil
 q={p[0]:op.packed(j,v) for j,p in enumerate(op.params)}
 if wave==9 and fil[0]==27:assert q==dense(t,b,i)
 return q
dense=bench144.dense
bench144.dense=preset
for wave,fil,txt in [(9,[27,96,100,20],'PINK original'),(8,[27,96,100,20],'WHITE original'),(9,[64]*4,'PINK no FLT'),(8,[64]*4,'WHITE no FLT'),(8,[k]*4,'WHITE matched LP')]:
 run(txt,10,8,True,True,[4094,4093,4091,4087],mods=True)
print('PASS 16 OP4, 64 operators, 4 BUS matching settings')
