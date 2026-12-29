from west_test import *
def playvoice(v,n=12,**kw):
 rows=[]
 def inspect(s):
  def val(a):return struct.unpack('<f',struct.pack('<I',word(s,a) or 0))[0]
  a=dsp.MNM_RENDER_DM
  rows.append(([val(a+512+4*i) for i in range(11)],[val(a+4*i) for i in range(32)]))
 y,t=play(mem,v,n,capture=inspect,**kw)
 assert all(math.isfinite(x) and abs(x)<=.951 for x in y)
 return y,rows
if __name__=='__main__':
 v=sc.defaults.copy();v[16:24]=[0,0,64,3,0,1,1,127];v[24:]=[127,0,64,2,127,1,2,127]
 x,r=playvoice(v,18)
 for a,b in r:print(round(a[4],3),round(a[9],3),round(b[3],3),round(b[4],3))
