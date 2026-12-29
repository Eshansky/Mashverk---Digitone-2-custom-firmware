from pathlib import Path
s=Path(__file__).with_name('motion144.py').read_text().split("if __name__==")[0]
s=s.replace("words += [src,","words += [src[t] if isinstance(src,list) else src,")
s=s.replace("if src>>a&1","if (int(np.bitwise_or.reduce(src)) if isinstance(src,list) else src)>>a&1")
exec(s)
for inputs in [[7,56,448,3584],[0x17f,0xefe,0xffe,0x17f],[4095^2**t for t in range(4)]]:
 dry=test(str(inputs)+' clean',groups=4,src=inputs)
 for k,z in enumerate(inputs):
  picked=[t for t in range(12)if (1<<t)&z]
  check=sum(dry[0][17:56,t]for t in picked)
  assert np.array_equal(check,dry[1][17:56,15-k])
 fx=test(str(inputs)+' 16 OP-4 ACID WAVEFOLD + 4 ACID COMP',groups=4,kind=8,mode=10,fx=0x6000,fl=10,src=inputs)
 assert np.isfinite(fx[2]).all()
print("PASS independent, crossing, near-full groups")
