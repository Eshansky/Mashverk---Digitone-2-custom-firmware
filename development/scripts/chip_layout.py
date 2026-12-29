import wave_layout as w,struct,json
from pathlib import Path
labels='TUN1 DUT1 PWM1 LEV1 TUN2 DUT2 PWM2 LEV2 WAVE WTUN WLEV PWMR LFSR NCLK NDEC NLEV INT1 INT2 INT3 LEN RATE DIR VIB VSPD STP1 STP2 STP3 STP4 DEST SPED MODE DPTH'.split()
ix=list(range(32))
for j,k in [(16,19),(23,12),(24,21)]:ix[j],ix[k]=ix[k],ix[j]
slots=[w.slots[i] for i in ix]
ids=[w.ids[i] for i in ix]
defaults=[64,32,12,93,76,16,5,39,0,52,84,36,1,100,14,13,67,71,76,3,48,0,5,54,18,36,73,127,0,2,0,127]
span=[{19:3,12:1,21:100}.get(j,127) for j in range(32)]
top=[{8:7,12:1,19:3,21:3,28:4,29:4,30:3}.get(j,127) for j in range(32)]
def raw(j,v):return round(v*span[j]/top[j])<<8
waves=json.loads(Path('scripts/chip/tables.json').read_text())
bank=struct.pack('<256f',*(x/7.5-1 for t in waves for x in t))
def header(initial=defaults):
 a=dict(chids=ids,chslots=slots,chtop=top,chspan=span,chdefault=[raw(j,x) for j,x in enumerate(initial)],chrate=[round(30*32**(x/127)) for x in range(128)],chart=sum(waves,[]))
 return ''.join('static const unsigned short '+k+'[]={'+','.join(map(str,v))+'};\n' for k,v in a.items())+'static const char *const chlabels[]={'+','.join('"'+x+'"' for x in labels)+'};\n'+Path('scripts/chip_text.inc').read_text()
