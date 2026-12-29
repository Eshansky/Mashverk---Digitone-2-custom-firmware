from profile143 import *
from synth143 import LUT,TMP
for t in (20,21):
 xs=[Run(Old),Run(local127)]
 for j in range(22):
  for x in xs:x.go(packet143(t,j,1))
  for a,b,n in [(xs[0].r(C['sbase'])+56,xs[1].r(C['sbase'])+56,16),(0x200bf040,TMP,32),(0x257ee8,0x257ee8,64),(0x200ee000,0x200ee000,512)]:
   A,B=[floats(x,k,n)for x,k in zip(xs,[a,b])]
   if A.tobytes()!=B.tobytes() and j in [0,1,9,16,21]:
    q=np.nonzero(A.view('uint32')!=B.view('uint32'))[0];print(t,j,hex(a),len(q),q[:4],A[q[:3]],B[q[:3]])
