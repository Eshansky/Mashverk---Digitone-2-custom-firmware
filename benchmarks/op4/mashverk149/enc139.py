from pathlib import Path
exec(Path(__file__).with_name('enc135.py').read_text().split('oid=ly.ids[:2]')[0])
oid=[252,0,256];slots=[38,0,43]
rows=[[rd(call(0x400c24ee,19,0)+8+4*k) for k in range(8)]]
assert rows[0][:2]==[252,256]
for d in [-1,1]:
 for j in range(2):
  writeval(2*j,64<<8)
  vals=[turn111(0,j,d*6) for k in range(100)]
  print(d,j,vals[:8],vals[-1])
  assert (vals[0]-16384)*d>=0 and all((b-a)*d>=0 for a,b in zip(vals,vals[1:])) and vals[-1]==(0 if d<0 else 32512)
print('PASS BUS GAIN and WID full sweeps without wrap')
