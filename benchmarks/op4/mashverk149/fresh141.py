from pathlib import Path
import sys
pre=Path(__file__).with_name('live133.py').read_text().split('mask=0x405c5600')[0].replace('count=500000','count=5000000')
if len(sys.argv)>1:
 assert sys.argv[1] in ('wt140r','wt141')
 pre=pre.replace('p=Path(__file__).parent','p=Path(__file__).resolve().parent.parent/sys.argv[1]')
exec(pre)
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
def test(track,new):
 a=kit+52+1163*track
 u.mem_write(0x42431a6c,bytes([track]))
 before=read(a+222,1);print('select',track+1,before,'to',new,flush=True)
 z=call(ui['smp_machine_commit'],app+0xf4,track,new,1,1)
 print('actual',read(a+222,1),'raw params',[(k,read(a+20+2*k,2)) for k in [41,25,64,63]])
 assert read(a+222,1)==new
 if new==17 and p.name!='wt140r':assert (read(a+20+50,2),read(a+20+128,2))==(64<<8,0)
 if new==18 and p.name!='wt140r':assert read(a+20+126,2)==0
for track in (0,6,15):
 test(track,17)
 test(track,18)
 test(track,17)
 if p.name!='wt140r':
  u.mem_write(kit+52+1163*track+222,b'\x07')
  test(track,18)
print('PASS initialize controls and change machines',p.name)
