from pathlib import Path
def patch(fn,*pairs):
 p=Path(fn);s=p.read_text()
 for a,b in pairs:
  assert a in s,(fn,a)
  s=s.replace(a,b)
 p.write_text(s)
patch('op4_cf.py',('17,18,13','17,18,20,21,13'),("cf.MACHINE_NAMES[19]","cf.MACHINE_NAMES.update({20:('STRING','STR'),21:('LOGIC','LOG')})\ncf.MACHINE_NAMES[19]"),
 *[(f'    cmpi.l #19,%{r}',f'    cmpi.l #0x14,%{r}\n    beq.w {tag}\n    cmpi.l #0x15,%{r}\n    beq.w {tag}\n    cmpi.l #19,%{r}')for r,tag in [('d0','wave_slot'),('d3','op_32')]],
 ('beq.s wave_slot','beq.w wave_slot'),('beq.s op_32','beq.w op_32'),
 (' return op4_trim.pages_only',r""" for tag in ('string','logic'):
  s+='\n.align 2\n'+tag+'_desc:\n.long '+tag+'0,'+tag+'0,'+','.join(map(str,dr.ids[:8]))+',10\n'+pages._rep(tag+'0',tag.upper())+'\n'
 return op4_trim.pages_only"""))
patch('op4_trim.py',('type<=19','type<=21'),('m<=19','m<=21'),('17,18,19)','17,18,19,20,21)'),("'#19,%'","'#21,%'"),('pages.TYPES_LAST=19','pages.TYPES_LAST=21'),
 ('import edit141;edit141.install(root)','import edit141;edit141.install(root)\n import install142;install142.install(root)'),
 (" return s.replace('bne.s spec_more",r""" for n,tag in [(16,'string'),(17,'logic')]:
  s=s.replace('op_normal: ',f'op_normal: cmpi.l #{n},%d0\n    bne.s {tag}_more\n    moveq #1,%d0\n    rts\n{tag}_more: ')
  s=s.replace('op_else: ',f'op_else: cmpi.l #{n},%d0\n    bne.s {tag}_next\n    tst.l %sp@(16)\n    bne.w 6b\n    move.l #{tag}_desc,%d0\n    bra.w 2f\n{tag}_next: ')
 return s.replace('bne.s spec_more"""),
 ("  m._DRAW['BUS']=route","""  m._DRAW['BUS']=route
  m.ORDER+=('STRING','LOGIC')
  m.TYPE_ICON.update({20:'STRING',21:'LOGIC'})
  def strings(c):
   import math
   for b in (5,11,17):
    last=b
    for x in range(3,31):
     y=b+round(3*math.sin((x-2)*.35+(b-11)*.1))
     c.line(x-1,last,x,y);last=y
   for x in (1,31):c.line(x,2,x,20)
  def logic(c):
   for y,step in [(2,7),(9,14),(16,5)]:
    for x in range(2,31):
     def b(x):return ((x-2)//step)%2 if step!=5 else (((x-2)//7)^((x-2)//14))%2
     c.line(x,y+4*b(x),x+1,y+4*b(x));c.line(x+1,y+4*b(x),x+1,y+4*b(x+1))
  m._DRAW.update(STRING=strings,LOGIC=logic)"""))
patch('control72.py',("'bus_desc')","'bus_desc','string_desc','logic_desc')"),('3,3,1)','3,3,1,1,1)'),('#14,%d1','#16,%d1'))
patch('hw21_weights.py',('range(16,20)','range(16,22)'),('"GR_TYPES 20"','"GR_TYPES 22"'))
patch('pack129.py',("ui['gr_weight'],80","ui['gr_weight'],88"),('range(5,20)','range(5,22)'))
patch('bootcf119.py',('table,80','table,88'))
patch('synth142.py',("  end('booleanout') if False else None",""),('c(4,0x2b000000);','fc(4,127.5);g.sti(18,2,4);c(4,0x2b000000);'))
