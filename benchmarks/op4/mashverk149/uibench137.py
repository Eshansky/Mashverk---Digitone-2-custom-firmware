"""Count instructions for an emulated Follower panel and the graph alone."""
from pathlib import Path
import sys
root137=Path(__file__).resolve().parent
if Path(__file__).stem=='uiold137':
 sys.path.insert(0,str(root137.parent/'wt136'))
pre_pages=(root137/'pages127.py').read_text().replace("(y/'fmt.py')","(root137/'fmt.py')").split('images=[]')[0]
exec(pre_pages)
exec((root137/'preview137.py').read_text().split("split('images=[]')[0])")[1])
def bench(args):
 tally=0;ret=0;begin=None;end=None
 def tick(uc,addr,size,_):
  nonlocal tally,ret,begin,end
  tally+=1
  if addr==0x4006448a:
   sp=uc.reg_read(UC_M68K_REG_A7)
   if rd(sp+20)==329:ret=rd(sp)
  if addr==ret:begin=tally
  if addr==view+516:end=tally
 hook=u.hook_add(UC_HOOK_CODE,tick)
 try:draw137(1,args)
 finally:u.hook_del(hook)
 assert begin and end and end>begin,(begin,end,ret)
 print('params',args,'panel',tally,'graph',end-begin)
 return tally,end-begin
draw137()
v=[bench(args) for args in [(2,4,120,24),(20,70,83,53),(42,16,120,85),(0,0,0,0),(127,127,127,127)]]
print('Average instructions (panel, graph)',*[sum(q)/len(q) for q in zip(*v)])
at=0x4689f000;put(at,rd(at)+1,0)
u.mem_write(at+8,struct.pack('>16H',32767,*([0]*15)))
call(env['env_tick'])
draw137(1)
v=[bench(args) for args in [(2,4,120,24),(20,70,83,53),(42,16,120,85),(0,0,0,0),(127,127,127,127)]]
print('Peak input instructions (panel, graph)',*[sum(q)/len(q) for q in zip(*v)])
