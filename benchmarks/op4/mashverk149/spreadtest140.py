from pathlib import Path
exec(Path(__file__).with_name('stage140test.py').read_text().split('for n in (1,16)')[0])
def tag(k):return (0x80 if k==4 else 0x4000|((k>>1)<<9)|((k&1)<<7))
def probe(enable):
 global msg
 x=setup135();cap=capture(x.x);data=[];mains=[]
 for j in range(96):
  msg=(tag(0)|(127 if j==16 else 0)) if enable and j in (16,60) else 0
  t,v,s=test(x,j,[18])
  main=cap.pop();mains.append(main)
  a=floats(x,0x257ee8,64).reshape(2,32);data.append(a)
  assert s==0 and np.isfinite(main).all()
 return np.array(data),np.array(mains)
ref,base=probe(False)
run,wet=probe(True)
for a,b in [(ref,run),(base,wet)]:
 print(a.shape,'pre,wet,post',[float(abs(d).max()) for d in [(a-b)[:16],(a-b)[19:60],(a-b)[68:]]])
 assert np.array_equal(a[:16],b[:16]) and not np.array_equal(a[19:60],b[19:60])
err=abs(ref.mean(1)-run.mean(1)).max()
print('mono err',err,'L-R',abs(run[:,0]-run[:,1]).max())
assert np.array_equal(ref[63:],run[63:]) and err<2e-6 and abs(run[:,0]-run[:,1]).max()>1e-4
print('PASS mono sum, stereo image and exact return to bypass')
controls={0:69.22,2:71,4:0,5:48,6:96,7:8,8:49.13,9:72,10:47,11:127,12:2,13:92,14:34,15:6,17:46,18:127,19:127,20:110,22:51}
for enable in (0,1):
 x=setup135();cap=capture(x.x);costs=[]
 for j in range(144):
  msg=tag(j//2)|127 if enable and j<32 and not j%2 else 0
  t,v,s=test(x,j,[18]*16,fl=10,fx=0x6080,controls=controls);costs.append(t)
  assert s==0 and np.isfinite(cap.pop()).all(),(j,t,s)
 levels=floats(x,SP,64).reshape(16,4)[:,0]
 assert np.all(levels==enable*127/128),levels
 print('16x CYCLE, filter 10 and FX 6080 spread',enable, 'avg/peak/steady peak',*[round(float(d),3)for d in (np.mean(costs[32:]),max(costs),max(costs[32:]))])
print('PASS SPREAD 16 voices independent, zero skipped frames')
