from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('def accepted')[0])
def getnames(i):
 a=0x468fffcc+60*i
 return [rd(a+h) for h in (8,12,16)]
for t in [0,1,2,3,*range(5,20),0]:
 u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
 pg=call(0x400c24d2,t)
 a=[rd(call(0x400c24ee,t,p)+8+4*k) for p in range(pg) for k in range(8)]
 print(t,pg,[(j,i,getnames(i)[1]//256)for j,i in enumerate(a) if i and getnames(i)[1]<32512], 'duplicates',[(i,a.count(i)) for i in set(a)if i and a.count(i)>1])
