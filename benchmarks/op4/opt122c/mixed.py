from fixture import *
import cand
if __name__=='__main__':
 for k,n in [(17,10),(16,9),(17,11),(17,12)]:
  for fx in (1,0):
   if n>10:test(old,k,n,fx,256)
   test(cand,k,n,fx,256 if n>10 else 1152)
