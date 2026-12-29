from pathlib import Path
def edit(fn,*pairs):
 p=Path(fn);s=p.read_text()
 for old,new in pairs:
  assert old in s,(fn,old)
  s=s.replace(old,new)
 p.write_text(s)
edit('control72.py',('2,2,2,2,2,2,2,1)','2,2,2,2,2,2,2,3)'))
p=Path('op4_cf.py')
s=p.read_text()
a=s.index(" s+='\\n.align 2\\ncy_desc:")
s=s[:a]+r""" import layout131 as cy
 s+='\n.align 2\ncy_desc:\n'
 for k in range(3):s+=f'.long cy{k},cy{k},'+','.join(map(str,cy.ids[k*8:k*8+8]))+',10\n'
 for k,title in enumerate(['OSC 1','OSC 2','SUB']):s+=pages._rep(f'cy{k}','CYCLE '+title)+'\n'
"""+s[s.index(' return op4_trim.pages_only',a):]
p.write_text(s)
edit('op4_trim.py',(r'bne.s cy_more\n    moveq #1',r'bne.s cy_more\n    moveq #3'),(r'tst.l %sp@(16)\n    bne.w 6b\n    move.l #cy_desc,%d0',r'move.l %sp@(16),%d0\n    cmpi.l #3,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #cy_desc,%d0'),(' cycle(root)\n',' cycle(root)\n from panel131 import extend131\n extend131(root)\n'))
