from ana_test import *
import mini_layout as a,ana_test
w.slots=a.slots;w.raw=a.raw
orig=h.set_mnm
h.set_mnm=lambda t,k:orig(11,k)
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw23/op4.bin').read_bytes())
for n in (0,1,2):
 v=a.defaults.copy()
 if n==1:v[12:14]=[99,30];v[1:3]=[3,3]
 if n==2:v[1]=0;v[5]=1;v[9]=3;v[15]=22
 ana_test.mem=old
 x,tx=play(old,v,8,trigs=(0,4))
 ana_test.mem=mem
 y,ty=play(mem,v,8,trigs=(0,4))
 diff=max(abs(i-j) for i,j in zip(x,y))
 print('case',n,'peak delta',diff,'render',max(tx),max(ty),flush=True)
 assert diff<1e-5
