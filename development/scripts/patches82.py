"""Deterministic legal patches for single-slot and polyphonic stress."""
import random
import op4_layout as op, wave_layout, chip_layout, cz17_layout, west_layout
import drum_layout as dr
layouts={7:wave_layout,8:chip_layout,9:cz17_layout,10:west_layout}
names={5:'PERC',6:'OP-4',7:'WAVE',8:'CHIP',9:'CZ PHASE',10:'WEST',11:'SNARE',12:'METAL',13:'EP-73',14:'KICK'}
def patch82(t,b):
 rng=random.Random(820000+t*10000+b)
 if t==6:
  limits=op.tops+[9]*4+[127]*4
 elif t in dr.types:
  limits=[127]*16
  limits[8 if t==14 else 1]=1 if t==13 else 3
 else:
  limits=layouts[t].top if t!=7 else [3 if j==16 else 127 for j in range(22)]
 v=[rng.randint(0,n) for n in limits]
 if b<4:
  v=[[0,n,n//2,n if i%2 else 0][b] for i,n in enumerate(limits)]
 elif b<68:
  if t==6:
   v[0]=b%12;v[1]=119;v[2]=b%4;v[3]=b%5;v[5]=121;v[7]=b%3
   for i in range(4):
    j=8+8*i
    v[j]=(b//4+i)%2;v[j+3:j+8]=[99,0,b%2,b%4,87]
    v[40+i]=(b+i*(b//32))%10;v[44+i]=[9,105,24,122][i]
  elif t==7:
   v[0]=(b*23)%128;v[1]=124;v[2]=120;v[4]=100;v[6]=[24,90,127,0][b%4]
   v[8]=[24,40,64,100][b%4];v[9]=127;v[13]=97;v[14]=97;v[16]=b%4;v[17]=119;v[20]=110
  elif t==8:
   v[3]=v[7]=v[10]=v[15]=98;v[19]=3;v[21]=3;v[22]=77;v[28]=b%5;v[30]=b%4
  elif t==9:
   v[0]=b%33;v[1]=(b*7+1)%33;v[2]=3;v[3]=2;v[7]=89;v[10]=v[11]=95
   for i in (0,1):
    for j in cz17_layout.env(i):v[j]=99
  elif t==10:
   v[1]=b%4;v[3]=107;v[10]=(b//4)%4;v[12]=v[13]=v[14]=v[15]=89
   v[19]=b%4;v[22]=b%15;v[23]=120;v[27]=b%5;v[30]=(b+6)%15;v[31]=121
  elif t==14:
   v[8]=b%4;v[3]=b%4;v[4]=b%6;v[5]=b%2;v[7]=110;v[11]=v[12]=114;v[14]=119
  else:
   v[1]=b%(2 if t==13 else 4);v[15]=107
   if t in (5,11,12):v[8]=107;v[10]=113;v[11]=33;v[12]=102;v[14]=120
 assert all(0<=x<=n for x,n in zip(v,limits))
 if t==6:return {p[0]:op.packed(j,v) for j,p in enumerate(op.params)}
 obj=dr if t in dr.types else layouts[t]
 raw={13:dr.epraw,14:dr.kickraw}.get(t,obj.raw)
 return {obj.slots[i]:raw(i,x) for i,x in enumerate(v)}
def pitch(b):return [28,48,60,88,102,40,67,84,108,52,55,72][(b//3)%12]
def dense(t,b,i=0):
 # Stable four-op signal and a separate WAVE table per note, rekeyed on every block.
 if t==6:
  v=[7,96,0,4,70,95,64,1]+[0,7,64,94,0,0,1,100]*4+[9]*4+[27,96,100,20]
  return {p[0]:op.packed(j,v) for j,p in enumerate(op.params)}
 if t==7:
  v=[50+(b*19+i)%30,117,127,82,63+(17*i+b)%64,47,105,82,64,115,93,42,110,97,96,64,1,95,79,80,68,59]
  return {wave_layout.slots[j]:wave_layout.raw(j,k) for j,k in enumerate(v)}
 return patch82(t,{5:56,8:60,9:34,10:57,11:61,12:62,13:60,14:93}[t])
