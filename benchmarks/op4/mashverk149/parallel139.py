from pathlib import Path
exec(Path(__file__).with_name('route138.py').read_text().split("group(1,65535)")[0])
# T12 and T13 both include T4 and T9.
machine(1,18)
for k,db in [(11,0),(12,127)]:
 machine(k,19)
 source(k,3)
 group(k,1<<8)
 half(snd(k)+94,0x3947)
 half(snd(k)+96,db<<8)
 half(snd(k)+106,64<<8)
visit()
for _ in range(3):
 f=step()
 check(f,{11:0x108,12:0x108})
 for i in pair(f):
  t=f[1325+i]
  assert f[84+73*i+33]==(0 if t==11 else 127<<8)
print('PASS parallel T12/T13, shared T4+T9, four lanes, direct mask 0108, independent gain words')
