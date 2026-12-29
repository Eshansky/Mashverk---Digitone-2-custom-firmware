"""Routing and transform across every OS track context, including odd track addresses."""
from pathlib import Path
exec(Path(__file__).with_name('seq139.py').read_text().split("print('Active'")[0])
select=call(read(read(app+48)+40),app+48)
print('selected',hex(select),read(select+8))
base=pat()
for t in range(16):
 w(select+8,t,4)
 if not any(read(seq+1701*t+2*j,2)&1 for j in range(128)):continue
 run(1);run(1)
 assert pat()==base,t
print("PASS loaded project 16 tracks reverse twice byte exact")
w(seq+122196,16,2)
for t in range(16):
 w(0x42431a6c,t);w(select+8,t,4)
 target=call(0x4003efde,app)
 tr=seq+1701*t
 print('T',t+1,'ctx',hex(target),'tr',hex(read(target+16)),flush=True)
 assert read(target+16)==tr
 start=pat()
 key(52,3);key(11);key(10)
 assert mem(tr+1156,1)==b'\1'
 key(52,3);key(14);key(10)
 assert pat()==start
 for i in range(16):
  w(tr+i*2,(i&1)*16,2)
  w(seq+76368+256*t+2*i,65535,2)
 for i in (0,4,8,12):
  w(tr+i*2,0x381,2)
  n=4*t+i//4
  w(seq+76368+256*t+2*i,n,2)
  w(seq+80464+2*n,65535,2)
  u.mem_write(note(n),bytes([t,i,42+t,87,9,0]))
 assert call(0x4003ceee,model,t,0,35,(21+t)<<8)&255
 base=pat()
 run(1)
 assert call(0x4003cdba,model,t,15,35)&65535==(21+t)<<8
 assert read(note(4*t)+1,1)==15
 run(1)
 assert pat()==base
 print([(j,read(seq+76368+t*256+2*j,2)) for j in range(16) if read(tr+j*2,2)&1]);run(6);print([read(note(4*t+i)+3,1) for i in range(4)])
 assert [read(note(4*t+i)+3,1)for i in range(4)]==[1,43,85,127]
 assert [j for j,(a,b)in enumerate(zip(base,pat()))if a!=b]==[27216+6*(4*t+i)+3 for i in range(4)]
print('PASS T1..T16 selected context, transpose, native lock lane reverse, exact reversal and velocity isolation')
