from test144 import *
from testcf145 import hit
import inspect
body=inspect.getsource(scenario)
body=body.replace("  loads.append(x.go","  prev=rd(SH);transmit(x,j);ok+=rd(SH)-prev\n  loads.append(x.go").replace("  ok+=rx(x,j)","")
body=body[:body.index('  if seq and 103')]+'''  if seq and j==103:hit(1,full=True)
  if seq and j==128:hit(1,flags=0x7801,locks=[(90,17<<8)],full=True)
  if seq and j==150:hit(1,full=True)
'''+body[body.index('  fbuf='):]
body=body.replace("assert len(pair)==2,","assert len(pair)==0,")
body=body.replace(" hist=[];loads=[];ok=0"," half(snd(1)+20+85*2,0);half(snd(1)+20+81*2,0)\n hist=[];loads=[];ok=0")
body=body.replace('  out=np.frombuffer', '''  if j in [24,68,125,180]:print('follow',follow,'row',row(snd(1))[:8],'levels',[r16(SH+8+k*2)for k in range(5)],'vol',rd(0x4689f218))
  out=np.frombuffer''')
exec(body)
for k in [1,2,6]:scenario('check',follow=k)
