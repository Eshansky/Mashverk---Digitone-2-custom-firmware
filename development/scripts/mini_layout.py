from pathlib import Path
import op4_layout as op
labels='TUN1 WAV1 PW1 LEV1 TUN2 WAV2 PW2 LEV2 TUN3 WAV3 PW3 LEV3 NOIS PINK GLID DRFT'.split()
slots=[32,35,36,38,40,41,42,43,44,45,47,48,49,50,51,52]
ids=[op.ids[x-25] for x in slots]
top=[127,3,127,127]*3+[127]*4
defaults=[64,2,127,98,64.06,2,127,74,52,3,127,56,0,0,0,0]
def raw(j,v):return round(v*256) if j in (0,4,8) else ((v*127+1)//3 if j in (1,5,9) else v)<<8
def header():
 return ''.join('static const unsigned short '+n+'[]={'+','.join(map(str,v))+'};\n' for n,v in [('miids',ids),('midefault',[raw(i,x) for i,x in enumerate(defaults)])])+'static const char *const milabels[]={'+','.join('"'+x+'"' for x in labels)+'};\n'
