from phase141 import *
for t in (17,18):
 for n in (4,16):
  for mode in (0,1):
   def scene(j):
    if t==17:return {1:12,2:38,3:18,4:55,5:78,6:75,16:(3*j)%128 if mode else 64,17:48 if mode else 0}
    return {0:54.1,1:116,2:39,5:116,6:121,7:j%12,8:80.3,9:85,10:37,11:127,13:114,14:119,15:(j+4)%12,17:95,18:127*mode,20:111,22:2}
   print('active',mode)
   run(t,scene,n,60)
