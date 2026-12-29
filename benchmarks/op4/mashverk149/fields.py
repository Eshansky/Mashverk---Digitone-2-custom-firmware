import struct
f=open('../wt144/cf.bin','rb').read()
def s(p):
 if 0x40000400<p<0x40400000:return f[p-0x40000400:].split(b'\0',1)[0][:26].decode('ascii',errors='ignore')
 return hex(p)
for i in range(320):
 a=struct.unpack_from('>15i',f,0x1f7f94-0x400+60*i)
 if a[0] in (*range(5,16),26):print(i+1, *a[:6],s(a[10]),s(a[12]))
for a in [0x1d88d8,0x287b04]:print(struct.unpack_from('>48I',f,a-0x400))
