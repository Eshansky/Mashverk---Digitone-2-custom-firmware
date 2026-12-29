"""Generate the display layer only, from the approved two-colour pixel grids."""
from pathlib import Path
import json
here=Path(__file__).resolve().parent
source=here.parents[2]/'design/MachineSel/screens.json'
manifest=json.loads(source.read_text())
assert manifest['keys']==['bypass','bypassMenu','reverse','CHIP','CZ','WEST','MIDI']
choice=[1,1,1,2,2,2,1] # CZ: two prisms. WEST: patch cables.
def decode(s):
 assert len(s)==2048
 b=bin(int(s,16))[2:].zfill(8192)
 return {(i%128,i//128) for i,v in enumerate(b) if v=='1'}
def shape(i,x,y,w,h):
 a=decode(manifest['data'][i][choice[i]])
 return [''.join('#' if (u,v) in a else '.' for u in range(x,x+w))for v in range(y,y+h)]
def syn(m):
 # Keep the exact approved padding. Stock m.icon normally trims whitespace.
 old=m.icon
 icons={name:shape(i,8,16,34,22) for i,name in enumerate(manifest['keys']) if i>=3}
 assert m.TYPE_ICON.get(4) is None
 m.ORDER+=('MIDI',)
 m.TYPE_ICON[4]='MIDI'
 try:
  m.icon=lambda k:icons[k] if k in icons else old(k)
  return m.header()
 finally:m.icon=old
def columns(i,x0,n):
 pix=decode(manifest['data'][i][choice[i]])
 lo,hi=(10,62) if i==0 else (19,40)
 words=[]
 for x in range(x0,x0+n):
  for block in (32,0):
   words.append(sum(1<<(y-block) for y in range(block,block+32) if lo<=y<=hi and (x,y) in pix))
 assert sum(a.bit_count() for a in words)==sum(20<=x<=119 and 10<=y<=62 if i==0 else x<45 and 10<=y<=42 for x,y in pix)
 return ',\n'.join('    '+','.join('0x%08xu'%a for a in words[k:k+8]) for k in range(0,len(words),8))
def fx():
 s='/* Frozen artwork, packed by column in the display buffer order. */\n'
 for i,name,first,n in [(0,'idle',20,100),(1,'bypass',5,34),(2,'reverse',5,34)]:
  s+='static const u32 '+name+'113[]={\n'+columns(i,first,n)+'\n};\n'
 return s+'''static void stamp113(void *c,const u32 *art,int x,int w){
    const u32 *a=c;
    if(!a[4]||a[1]!=128||a[2]!=64||a[3]!=2)return;
    u32 *p=(u32 *)a[4]+2*x;
    for(int k=0;k<2*w;k++)p[k]|=art[k];
}
'''
if __name__=='__main__':
 (here/'artwork.inc').write_text(fx())
