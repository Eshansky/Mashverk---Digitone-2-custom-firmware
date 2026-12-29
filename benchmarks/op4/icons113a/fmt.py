def fmt(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 fmt=bytes(u.mem_read(rd(a+8),48)).split(b'\0')[0]
 if fmt==b'%s':t=bytes(u.mem_read(rd(rd(a+12)),40)).split(b'\0')[0]
 elif b'%d' in fmt:t=fmt%rd(rd(a+12))
 else:assert b'%' not in fmt,fmt;t=fmt
 u.mem_write(rd(a+4),t+b'\0');uc.reg_write(UC_M68K_REG_D0,len(t))
