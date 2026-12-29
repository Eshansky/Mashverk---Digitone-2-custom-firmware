from pathlib import Path
exec(Path(__file__).with_name('groupui138.py').read_text().split('real=0x4210c08c')[0])
for i in range(8):call(0x400bc186,0,i<<8,c,8+29*(i%4),38-(i//4)*29)
export('RatNative')
for i in range(8):
 x=8+29*(i%4);y0=38-(i//4)*29
 if i in (0,1,3,7):
  print(i);print('\n'.join(''.join('#' if rd(c+32+8*col+4*(h//32))&(1<<(31-h%32)) else '.' for col in range(x-1,x+19)) for h in range(y0+17,y0-1,-1)))
