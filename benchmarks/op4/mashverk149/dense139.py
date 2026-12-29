from pathlib import Path
exec(Path(__file__).with_name('seq139.py').read_text().split("print('Active'")[0])
w(seq+122196,128,2);w(seq+122201,0)
for k in range(80):
 lane=seq+97872+258*k
 w(lane,k);w(lane+1,0)
 w(seq+118512+k,k)
 u.mem_write(lane+2,b''.join(((st+128*k)<<1).to_bytes(2,'big') for st in range(128)))
for i in range(128):
 w(step(i),0x381|(i%2)<<4,2)
 w(seq+76368+i*2,16*i,2)
 w(seq+120128+i,80)
 for j in range(16):
  w(seq+80464+2*(16*i+j),16*i+j+1 if j<15 else 65535,2)
  u.mem_write(note(i*16+j),bytes([0,i,60+j,100,14,0]))
start=pat()
run(1)
for st in range(128):
 assert head(st)==16*(127-st)
 assert len(chain(st))==16
 for k in range(80):assert read(seq+97872+258*k+2+2*st,2)==2*(127-st+128*k)
run(1);assert pat()==start
run(0)
assert len(set(head(st) for st in range(128)))==128
for st in range(128):
 assert len(chain(st))==16
 for k in range(80):assert read(seq+97872+258*k+2+2*st,2)==2*(head(st)//16+128*k)
print('PASS 128 steps, 2048 notes, 80 lock lanes, 10240 values tracked after shuffle and reversal')
