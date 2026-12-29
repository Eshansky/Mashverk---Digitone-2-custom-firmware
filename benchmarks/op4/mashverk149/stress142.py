from test142 import *
for t in (20,21):
 for mode in (0,1,2):
  def a(k):
   if mode==0:return {j:127 for j in range(8)}
   if mode==1:return {j:0 for j in range(8)}
   return {j:(7*k+33*j+18)%128 for j in range(8)}
  ph,y=run(t,a,16,56)
