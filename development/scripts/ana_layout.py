"""ANA type 10. 101 oscillator and modulation."""
import math,struct
import chip_layout as ch
from pathlib import Path
labels='TUNE PW SAW PUL SUB STYP NOIS RATE SHAP PWM VIB DLY DRFT GLID CHOR MORPH XMOD SFM FBK FOLD COLOR PUNCH'.split()
pages=['OSC','MOD','OSC MOD']
# 22 parameters. H on pages 1 and 3 is an empty descriptor, never a MOD destination.
legacy=[1,3,4,5,6,15,7,*range(24,30),22,30,8,9,10,11,13,14,16]
ix=list(range(32))
for j,k in [(0,12),(12,19),(15,21)]:ix[j],ix[k]=ix[k],ix[j]
slots=[ch.slots[ix[j]] for j in legacy]
ids=[ch.ids[ix[j]] for j in legacy]
page_ids=ids[:7]+[0]+ids[7:]+[0]
span=[ch.span[ix[j]] for j in legacy]
top=[{5:2,8:3,14:3}.get(j,127) for j in range(22)]
defaults=[64,94,92,76,45,0,2,55,0,0,0,0,0,0,0]+[0,0,0,0,0,64,0]
def raw(j,v):return round(v*256) if j==0 else ((v*span[j]+top[j]//2)//top[j])<<8
def hz(x):return 20*900**(x/127)
def coeff(x):
 g=math.tan(math.pi*hz(x)/48000)
 return g/(1+g)
def time(x):return .0015+.00014*x*x+.000000021*x**4
bank=struct.pack('<256f',*(coeff(i) for i in range(128)),*(1/(1500*time(i)) for i in range(128)))
def header():
 a=dict(anids=ids,antop=top,anspan=span,andefault=[raw(j,x) for j,x in enumerate(defaults)],anrate=[round(5*600**(i/127)) for i in range(128)])
 return ''.join('static const unsigned short '+k+'[]={'+','.join(map(str,v))+'};\n' for k,v in a.items())+'static const char *const anlabels[]={'+','.join('"'+x+'"' for x in labels)+'};\n'+Path('scripts/ana_text.inc').read_text()
