"""TDM RX and the 16 voice test in the same SHARC blocks."""
exec(open(str(__import__('pathlib').Path(__file__).with_name('waves131.py'))).read().split('for fl in')[0])
for slot in (0,64):
 x=new()
 for k,args in src.items():put(x,k,*args)
 v=[64,80,15,1,24,47,102,6,64.07,70,33,51,16,53,91,8,64,54,0,63,85,17,45,13]
 cost=[]
 for j in range(129):
  serial=x.s.mem.r(e.LAST)+1
  off=248*(serial-1)
  n=100000 if not slot else (10000<<8)|64
  data=[0x6a71,serial,slot,n&65535,n>>16,off&65535,off>>16]+[12345]*248
  data+=[(sum(data)+0x1d0f)&65535]
  for pg in [0,1]:
   for i,w in enumerate(data):
    addr=e.SM.TDM_RX+pg*2048+4*((i>>3)*16+8+i%8)
    x.s.mem.w(addr,(0xa50000|w)<<8)
  a,c,s=block(x,j,v,16,124,10);cost.append(c)
  assert not s
 count=x.s.mem.r(e.LAST)
 print('slot',slot,'ACKs',count,'peak',max(cost),'avg',np.mean(cost[32:]),'skip',s)
 assert count>123
