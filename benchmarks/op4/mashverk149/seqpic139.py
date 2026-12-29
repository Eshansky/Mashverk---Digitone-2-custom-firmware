from pathlib import Path
exec(Path(__file__).with_name('groupui138.py').read_text().split('real=0x4210c08c')[0])
q=0x4121898c
put(0x42c5a9a0,q);half(q+122196,64);u.mem_write(q+122201,b'\0')
u.mem_write(0x42431a6c,b'\x0b')
for name,kind,num in [('Transpose139',1,-7),('Transform139',2,0),('Vel139',2,6)]:
 u.mem_write(sy['seq139'],struct.pack('>5IiI',kind,q,11,0,64,num,0))
 assert display()
 export(name)
print('PASS draw menus')
