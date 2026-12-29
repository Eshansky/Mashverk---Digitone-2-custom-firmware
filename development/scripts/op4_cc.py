"""Lower GCC's illegal ColdFire scale-eight addressing before assembling; retain the final disassembly check."""
from dnfw.patch import cbuild
import re
from pathlib import Path
run=cbuild.CToolchain.run
def lower(m):
 op,a,i,d=m.groups()
 if i==a==d and op=='lea':
  # 9*x = 3*(3*x), with a legal ColdFire scale and no scratch register.
  return f'\tlea ({a},{i}.l*2),{d}\n\tlea ({a},{i}.l*2),{d}'
 if i==d:
  assert op=='lea' and i!=a,m.group(0)
  return f'\tadda.l {i},{i}\n\tlea ({a},{i}.l*4),{d}'
 s=f'\tlea ({a},{i}.l*4),{d}\n\tlea ({d},{i}.l*4),{d}'
 return s if op=='lea' else s+f'\n\tmove.l ({d}),{d}'
def compile_cf(self,argv,args):
 if argv==self.gcc and '-c' in args and args[-3].endswith('.c'):
  source=Path(args[-3]);target=Path(args[-1]).with_suffix('.s')
  r=run(self,argv,[*args[:-4],'-S',str(source),'-o',str(target)])
  if r.returncode:return r
  asm=re.sub(r'^\s*(lea|move\.l) \((%a[0-6]),(%[ad][0-6])\.l\*8\),(%a[0-6])$',lower,target.read_text(),flags=re.M)
  assert '.l*8)' not in asm, [asm[max(0,m.start()-160):m.end()+140] for m in re.finditer(r'\.l\*8\)',asm)]
  target.write_text(asm)
  args=[args[0],'-c',str(target),'-o',args[-1]]
 return run(self,argv,args)
cbuild.CToolchain.run=compile_cf
cbuild.CFLAGS+=('-fno-jump-tables',)
