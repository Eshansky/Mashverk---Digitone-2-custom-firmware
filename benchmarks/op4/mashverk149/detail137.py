from pathlib import Path
s=Path(__file__).with_name('stereo137.py').read_text().replace('  assert result[0]==result[1],','''  if result[0]!=result[1]:
   for k in (0,1):
    a,b=[np.frombuffer(r[k],dtype='<f4') for r in result];idx=np.where(a!=b)[0]
    print(j,k,float(abs(a-b).max()),len(idx),idx[:4],a[idx[:4]],b[idx[:4]])
   print(result[0][2],result[1][2])
   if j<10: continue
  assert result[0]==result[1],''')
exec(s)
