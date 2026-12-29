from op4_probe import *
for i in [*range(238,263),*range(285,326)]:
 r=struct.unpack_from('>15I',b,0x401f7f94+60*i-cf.BASE)
 f=r[12]-cf.BASE;txt=b[f:f+10].split(b'\0')[0]
 print(i,*r[:2],*[x//256 for x in r[2:5]],hex(r[9]),txt[:6])
Path('../benchmarks/op4/main.bin').write_bytes(b)
