import bankemu as em
import random,hashlib
rng=random.Random(2109)
d=em.Disk();em.mark(d);g=em.Emu(d)
assert g.boot()[:2]==(4,2)
slots={};names={};key=lambda n:('/snd%03d\0'%n).encode()
def file(n):
 x=em.fixture(64+2*n);return x[:64]+rng.randbytes(len(x)-64)
def check():
 status=g.ask(124,em.STATUS);n=em.status(status)
 assert n[:2]==(4,2) and n[4]==len(slots)
 assert n[6]==sum((len(f)+3)&~3 for _,f in slots.values())
 assert int.from_bytes(status[45:49],'big')+(int.from_bytes(status[49:53],'big')<<32)==sum(1<<k for k in slots)
 idx=g.ask(16,b'/\0')
 for k in sorted(slots):
  nm,x=slots[k]
  assert idx[10:].startswith(key(nm)[1:])
  idx=idx[9+len(key(nm)):]
  em.fetch(g,key(nm),x)
 assert not idx
def restart():
 global g
 check()
 n=len(d.w);del g;em.gc.collect()
 g=em.Emu(d);g.boot();assert n==len(d.w)
 check()
for i in range(256):
 n=len(d.w)
 if i<64 or not slots or (len(slots)<64 and rng.random()<0.38):
  num=rng.choice(sorted(set(range(92))-set(v[0] for v in slots.values())))
  k=next((k for k in sorted(names) if names[k]==num),next(j for j in range(64) if j not in slots))
  data=file(rng.randrange(1,1600));em.upload(g,data,key(num))
  slots[k]=(num,data);names[k]=num
 elif rng.random()<.49:
  k=rng.choice(sorted(slots));num,x=slots.pop(k)
  assert g.ask(32,key(num))==b'\1'
  assert not g.ask(34,key(num))[0]
 else:
  k=rng.choice(sorted(slots));num,x=slots[k]
  data=file(rng.randrange(1,1600))
  path=('/TWIN-REPLACE-%02d-'%(k+1)).encode()+key(num)[1:] if i%2 else key(num)
  em.upload(g,data,path)
  slots[k]=(num,data)
 assert n<len(d.w) and all((a-em.FIRST)//2048==k for a,l in d.w[n:])
 if i%32==31:
  restart();print(i+1,'edits, active',len(slots),'all saved IDs, order, CRC and audio bytes exact after reboot')
print('256 edits + 8 remounts. All mutations limited to target slot. PASS')
