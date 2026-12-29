import op4_layout as op
labels='BASE CNTR WDTH TILT ODD COMB SHFT FUND TUNE SYNC SUB NOIS WAV2 MIX2 LEV2 TUN2 TYPE FOLD BIAS SYM FDBK DAMP MIX ROUT MODE FREQ RING RESP ATK DEC SUS REL'.split()
defaults=[90,70,82,64,64,0,64,36,64,0,0,0,0,32,64,64,0,20,64,64,0,72,80,0,0,104,20,24,4,50,24,48]
full=iter([30,32,35,36,38,*range(40,46),*range(47,65)])
special={16:37,23:27,24:34}
slots=[special[i] if i in special else next(full) for i in range(32)]
# Keep HW6 ATK, DEC and END (now SUS) at their original pattern addresses.
slots[28:]=slots[29:]+[slots[28]]
# Keep HW10 TUNE/SYNC/SUB/NOIS/WAV2/MIX2/DET in place. Old FINE becomes LEV2.
slots[8:16]=[slots[i] for i in (8,14,10,11,15,13,9,12)]
ids=[op.ids[x-25] for x in slots]
def raw(i,v):return round(v*256) if i in (8,15) else (round(v*100/3) if i==24 else v)<<8
anchors=[0,18,36,54,72,90,108,127]
bases="SIN FRM SAW SQR PLS D4 WLS BELL".split()
def header(initial=defaults):
 import struct
 from pathlib import Path
 bank=Path('scripts/wave_bank.bin').read_bytes()
 # Unshaped timbre previews from the same signed basis as the oscillator.
 previews=[]
 for j in range(8):
  points=[sum(struct.unpack_from('<f',bank,8192+64*j+4*h)[0]*struct.unpack_from('<f',bank,struct.unpack_from('<I',bank,8192+64*j)[0]-0x200b1000+128*(h-2)+4*k)[0] for h in range(2,16)) for k in range(32)]
  peak=max(map(abs,points)) or 1
  previews.extend(round(a*63/peak) for a in points)
 curves=[]
 for j in range(8):
  for h in range(16):
   g=abs(struct.unpack_from('<f',bank,8192+j*64+4*h)[0]) if h>=2 else 0
   if j==5:g*=1.18 if h%2 else .56
   if j==6:g*=min(1.6,h/5)
   curves.append(round(g*64))
 return ('static const signed char wpreview[]={'+','.join(map(str,previews))+'};\n'
         'static inline int wsync342(int x){return 342+19*x-(x<54?0:x>73?19:x-54); }\n'
         'static const unsigned char wsteps[]={'+','.join(map(str,anchors))+'};\n'
         'static const char wbase[][5]={'+','.join('"'+x+'"' for x in bases)+'};\n'
         'static const unsigned char wcurves[]={'+','.join(map(str,curves))+'};\n'+_header(initial))
def _header(initial):
 return ''.join('static const unsigned short '+n+'[]={'+','.join(map(str,v))+'};\n' for n,v in [('wids',ids),('wdefault',[raw(i,x) for i,x in enumerate(initial[:22])])])+'static const char *const wlabels[]={'+','.join('"'+x+'"' for x in labels[:22])+'};\n'
