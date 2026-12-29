from pathlib import Path
def profile(source,key):
 intro=Path(__file__).with_name(source+'.py').read_text().split(key)[0]
 hook=Path(__file__).with_name('accel140.py').read_text().split('record=[]')[1].split('for t in [')[0]
 code="""from unicorn import UC_HOOK_CODE
record=[]"""+hook.replace('u.hook_add','watch140=u.hook_add')+"""
state=view+148
def match(j):
 u.mem_write(osc,bytes(256));u.mem_write(state,bytes(256))
 for n in (1,6,19,-1,-5,-15):
  record.clear()
  step=delta(0,j,n)
  assert len(record)==1,(rows,j,record)
  a,k,d,desc,fine=record[0]
  assert a==state and k==j
  ref=(call(native,osc,k,d,desc,fine)+2**31)%2**32-2**31
  assert ref==step and u.mem_read(osc,256)==u.mem_read(state,256),(rows,j,n,ref,step)
"""
 return intro+code
exec(profile('fxstep140','checked=0'))
tested=0
for menu in [*range(2,9),1]:
 press(right)
 for _ in range(9):press(up)
 for _ in range(menu):press(down)
 press(yes)
 for side in range(2 if menu==1 else 1):
  if side:press(yes)
  rows=[ids()]
  print(menu,side,rows)
  for j,r in enumerate(rows[0]):
   if r:match(j);tested+=1
  if side:press(yes)
print('INSERT',tested)
assert tested==63
u.hook_del(watch140)
exec(profile('filterstep140','for ft in'))
for ft in range(12):
 if ft==11:page(1)
 else:u.mem_write(snd+223,bytes([ft]))
 rows=[ids()]
 for j,r in enumerate(rows[0]):
  if r:match(j);tested+=1
print('PASS',tested,'FX and FLTR knob positions vs native step and state')
