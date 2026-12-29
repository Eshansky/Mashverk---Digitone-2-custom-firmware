"""Instrument HW49 stress without modifying the firmware or reference runner."""
from pathlib import Path
import inspect,collections,os
root=Path('../builds/HW50/checks')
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
s=Path('scripts/hw50_timed.py').read_text().replace('counts,undo=m._count_memory()', 'counts,undo=instrumentation()').replace('def entry(r):','def entry(r):\n   mark("synth")').replace("tap['before']=cycles(r)","mark('LPG');tap['before']=cycles(r)").replace("tap['flt']=cycles(r)","mark('post');tap['flt']=cycles(r)").replace("tap['amp']=cycles(r)","mark('amp');tap['amp']=cycles(r)").replace('  state=r','  report(b);state=r')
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
s=s.replace('   if ty==13:', '''   if ty in (0,1,2,3):
    f.sound(t,machines[ty])
   elif ty==13:''')
s=s.replace("  if active or mode==",'''  if mode=="swap":
   for t in range(n):
    if b in (2,3):
     f.header(FR.MACHINE,t,t%4);f.sound(t,machines[t%4])
    if b in (2,4):f.trigger(t)
  if active or mode==''')
s=s.replace('  def amp(r):','''  def amp(r):
   if 'dry' not in tap:
    tap['amp_before_synth']=True
    return''').replace('  after+=max','''  if "dry" not in tap:
   tap["bypass"]=True
   before(r)
   end(r)
  after+=max''')
if os.getenv('STOCK'):
 s=s.replace('  f=m.base_frame(sound,machines,t0=6 if active else 4,trigger=start and active>0)','  f=FR.init_frame(sound,4,trigger=start and active>0)').replace('    f.sound(t,machines[ty])','    f.sound(t,machines[ty]);f.header(52,t,100<<8)').replace('  for t in slots:\n   f.header(FR.FILTER,t,ft)','  for t in []:\n   f.header(FR.FILTER,t,ft)').replace('    if b in (2,3):','    if b in (2,3):\n     for idx in range(25,66):f.param(t,idx,0)').replace('f.header(FR.MACHINE,t,t%4);f.sound(t,machines[t%4])','f.header(FR.MACHINE,t,1+t%3);f.sound(t,machines[1+t%3])')
 s=s.replace("  if not fm:assert not tap['bad_post'] and not tap['bad_raw']",'''  tap['final_peaks']=peaks
  tap['nan_diff']=[i for i,v in enumerate(tap.get('diff',[])) if not math.isfinite(v)]
  assert not tap['bad_post'] and not tap['bad_raw'],(tap['bad_post'],tap['bad_raw'])''')
if os.getenv('FM8'):
 s=s.replace('    f.sound(t,machines[ty]);f.header(52,t,100<<8)', '''    f.sound(t,machines[ty]);f.header(52,t,100<<8)
    if ty==0:
     f.param(t,25,7<<8);f.param(t,35,8<<8);f.param(t,39,8<<8)''')
if os.getenv('TRANSITION'):
 s=s.replace('if b in (2,3):','if b in (2,3,4):').replace('f.header(FR.MACHINE,t,t%4);f.sound(t,machines[t%4])','''f.header(FR.MACHINE,t,1 if b==3 else 4)
     for idx in range(25,66):f.param(t,idx,0)
     if b==3:f.sound(t,machines[1])''').replace('if b in (2,4):f.trigger(t)','if b in (3,5):f.trigger(t)')
if os.getenv('REASSIGN'):
 s=s.replace("if mode=='mixed':ty=5+(t+int(sys.argv[7]))%8","if mode=='mixed':ty=5+(t+2*b)%9;f.trigger(t)")
exec(s)
