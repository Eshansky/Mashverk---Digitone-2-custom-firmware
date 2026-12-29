"""CZ Phase, type 9. Two six-stage DCW envelopes. Rate 99 is fastest."""
import struct
from dnfw.cz import live
import op4_layout as op
pages=['OSC','DCW','ENV A','ENV B','TAIL']
labels='WAVA WAVB LINE MOD TUNE INT DET XMOD DCWA DCWB LEVA LEVB KFA KFB SUSA SUSB AR1 AR2 AR3 AR4 AL1 AL2 AL3 AL4 BR1 BR2 BR3 BR4 BL1 BL2 BL3 BL4 AR5 AR6 BR5 BR6 AL5 AL6 BL5 BL6'.split()
defaults=[0,6,3,0,24,36,67,0,112,85,94,58,1,1,3,3,94,72,61,65,99,66,34,26,88,68,60,55,78,40,19,10,71,62,70,65,11,0,4,0]
special={2:37,3:39,4:25,5:26,6:31,7:46,12:27,13:33,14:28,15:29,16:34}
it=iter(s for s in range(25,65) if s not in special.values())
slots=[special[j] if j in special else next(it) for j in range(40)]
ids=[op.ids[x-25] for x in slots]
lo=[op.ranges.get(x,(0,127))[0] for x in slots]
span=[op.ranges.get(x,(0,127))[1]-l for x,l in zip(slots,lo)]
span[7]=127  # CZ-only companion range for slot 46
top=[32,32,3,2,48,72,120,127,127,127,127,127,1,1,6,6]+[99]*24
def raw(j,v):return (lo[j]+(v*span[j]+top[j]//2)//top[j])<<8
def env(i):return [16+8*i+k for k in range(4)]+[32+2*i,33+2*i]
pairs=live.COMBOS
bank=struct.pack('<66I100f',*(x for t in pairs for x in t),*live.table_rinc())
def header(initial=defaults):
 a=dict(czids=ids,czlo=lo,cztop=top,czspan=span,czdefault=[raw(j,x) for j,x in enumerate(initial)],czpair=[x for q in pairs for x in q])
 return ''.join('static const unsigned short '+k+'[]={'+','.join(map(str,v))+'};\n' for k,v in a.items())+'static const char *const czlabels[]={'+','.join('"'+x+'"' for x in labels)+'};\n'+open('scripts/cz17_text.inc').read()
