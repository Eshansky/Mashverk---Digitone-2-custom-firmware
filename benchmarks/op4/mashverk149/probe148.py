from scene148 import *
for m,s in [(0,1),(1,1),(1,2),(1,3),(4,31),(4,30)]:run(m,s)
for v in (32,64,96):
 for m,s in [(0,1),(1,2)]:run(m,s,perf=(0,0,v,v))
