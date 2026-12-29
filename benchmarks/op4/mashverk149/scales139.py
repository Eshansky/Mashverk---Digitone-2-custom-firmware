from pathlib import Path
exec(Path(__file__).with_name('seq139.py').read_text().split("print('Active'")[0])
fixture()
w(seq+122196,16,2)
hdr=seq+122176
checks=0
for scale in range(35):
 table=mem(0x4020ec20+13*scale,13)
 assert any(table[:12])
 for root in range(12):
  switch=2*((root+scale)%4)
  w(hdr+33,switch)
  # Put a deliberately different scale and tonic in the unused location.
  w(seq+1170,scale if switch&4 else (scale+1)%35)
  w(hdr+29,(scale+1)%35 if switch&4 else scale)
  w(seq+1172,root if switch&2 else (root+5)%12)
  w(hdr+31,(root+5)%12 if switch&2 else root)
  for j,n in enumerate([0,1,126,127]):w(note(j)+2,n)
  run(2)
  for stepno in [0,3,10,15]:
   for n in chain(stepno):
    assert 0<=n[0]<128 and table[(n[0]-root)%12],(n,root,scale,switch)
    checks+=1
print('PASS 35 scales x 12 roots, global and track switches, notes checked',checks)
