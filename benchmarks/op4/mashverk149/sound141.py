import phase141 as b
from phase141 import *
from dnfw.firmware.load import load
from pathlib import Path
class Old:
 p=Path(__file__).resolve().parent.parent/'wt140r'
 dsp=(p/'final7.bin').read_bytes()
assert load((Old.p/'stage/DN2-HW140-OS1.11.syx').read_bytes()).container.find(7).unpack()==Old.dsp
assert load((local127.p/'stage/DN2-HW143-OS1.11.syx').read_bytes()).container.find(7).unpack()==local127.dsp
def prior():
 x=Run(Old);put(x.x,0,np.concatenate([tone(),-tone()]));put(x.x,127,tone())
 return x
for t,controls in [(17,{3:89,4:42,5:74,6:31,16:64,17:0}),(18,{8:71,9:94,18:0,17:55,15:11,11:127,10:73,16:57})]:
 b.setup135=prior;ly.slots[18]=41
 _,a=run(t,controls,4)
 b.setup135=setup135;ly.slots[18]=63
 _,c=run(t,controls,4)
 assert abs(a).max()>0 and np.array_equal(a,c),(t,np.max(abs(c-a)))
 print('PASS HW140 null',t,sha256(c.tobytes()).hexdigest()[:16])
u=1<<30
for pitch in [71,53,87]:
 ctrl={1:0,8:pitch,9:94}
 off,free=run(18,ctrl)
 master=None;ref=None
 for mode in range(3):
  ph,s=run(18,ctrl|{1:105 if mode==2 else 0,3:24 if mode==1 else 0,18:127},frames=56)
  assert np.max(abs(s))>0 and np.max(abs(s[:32]-free))>1.e-5
  if mode==0:
   master=ph[:,0].copy();ref=ph[:,6].copy()
  else:assert np.array_equal(master,ph[:,0]) and np.array_equal(ref,ph[:,6]),mode
  wraps=np.nonzero(np.diff(master)<0)[0]+1
  assert len(wraps)>6
  dm=master[4]-master[3]
  dv=(off[2,6]-off[1,6])%(1<<32)
  residuals=np.array([ref[j]%u-master[j]*(dv/dm) for j in wraps if master[j]*dv/dm<u])
  print('ratio',pitch,'case',mode,'wraps',len(wraps),'max reset error Q30',abs(residuals).max())
  assert abs(residuals).max()<4096
  assert np.all(np.diff(master[2:])%u==dm)
  assert np.all(np.diff(off[2:,6])%(1<<32)==dv)
print('PASS phase, incl muted and missing master wavetable')
for shift in [0,64,127]:
 for comb in [0,127]:
  ph,s=run(17,{16:shift,17:comb})
  f=(ph[15,:8]-ph[14,:8])%(1<<32)*1500/(1<<32)
  target=np.arange(1,9)*220.;target[1:]+={0:-110,64:0,127:110}[shift]
  assert np.allclose(f,target%1500,rtol=0,atol=.01),(f,target)
  assert list(np.flatnonzero(ph[-1,8:]==0))==([2,5] if comb else [])
  print('partial Hz incl block alias',np.round(f,3),'muted',np.flatnonzero(ph[-1,8:]==0)+1)
print('PASS H1 stable, shift H2-H8, COMB H3 and H6')
_,quiet=run(7,{})
assert not quiet.any()
print('PASS retired WAVE silent')
