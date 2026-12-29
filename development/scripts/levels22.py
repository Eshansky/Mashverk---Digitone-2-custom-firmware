from ana_test import *
import sys,importlib,statistics
typ=int(sys.argv[1])
a=importlib.import_module({7:'wave',8:'chip',9:'cz17',10:'ana',11:'mini'}[typ]+'_layout')
w.slots=a.slots;w.raw=a.raw
orig=h.set_mnm
h.set_mnm=lambda t,k:orig(typ,k)
x,t=play(mem,a.defaults,16)
print(typ,'RMS',20*math.log10(statistics.mean(z*z for z in x)**.5),'peak',max(map(abs,x)),'steps',max(t),flush=True)
