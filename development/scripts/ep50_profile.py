"""Instrument HW49 stress without modifying the firmware or reference runner."""
from pathlib import Path
import inspect,collections,os
root=Path('../benchmarks/ep50')
def instrumentation():
 global stage,access
 stage='input'
 access=collections.Counter()
 src=inspect.getsource(m._count_memory)
 for typ in ['rd','wr']:
  pos=src.index('counts[g] += 1',src.index('def '+typ+'('))+len('counts[g] += 1')
  src=src[:pos]+f'\n                if g=="DDR": access[stage,"{typ}",conc(address)] += 1'+src[pos:]
 exec(src,globals())
 return _count_memory()
def mark(name):
 global stage
 stage=name
def report(b):
 path=root/(os.environ.get('TAG','base')+str(b)+'.tsv')
 with path.open('w') as f:
  for (s,r,a),n in access.items():print(s,r,hex(a),n,file=f)
 access.clear()
 mark('input')
s=Path('scripts/hw49_stress.py').read_text().replace('counts,undo=m._count_memory()', 'counts,undo=instrumentation()').replace('def entry(r):','def entry(r):\n   mark("synth")').replace("tap['before']=cycles(r)","mark('LPG');tap['before']=cycles(r)").replace("tap['flt']=cycles(r)","mark('post');tap['flt']=cycles(r)").replace("tap['amp']=cycles(r)","mark('amp');tap['amp']=cycles(r)").replace('  state=r','  report(b);state=r')
if os.getenv('TEST_BIN'):s=s.replace("if rev==41:assert","image=Path(os.environ['TEST_BIN']).read_bytes()\nif rev==41:assert")
s=s.replace("  report(b)", """  def digest(addr,length):return lab.hashlib.sha256(struct.pack('<%dI'%length,*(w(addr+i*4) for i in range(length)))).hexdigest()
  with (root/(os.environ['TAG']+'.hash')).open('a') as file:
   print(b,*[digest(w(PP.BUFFERS+t*4),32) for t in range(16)],*[digest(addr,1024) for addr in [0x257ee8,0x258f68,0x259f68]],digest(0x2c0478,128),digest(0x2c08e8,1024),digest(0x25af68,576),file=file)
  with (root/(os.environ['TAG']+'.tdm')).open('ab') as td:
   td.write(struct.pack('<1024I',*(w(0x2c08e8+i*4) for i in range(1024))))
  if b==2:
   for addr,length in [(0x257ee8,1024),(0x258f68,1024),(0x259f68,1024),(0x2c0478,128),(0x2c08e8,1024),(0x25af68,576)]:
    (root/(os.environ['TAG']+hex(addr))).write_bytes(struct.pack('<%dI'%length,*(w(addr+i*4) for i in range(length))))
  report(b)""")
if os.getenv('RANGE'):
 s=s.replace('vep[1]=t%2','vep[1]=(t+b//4)%2;vep[8]=(11*t+3*b)%128;vep[14]=127;vep[3]=t*7').replace('notes[t%8]','(28+6*t)').replace('45+t*5','1+11*t')
for ext in ['.tdm','.hash']:(root/(os.environ['TAG']+ext)).write_bytes(b'')
exec(s)
