def legend(text,x,y):
 u.mem_write(c+32,bytes(1024))
 u.mem_write(0x8006a000,b'%s\0')
 u.mem_write(0x8006a100,text.encode()+b'\0')
 call(0x40115668,c,0x40291760 if len(text)<=4 else 0x40293c64,x,y,1,0,0,0x8006a000,0x8006a100)
 data=u.mem_read(c+32,1024)
 return {(i//8,i%8*8+b) for i,a in enumerate(data) if a for b in range(8) if a&(128>>b)}
