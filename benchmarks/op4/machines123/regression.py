from response import *
def pkt(j,m,k,voices=2):
 if m in (6,7):return frame(j,m,k,n=voices,v=standard(m)[:7]+[0])
 if m in (2,3,4):
  a=[d[3] for d in fx[m-2][1]]
  if m==3:a[0]=16;a[4]=0
  m={2:0x4000,3:0x7000,4:0x5000}[m]|((j%8)<<9)|a[(j+7)%8]
 elif m==1:m=0xb053
 elif m==5:m=0
 elif m==0:m=0x1380
 return frame(j,m,k,n=voices)
def legacy():
 x,y=Run(base),Run(new);lft,rgt=capture(x.x),capture(y.x);sig=hashlib.sha256()
 for i,m in enumerate((5,0,1,2,3,4,6,7)):
  a=[]
  for b in range(96):
   j=i*96+b
   q=pkt(j,5 if m>=6 else m,i)
   x.go(q);y.go(q if m<6 else pkt(j,m,i))
   out,tracks=verify(x.x,y.x,lft,rgt)
   a.extend(out);sig.update(out.tobytes())
  print('HW122 comparison',m,i,round(float(np.max(np.abs(a))),5),'bit match',flush=True)
 print('768 frames PASS',sig.hexdigest())
def isolation():
 z=Run(new);hits=0;silent=[];old=False
 ep=int(re.search(r'exit (0x[\da-f]+)',(new.p/'dspbuild.log').read_text())[1],16)
 def tap(s,ins):
  nonlocal hits
  a=s.mem.r(Pr.BUFFERS)
  if s.pc==0xbda195 and a:
   for i in range(32):s.mem.w(a+4*i,0)
   hits+=1
  if s.pc==ep and a:
   silent.extend(e.as_float([s.mem.r(a+4*i)for i in range(32)]))
 z.s.on_insn=tap;z.s.on_insn_pcs={0xbda195,ep}
 for q,m in enumerate((3,7,3,7)):
  silent.clear();hits=0
  # Poison the beginning of the capture before changing owner.
  for x in range(4096):z.mem.w(0x84800000+4*x,0x3edace00)
  for b in range(96):
   j=q*96+b
   packet=pkt(j,m,0,1) if m==3 else frame(j,m,0,v=[0,127,0,127,0,0,0,127])
   z.go(packet)
   assert not z.r(G.SKIPMASK)
  print('switch',m,hits,len(silent),max(map(abs,silent)),hex(z.r(0x200de000+120)))
  assert hits>=92 and len(silent)>2400 and max(map(abs,silent))==0
 print('Reverse and Dub shared capture isolation PASS')
if __name__=='__main__':
 if 'isolate' in sys.argv:isolation()
 else:legacy()
