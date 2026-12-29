from pathlib import Path
import shutil
p=Path(__file__).resolve().parent;b=p.parent/'machines123';j=p.parent/'ui121'
def edit(src,*pairs):
 t=src.read_text()
 for a,c in pairs:
  assert a in t,a
  t=t.replace(a,c)
 (p/src.name).write_text(t)
for n in ('extra.S','artwork.inc','extra.inc','draw.inc','hits.inc','common100.inc','store.inc','phase119.inc','pulse102.inc','names110.inc','center112.inc','syn119.inc','samples111.inc','selector.inc','select.inc','button.inc','send.inc','flt123.inc','west_quant.inc','accel65.inc','op4_controls.inc','op4_draw.inc'):
 shutil.copy2(b/n,p/n)
edit(b/'cf.py',('op4/machines123/','op4/wt143f/'))
edit(b/'control72.py',("'spec_desc')","'spec_desc','cy_desc')"),('2,2,2,2,2,2,2)','2,2,2,2,2,2,2,1)'),('#12,%d1','#13,%d1'))
edit(b/'hw21_weights.py',('[8519,7348]','[8519,7348,12500]'),('GR_TYPES 18','GR_TYPES 19'))
edit(b/'op4_cf.py',('10,16,17,13,15,4','10,16,17,18,13,15,4'),("cf.MACHINE_NAMES[17]=","cf.MACHINE_NAMES[18]=('CYCLE','CYC')\ncf.MACHINE_NAMES[17]="),
 *[(f'    cmpi.l #17,%d{k}',f'    cmpi.l #18,%d{k}\n    beq.w {lab}\n    cmpi.l #17,%d{k}')for k,lab in [(0,'wave_slot'),(3,'op_32')]],
 (' return op4_trim.pages_only(s)',r""" s+='\n.align 2\ncy_desc:\n.long cy0,cy0,'+','.join(map(str,dr.ids[:8]))+',10\n'+pages._rep('cy0','CYCLE')+'\n'
 return op4_trim.pages_only(s)"""))
edit(b/'op4_trim.py',('type<=17','type<=18'),('m<=17','m<=18'),('15,16,17)','15,16,17,18)'),("'#17,%'","'#18,%'"),('TYPES_LAST=17','TYPES_LAST=18'),(" return s\ndef prune",r""" s=s.replace('op_normal: ','op_normal: cmpi.l #14,%d0\n    bne.s cy_more\n    moveq #1,%d0\n    rts\ncy_more: ')
 s=s.replace('op_else: ','op_else: cmpi.l #14,%d0\n    bne.s cy_next\n    tst.l %sp@(16)\n    bne.w 6b\n    move.l #cy_desc,%d0\n    bra.w 2f\ncy_next: ')
 return s
def prune"""),("  from artwork import syn","""  def cycle(c):
   import math
   for a in range(3):
    h=6+a*5
    for i in range(23):
     x=i+2+2*a
     def y(j):return h-round(4*math.sin(j*math.pi*2/23)**(1+2*a))
     c.line(x,y(i),x+1,y(i+1))
  m.ORDER+=('CYCLE',)
  m.TYPE_ICON[18]='CYCLE'
  m._DRAW['CYCLE']=cycle
  from artwork import syn"""),(' patch(root)\n',' patch(root)\n from ui127 import cycle\n cycle(root)\n'))
