from pathlib import Path
import drum_layout as dr
s=Path(__file__).with_name('test138.py').read_text().split("if __name__==")[0]
s=s.replace('def group(', 'def drums(').replace('tracks=[0,15,3,4,8,6,7,2,9,10,11,12,13,14,5,0][:n]', '''tracks=[0,2,3,4];engines=[14,11,5,12]
 for t,h in zip(tracks,engines):u.mem_write(snd(t)+222,bytes([h]))''').replace('f.header(148,k,18);f.header(116,k,(75 if k%2==0 else 46)<<8)','''h=engines[k];f.header(148,k,h);f.header(116,k,90<<8)''').replace('for slot,z in zip(b.ly.slots,b.ly.initial):f.param(k,slot,int(z*256))','''for ix,(slot,z) in enumerate(zip(dr.slots,dr.defaults[dr.types.index(h)])):
    f.param(k,slot,(dr.kickraw if h==14 else dr.raw)(ix,z))''').replace('f.param(k,89,(0 if k%2 else 127)<<8)','f.param(k,89,[64,64,28,103][k]<<8)').replace('(51+k)<<8','60<<8').replace('if j==6:', 'if j in [[8,116],[62,159],[28,90],[8,50,85,139,161]][k]:')
exec(s)
default=dict(thr=79,ratio=64,scf=0,gain=14,span=64,atk=80,frames=192)
a=drums(4,5,**default)
b1=drums(4,**default)
assert not np.array_equal(a,b1)
assert np.abs(a).max()>0 and np.abs(b1).max()>0
def db(arr):return 20*np.log10(np.maximum(1e-12,np.max(abs(arr),axis=(0,2))))
print('drum group peaks (dry,COMP) dBFS',db(a[:,1]),db(b1[:,1]))
p=drums(4,scf=0,thr=59,ratio=64,atk=12,gain=0,frames=192)
q=drums(4,scf=127,thr=59,ratio=64,atk=12,gain=0,frames=192)
assert not np.array_equal(p,q)
assert np.linalg.norm(q)>np.linalg.norm(p)
print('PASS drum group KICK SNARE PERC METAL / linked stereo / SCF')
