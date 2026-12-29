"""Rebuild and verify the original TWIN voice before generating the optimized replacement."""
from pathlib import Path
import inspect,engine as en, hashlib
from dnfw.firmware.load import load
p=Path(__file__).resolve().parent
orig=Path('../builds/HW113a/DN2-HW113a-OS1.11.syx').read_bytes()
assert hashlib.sha256(orig).hexdigest()=='fdaa88e0515cf6c24e14818bcd8a3db2d96777fe170c2e709fe64d43a8dd24b9'
data=load(orig).container.find(7).unpack()
d=dict(en.__dict__,W=p)
exec(inspect.getsource(en.compiled),d)
changes=(p.parent/'twin109/dsp109.py').read_text()
e=en
exec(changes[changes.index("def sub("):changes.index("sub('p.inc(8);")])
exec(changes.split("exec(s,e.__dict__)")[1])
src=s
exec(src,d)
ret=int((en.W/'ret').read_text(),16)
old=d['voice'](ret)
assert old==en.bs.read_span(data,en.BASE,len(old))
(p/'baseline.asm').write_bytes((p/'twin.asm').read_bytes())
extra="""
  # Do not enter this loop unless even a worst-case phase carry
  # per remaining sample leaves room for both reads over all 32 frames.
  slow=p.label('edges')
  i(2,6,'-',8);p.trunc(0,10);p.inc(0);p.lsh(0,0,5);cond(2,'LE',0,slow)
  def advance():
   f(9,9,'+',10);p.trunc(0,9);i(8,8,'+',0)
   p.iconst(12,0);p.float_(0,0,12);f(9,9,'-',0)
  if l:
   # With a silent second head, only position changes. Keep the phase path.
   p.ifz(5,'EQ',lambda:(p.loop_r(7,32,advance),p.jump('',save)))
  def fast(back):
   if back:
    p.iconst(12,1);i(2,6,'-',12);p.lsh(2,2,2);i(11,11,'+',2)
   if not l:p.ld(3,TEMP+40)
   def one(integer):
    p.lsh(0,8,2);i(0,11,'-' if back else '+',0);p.seti(1,0)
    p.ldi(0,0,1)
    if not integer:
     p.ldi(1,-1 if back else 1,1)
     f(1,1,'-',0);f(1,1,'*',9);f(0,0,'+',1)
    if not l:
     f(1,0,'-',4);f(1,1,'*',14);f(4,4,'+',1)
     p.ifz(3,'GT',lambda:f(0,0,'-',4),lambda:p.ifz(3,'LT',lambda:p.fpass(0,4)))
     f(0,0,'*',13);f(13,13,'*',15)
    f(0,0,'*',5)
    if l:p.ldi(1,0,4);f(0,0,'+',1)
    p.stpost(4,0)
    if integer:p.inc(8)
    else:advance()
   fractional=p.label('fractional')
   p.fconst(12,1.0);cond(10,'NE',12,fractional)
   p.iconst(12,0);cond(9,'NE',12,fractional)
   p.loop_r(7,32,lambda:one(True));p.jump('',save)
   p.place(fractional);p.loop_r(7,32,lambda:one(False));p.jump('',save)
  p.ifz(3,'LT',lambda:fast(True),lambda:fast(False))
  p.place(slow)
"""
exec(src.replace('  def sample():',extra+'  def sample():'),d)
new=d['voice'](ret)
bs=en.bs
out=bytearray();hits=0
for h in bs.walk(data).blocks:
 if h.target==en.BASE:
  assert data[h.payload_at:h.end].startswith(old)
  out.extend(bs.block(en.BASE,new.ljust((len(new)+31)&~31,b'\0')))
  hits+=1
 elif h.target==en.BASE+((len(old)+31)&~31):
  assert h.flags==bs.FLAG_FILL and h.target+h.count==en.BASE+0x2000
  at=(len(new)+31)&~31
  out.extend(bs.block(en.BASE+at,flags=bs.FLAG_FILL,count=0x2000-at))
  hits+=1
 else:out.extend(data[h.offset:h.end])
assert hits==2,hits
result=en.D._finish(out)
assert bs.read_span(result,en.BASE,len(new))==new
assert result==(p.parent/'profile112/experiment.bin').read_bytes()
print('TWIN optimization, original/experimental module sizes',len(old),len(new),'delta padded bytes',len(result)-len(data),'PASS')
