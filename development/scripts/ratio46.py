from motion45_test import *
def check(cd,rd,dc,dr,base=7,fin=64):
 v=sc.defaults.copy();v[8:10]=base,fin
 v[16:]=[24,35,64,3,0,1,cd,64+dc,127,0,64,1,127,0,rd,64+dr]
 y,r=playvoice(v,12,trigs=tuple(range(12)) if not cd else (0,))
 for a,b in r:
  rat=(base+1)*.25;fine=fin-64
  for dest,depth,src in [(cd,dc,a[4]),(rd,dr,a[9])]:
   amount=depth*src
   if dest in (11,12):
    rat=max(.25,min(32,rat+amount/4))
    if dest==12 and amount:rat=math.floor(rat*4+.5)*.25
   if dest==13:fine=max(-64,min(63,fine+amount))
  assert abs(b[8]-rat)<.00001 and abs(b[9]*1200-fine)<.0001,(cd,rd,a[4],a[9],b[8],rat,b[9]*1200,fine)
 print(cd,rd,dc,dr,'OK',flush=True)
for dst in (11,12,13):
 check(dst,0,7,0)
 check(0,dst,0,-7)
check(11,12,7,0)
check(12,13,8,6)
check(12,13,63,63,127,127)
check(11,13,-64,63,0,0)
print('RATIO PASS')
