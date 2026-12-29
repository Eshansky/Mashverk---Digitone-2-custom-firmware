from pathlib import Path
exec(Path(__file__).with_name('live133.py').read_text().split('mask=0x405c5600')[0].replace("p=Path(__file__).parent","p=Path(__file__).parent/'../wt138'"))
print(hex(ctx),hex(read(ctx+60)),hex(call(read(read(ctx)+40),ctx)),hex(read(ctx+48)))
def diff(func,*a):
 b=u.mem_read(seq,122478)
 print('ret',hex(call(func,*a)))
 c=u.mem_read(seq,122478)
 d=[i for i in range(len(c)) if c[i]!=b[i]]
 print(len(d),' '.join('%d:%02x>%02x'%(i,b[i],c[i]) for i in d[:60]))
for pos in [5,2,9]:diff(0x40054690,ctx,pos,1,1)
print(u.mem_read(seq+1152,48).hex(),u.mem_read(seq+122176,60).hex(),u.mem_read(seq+27216,48).hex(),u.mem_read(seq+76368,26).hex())
diff(0x40050a4e,ctx,17)
ptr=0x405c5600
u.mem_write(ptr,struct.pack('>III',ptr+12,ptr+24,ptr+24)+bytes([60,0,255,255,64,1,90,16,67,2,127,32]))
diff(0x400350b6,read(ctx+48),0,2,ptr)
print(u.mem_read(seq+27216,48).hex(),u.mem_read(seq+80464,32).hex())
print(u.mem_read(0x4020ec20,64).hex())
print('len',read(seq+122196,2),read(seq+122201,1))
for i in range(1189,1701,128):print(i,u.mem_read(seq+i,24).hex())
diff(0x4003ceee,model,0,5,35,124<<8)
print('t',hex(read(ctx+60)),read(0x42431a6c,1))
for t,st,k in [(1,7,35),(0,5,45),(0,127,32),(15,11,44)]:diff(0x4003ceee,model,t,st,k,25<<8)
