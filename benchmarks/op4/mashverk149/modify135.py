from pathlib import Path
def edit(path,*pairs):
 f=Path(path);s=f.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 f.write_text(s)
edit('op4_cf.py',('18,13,15,4)','18,13,15,4,19)'),("cf.MACHINE_NAMES[18]=", "cf.MACHINE_NAMES[19]=('BUS','BUS')\ncf.MACHINE_NAMES[18]="),
 *[(f'    cmpi.l #18,%d{k}',f'    cmpi.l #19,%d{k}\n    beq.w {lab}\n    cmpi.l #18,%d{k}') for k,lab in [(0,'wave_slot'),(3,'op_32')]],
 (" return op4_trim.pages_only(s)",r""" s+='\n.align 2\nbus_desc:\n.long bus0,bus0,207,256,0,0,0,0,0,0,10\n'+pages._rep('bus0','BUS')+'\n'
 return op4_trim.pages_only(s)"""))
edit('control72.py',("'spec_desc','cy_desc')","'spec_desc','cy_desc','bus_desc')"),('2,2,2,3)','2,2,2,3,1)'),('cmpi.l #13,%d1','cmpi.l #14,%d1'))
edit('op4_trim.py',('type<=18','type<=19'),('m<=18','m<=19'),('15,16,17,18)','15,16,17,18,19)'),("'#18,%'","'#19,%'"),('TYPES_LAST=18','TYPES_LAST=19'),
 (' return s\ndef prune',r""" s=s.replace('op_normal: ','op_normal: cmpi.l #15,%d0\n    bne.s bus_more\n    moveq #1,%d0\n    rts\nbus_more: ')
 s=s.replace('op_else: ','op_else: cmpi.l #15,%d0\n    bne.s bus_next\n    tst.l %sp@(16)\n    bne.w 6b\n    move.l #bus_desc,%d0\n    bra.w 2f\nbus_next: ')
 return s
def prune"""),(' extend131(root)',' extend131(root)\n from panel135 import install\n install(root)'),
 ("  m._DRAW['CYCLE']=cycle","""  m._DRAW['CYCLE']=cycle
  def route(c):
   for y in (3,10,17):
    c.box(2,y-2,6,y+2);c.line(7,y,12,y);c.line(12,y,17,10)
   c.line(17,10,30,10);c.line(25,5,30,10);c.line(25,15,30,10)
  m.ORDER+=('BUS',)
  m.TYPE_ICON[19]='BUS'
  m._DRAW['BUS']=route"""))
edit('hw21_weights.py',(' values=values[:16]+[8519,7348,12500]',' from settings135 import fixed135\n values=values[:16]+[8519,7348,fixed135[18],fixed135[19]]'),('GR_TYPES 19','GR_TYPES 20'))
edit('pack129.py',('assert costs(cf,ui[\'gr_weight\'],76)==costs(prev.find(3).unpack(),oldtable,72)+be(12500)',"""from settings135 import fixed135
assert costs(cf,ui['gr_weight'],80)==costs(prev.find(3).unpack(),oldtable,72)+be(fixed135[18])+be(fixed135[19])"""))
edit('panel131.inc',('int v[8],fine','int v[10],fine'),('if(v[7]>9)v[7]=9;', '''if(v[7]>11)v[7]=11;
        if(v[7]==11){
            u8 tmp=0;
            v[8]=(GET_VALUE(view,cyids[11-8*page],&tmp)>>8)&127;
            v[9]=(GET_VALUE(view,cyids[10-8*page],&tmp)>>8)&127;
        }'''))
edit('widgets134.inc',('    int end=speed?', '    if(speed)v=127-v;\n    int end=speed?'))
for file in ['boot.sh','audio_irq.py','auto119.py']:
 edit(file,('134','137'))
