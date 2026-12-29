def fmt(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 def literal(p):
  s=b''
  while len(s)<48:
   c=bytes(u.mem_read(p+len(s),1))
   if c==b'\0':break
   s+=c
  return s
 fmt=literal(rd(a+8))
 import re
 args=[]
 for idx,code in enumerate(re.findall(rb'%[-+ #0-9.]*([sdicux])',fmt)):
  n=rd(rd(a+12)+4*idx)
  if code==b's':args.append(literal(n) if n else b'')
  elif code in [b'i',b'd'] and n>=2**31:args.append(n-2**32)
  else:args.append(n)
 t=fmt%tuple(args)
 u.mem_write(rd(a+4),t+b'\0');uc.reg_write(UC_M68K_REG_D0,len(t))
