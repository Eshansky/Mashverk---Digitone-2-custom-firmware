from pathlib import Path
src=Path('scripts/mod22.py').read_text().split(' def jump(')[0].replace("  limit=main[LOAD_BOUND-br.BASE+1]","  limit=15").replace("  old=struct.unpack_from('>I',main,0x400272d6-br.BASE)[0]","  old=0x40137726").replace("Path('scripts/perf77_frame.inc').read_text()","variant")
src+=" return code,br.CODE_VA,entries\n"
exec(src)
panel=Path('scripts/panel81.py').read_text().split("a,p=run('80')")[0]
panel=panel.replace(" e=dict(base=base,setup=setup)",''' if rev=='81':
  base=base.replace("call(env['lfo4_init'])","u.mem_write(load_at,code.image)\\nenv={n:code[n] for n in names}\\ncall(env['lfo4_init'])")
 e=dict(base=base,setup=setup,code=code,load_at=load_at,names=names)''')
exec(panel)
old=Path('../backups/pre-hw81/perf77_frame.inc').read_text()
cur=Path('scripts/perf77_frame.inc').read_text()
gettargets=old.replace('int delta=tail*440;', 'int delta=tail*440; dub*=258; wash*=258;').replace('dub*258','dub').replace('wash*258','wash')
gated=gettargets.replace('a[0]=move77','if(a[0]!=dub)a[0]=move77').replace('a[1]=move77','if(a[1]!=wash)a[1]=move77')
both=gettargets.replace('        a[0]=move77','        if(a[0]!=dub || a[1]!=wash){\n        a[0]=move77').replace('        if(delta){','        }\n        if(delta){')
def smart(s):
 return s.replace('return a+(d>max?max:d< -max?-max:d);','if(d>max)return a+max;\n    if(d< -max)return a-max;\n    return b;')
for name,variant in [('cur',cur),('old',old),('gated',gated),('both',both),('smart',smart(gated)),('plain',smart(old))]:
 code,load_at,names=install(None)
 print(name,len(code.image),run('81')[0],flush=True)
