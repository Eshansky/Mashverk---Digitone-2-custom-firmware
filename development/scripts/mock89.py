from pathlib import Path
src=Path('scripts/live81_ui.py').read_text().split("if rev=='77':\n func(1)")[0].replace('HW81','HW88')
exec(src)
openclose()
assert call(sy['live77_draw'],c)==1
call(0x40114842,c,49,7,121,24,0)
u.mem_write(0x8006a100,b'%s\0')
for i,name in enumerate((b'DROP',b'FREZ',b'FTIM')):
 u.mem_write(0x8006a120,name+b'\0')
 call(0x40115668,c,0x40291760,59+26*i,0,1,0,0,0x8006a100,0x8006a120)
Path('../benchmarks/perform89/preview-base.bin').write_bytes(u.mem_read(c+32,1024))
