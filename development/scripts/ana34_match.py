from ana_test import *
from ana34_demo import render
for mods in [[0,0,0,0,0,64,0],[64,0,0,0,0,64,0],[86,107,0,0,0,64,0],[85,40,86,0,21,30,79],[31,0,50,22,0,100,0]]:
 v=w.defaults.copy();v[15:]=mods
 x,_=play(mem,v,n=4)
 y=list(render(v,60,128))
 err=max(abs(a-b) for a,b in zip(x,y))
 print(mods,err,flush=True)
 assert err<.006
