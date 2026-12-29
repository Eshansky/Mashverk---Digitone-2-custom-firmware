from op4_coldfire import *
for a0 in (0x42430000,0x44640000,0x44500000,0x40290000):
 u.mem_write(a0,Path('../benchmarks/op4/hw41/%08x.bin'%a0).read_bytes())
u.mem_write(0x42431a6c,b'\0')
def name(p):
 if not p:return ''
 return bytes(u.mem_read(p,33)).partition(b'\0')[0].decode('ascii','replace')
def row(i):
 p=0x468fffcc+60*i
 return (i,rd(p),rd(p+4),name(rd(p+48)),name(rd(p+56)))
def page(a):
 if not a:return 'NONE'
 return name(rd(a))+' '+str([rd(a+8+4*i) for i in range(8)])
if __name__=='__main__':
 for i in range(39):print(i,page(call(0x400c2474,i)))
 for n in range(8):print('F',n,page(call(0x400c24b0,n)))
 for t in range(15):
  u.mem_write(kit+52+222,bytes([t]))
  for j in range(call(0x400c24d2,t)):print(t,j,page(call(0x400c24ee,t,j)))
 for i in range(1,349):print('record',*row(i))

