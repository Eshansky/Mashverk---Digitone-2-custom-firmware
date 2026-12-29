from pathlib import Path
exec(Path(__file__).with_name('whole140.py').read_text().split('for t in [0,')[0])
record=[]
def hook(uc,pc,size,arg):
 a=uc.reg_read(UC_M68K_REG_A7)
 record.append(tuple(rd(a+i) for i in (4,8,12,16,20)))
native=0x4011336e
u.hook_add(UC_HOOK_CODE,hook,begin=native,end=native)
osc=0x80070000;count=0;exceptions=[]
stockcurves={rd(0x4243325c+68*i+16) for i in range(1,321)}
for t in [5,6,*range(8,22)]:
 u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
 rows=[[rd(call(0x400c24ee,t,q)+8+4*k)for k in range(8)]for q in range(call(0x400c24d2,t))]
 oid=sum(rows,[]);slots=[slot(i)if i else 0 for i in oid]
 hist=Counter()
 for j,r in enumerate(oid):
  if not r:continue
  writeval(j,64<<8)
  u.mem_write(osc,bytes(256));u.mem_write(state,bytes(256))
  for delta_in in [1,2,6,15,24,-2,-6,-12,-20]:
   record.clear()
   got=delta(j//8,j%8,delta_in)
   if not record:
    if (t,j) not in exceptions:exceptions.append((t,j))
    continue
   assert len(record)==1,record
   a,k,d,desc,fine=record[0]
   assert a==state and k==j%8 and desc in stockcurves,(t,j,hex(a),k,hex(desc))
   ref=(call(native,osc,k,d,desc,fine)+2**31)%2**32-2**31
   if got!=ref:
    if (t,j) not in exceptions:exceptions.append((t,j))
   assert u.mem_read(osc,256)==u.mem_read(state,256),(t,j)
   count+=1;hist[hex(desc)]+=1
 print('SYN',t,hist,flush=True)
print('observed',count,exceptions)
assert exceptions==[(15,1),(15,2),(15,5),(15,6),(15,12),(15,13),(18,4),(18,7),(18,12),(18,15)] and count==2808
print('native steps',count,'manual quantizers',exceptions)
print('PASS stock acceleration state, speed changes and reversals')
