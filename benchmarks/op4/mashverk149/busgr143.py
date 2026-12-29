from pathlib import Path
s=Path(__file__).with_name('test138.py').read_text().split("if __name__==")[0]
s=s.replace('  rx(x,j)','''  rx(x,j)
  if j>40:
   v=[(rd(SH+96+4*(t//4))>>(t%4*4))&15 for t in range(16)]
   assert not any(v[:1]+v[2:]),(j,pair,v)
   meters.append(v[1])''')
exec(s)
for n,params in [(4,{}),(2,{'mix':0}),(10,{'ratio':0}),(14,{'span':0}),(4,{'mix':64})]:
 meters=[]
 group(n,frames=78,**params)
 print('T2 GR segments',n,params,min(meters),max(meters))
 assert (max(meters)>0)==(n==4)
print('PASS BUS stereo, own track meter, mix, range and 1:1')
