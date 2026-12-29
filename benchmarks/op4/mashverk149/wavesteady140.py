from pathlib import Path
src=Path(__file__).with_name('sweep140.py').read_text().split('for t in [0,')[0]
exec(src.replace('dense(t,b,j)','dense(t,4,0)').replace('pitch(b)','57').replace('if b==1 or b>=4 and b%5==0:', 'if b in (1,64):'))
for n in (15,14,13):
 x=setup135(); loads=[];miss=[]
 for j in range(128):
  loads.append(x.go(packet(7,j,n,1))*100/P)
  done=sum(pc==0xbe8554 for pc,stamp in trace());miss.append(n-done)
  assert done<=n and not x.r(G.BLOWN_COUNT)
 print('fixed WAVE',n,'mean/peak %.3f %.3f'%(np.mean(loads[16:]),max(loads)),'missed',sum(miss),'blocks',[j for j,k in enumerate(miss)if k][:12],'total',x.r(G.SKIPS),flush=True)
 assert sum(miss)==x.r(G.SKIPS)
print('PASS WAVE count and warm playback')
