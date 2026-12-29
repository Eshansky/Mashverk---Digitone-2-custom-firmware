from notes131 import *
from route129 import reader,files
src={}
for k in (1,51):
 tag=files[k].stem
 buf=reader(files[k])
 src[k]=(np.frombuffer(buf[64:],dtype='>i2'),int(tag[6:11])/10000)
 print(tag,len(buf))
for fl in (0,6,7,8,9,10):
 for n in (8,16):
  x=new()
  for k,args in src.items():put(x,k,*args)
  param=ly.initial[:]
  param[:]=[64,80,15,1,24,47,102,6,64.07,70,33,51,16,53,91,8,64,54,0,63,85,17,45,13]
  speed=[];sig=[];skip=0
  for j in range(136):
   a,c,s=block(x,j,param,n=n,bpm=124,fl=fl)
   speed.append(c);sig.append(a);skip|=s
  live=np.count_nonzero(np.max(np.abs(sig[32:]),axis=(0,2)))
  print('filter',fl,'voices',live,'avg',round(np.mean(speed[32:]),2),'peak',round(max(speed),2),'skips',hex(skip))
  assert live==n and not skip and max(speed)<95
