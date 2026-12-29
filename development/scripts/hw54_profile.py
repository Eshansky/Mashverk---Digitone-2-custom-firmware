"""Instrument HW49 stress without modifying the firmware or reference runner."""
from pathlib import Path
import inspect,collections,os
root=Path('../builds/HW54/checks')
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
s=s.replace('    if ty==7 and mode in (', """    if ty==7 and mode in ('shared','edge','alternate','unique','direct'):
     patch[0]=[0,18,53,54,90,127,0,90][b%8]
     patch[1]=(b*31)%128
     patch[6]=[64,32,32,64,127,0,64,64][b%8]
     patch[16]=b%4
     if mode=='alternate':patch[4]=64*(t%2)
     if mode=='unique':patch[4]=(19*t+7*b)%128
     if mode=='edge':patch[8]=90+t
     if mode=='direct':patch[0]=90+3*b;patch[1]=70;patch[6]=64;patch[16]=0
    if ty==7 and mode in (""")
s=s.replace('  start=b in (','  start=(b in (0,3) if mode in ("direct","shared","edge","alternate","unique") else b in (1,4)) # ')
s=s.replace('notes[t%8]<<8','(40+3*t if mode=="direct" else notes[t%8])<<8')
if os.getenv("ACTIVE"):s=s.replace("  r=m4.unpack_call","  struct.pack_into('<HH',f.data,2570,0x457f,0x4500)\n  r=m4.unpack_call").replace("  report(b);","  print('ctrl',w(0x200b1080),w(0x200b1084),w(0x257938),w(0x25793c),flush=True);report(b);")
exec(s)
