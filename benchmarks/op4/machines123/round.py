from live105 import *
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
def name(a):return bytes(u.mem_read(a,16)).split(bytes(1))[0]
for t in range(11):
 d=call(0x400c24b0,t)
 print(t,name(call(0x400dc3a4,t)),name(rd(d)) if t>=6 else hex(d),[rd(d+8+4*j) for j in range(8)])
 if t>=8:
  i=393+3*(t-8)
  assert [rd(d+8+4*j) for j in range(8)]==[45,46,47,48,i,i+1,i+2,49]
  for k in range(18):assert [call(0x400dc02a,s,k,t) for s in [67,66,68]]==[i,i+1,i+2]
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob);assert savekit()==(X/f'control{n}.bin').read_bytes()
 for t in range(16):
  a=snd(t);kind=6+t%2
  u.mem_write(a+223,bytes([(n+t)%11]))
  call(env['select97'],a,0,kind)
  for j in range(8):
   v=(t*13+j*27+n*9)%128
   val(t,120+j,v)
   assert call(env['id105'],a,120+j)==(0 if kind==7 and j==4 else 377+8*(kind-6)+j)
   assert ext(a,13 if j==7 else 8+j+(j>=5))&127==(min(1,v) if kind==7 and j==4 else v)
 expected=state()
 data=savekit();loadkit(blob);loadkit(data)
 for t in range(16):
  a=snd(t)
  assert u.mem_read(a+223,1)[0]==(t+n)%11,(t,n,u.mem_read(a+223,1))
  assert [v&127 for v in row(a)[8:16]]==[v&127 for v in expected[t][8:16]]
  assert row(a)[13]==expected[t][13]
 assert savekit()==data
print('160 track round trips, 11 filters and both inserts PASS')
