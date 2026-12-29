from response import *
import response as r
# Saturated 14-bit TIME emitted by the controller for 60 BPM and 1/4 dotted.
params=[127,70,0,127,127,0,0,127]
def send(j,m,k,v=None,pars=None):
 return frame(j,0x6080|((j%8)<<9)|params[(j+7)%8],0,trig=(j%128==1))
r.frame=send
a=r.response(7,0,n=4120)
n=65532
print('Audible returns beyond the first two wraps',len(a),a[[0,n,2*n]],flush=True)
assert not a[1:n].any() and a[n]>.40 and .19<a[2*n]<.22
print('65532 samples, 2 wraps, priming silence and first feedback PASS')
