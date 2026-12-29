"""HW50: voice buffers and SHARC parallel transfers. The arithmetic order stays fixed."""
import re
from op4_native import dsp
from dnfw.perc import program as P
def remap(p,L):
 # Only migrate a voice when both copies point to the same DDR storage.
 for t in range(8):
  tab=P.BUFFERS+4*t
  mirror=0x257ea8+(t//2)*16+(t%2)*4
  dst=dsp.SHFT_STATE_DM+t*128
  def move():
   p.ld(1,mirror)
   def copy():
    p.seti(1,0);p.iconst(2,dst);p.seti(4,2)
    p.loop_r(3,32,lambda:(p.ldpost(5,1),p.stpost(4,5)))
    p.st(tab,2);p.st(mirror,2)
   p.if_(0,'EQ',1,copy,kind='i')
  p.ld(0,tab);p.lsh(2,0,-27);p.iconst(1,16);p.if_(2,'EQ',1,move,kind='i')
def parallel(src):
 # I1 is dead after coefficient interpolation. Use indexed loads alongside arithmetic.
 a=src.index('      R2 = DM(0x2e5458);\n      R12 = DM(0x2e545c);\n      F0 = F4 * F12;')
 b=src.index('      DM(I4, M6) = F0;',a)
 body=src[a:b]
 def pair(instr,r,k):
  nonlocal body
  load=f'      R{r} = DM({0x2e5400+4*k:#x});\n'
  assert body.count(load)==1 and body.count('      '+instr+';')==1,(instr,r,k)
  assert body.index('      '+instr+';') < body.index(load)
  body=body.replace(load,'').replace('      '+instr+';',f'      {instr}, R{r} = DM({k-22}, I1);')
 for i in range(3):
  x=4+2*i;y=x+1
  pair(f'F{y} = F1 - F2',2,24+2*i)
  if i!=2:pair(f'F{x} = PASS F0',12,25+2*i)
 pair('F7 = F7 + F0',0,29)
 pair('F0 = F0 * F4',1,36)
 pair('F1 = F1 * F6',12,31)
 for sh in (13,-17,5):
  old='      R12 = R11 AND R1;\n      R11 = R11 OR R1;\n      R11 = R11 - R12;'
  assert old in body
  body=body.replace(old,'      R11 = R11 XOR R1;',1)
 pair('F15 = F15 + F2',1,35)
 pair('F1 = F1 * F15',12,34)
 pair('F13 = F13 + F1',12,15)
 start=src.rindex('      R8 = DM(4, I3);',0,a)
 return src[:start]+'      R0 = 0x2e5458;\n      I1 = R0;\n'+src[start:a]+body+src[b:]

# I5 is saved by PERC, dead in custom renders and reloaded by the guard.
# I3 is the voice state pointer. Use only two consecutive instructions,
# with distinct destinations and no intervening labels or branches.
calc=re.compile(r'      F(\d+) = (?:F\d+ [*+-] F\d+|PASS F\d+|M(?:IN|AX)\(F\d+, F\d+\));')
load=re.compile(r'      R(\d+) = DM\((?:(0x[0-9a-f]+)|(\d+), I3)\);')
def kernel(p,name,fn,*args):
 if p.run:return fn(p,*args)
 base=dsp.MNM_RENDER_DM+4*(90 if name=='OP4' else 32)
 p.iconst(12,base);p.seti(5,12)
 start=len(p.lines)
 fn(p,*args)
 lines=p.lines[start:]
 assert not any('I5' in line for line in lines)
 result=[];count=0
 for line in lines:
  m=load.fullmatch(line)
  op=calc.fullmatch(result[-1]) if m and result else None
  if op and op[1]!=m[1]:
   if m[2]:
    delta=int(m[2],16)-base
    assert delta%4==0
    k,i=delta//4,5
   else:k,i=int(m[3]),3
   if -32<=k<=31:
    result[-1]=result[-1][:-1]+f', R{m[1]} = DM({k}, I{i});'
    count+=1
    continue
  result.append(line)
 p.lines[start:]=result
 print(name,count,'parallel transfers')
