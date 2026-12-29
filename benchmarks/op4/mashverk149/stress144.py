from test144 import *
for n in (14,15,16):sample(n,fx=8,frames=48)
for fx in [5,8,4,7]:sample(fx=fx,frames=48,multi=4,fl=1 if fx!=5 else 0)
sample(fx=8,frames=64,pressure=120000)
