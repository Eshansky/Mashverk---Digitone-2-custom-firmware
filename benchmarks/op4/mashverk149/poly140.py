from pathlib import Path
exec(Path(__file__).with_name('sweep140.py').read_text().split('for t in [0,')[0])
for t,n in [(t,min(16,352000//fixed135[t])) for t in [6,5,8,9,10,11,12,13,14,16,17,18]]:
 x=setup135()
 values=[];nm=[];costs=[]
 for j in range(48):
  costs.append(x.go(packet(t,j,n,1))*100/P)
  done=sum(pc==0xbe8554 for pc,stamp in trace())
  if done==n:values+=measure(x)
  if done<n:print('guard',t,n,j,done,x.r(G.SKIPS),x.r(G.SKIPMASK)) if j<5 else None
  assert done<=n and not x.r(G.BLOWN_COUNT)
  nm.append(n-done)
  assert np.isfinite(floats(x,0x257ee8,64*n)).all()
 print('machine',t,'voices',n,'mean %.3f peak %.3f'%(np.mean(costs[12:]),max(costs)),'blocks with guard skips',sum(i>0 for i in nm),'max skipped',max(nm),'voice high',max(values,default=0),flush=True)
print('PASS dense polyphony timing sweep')
