from pathlib import Path
src=Path('scripts/lpg_verify.py').read_text().split("if __name__")[0]
src=src.replace('  st.pc_sw=F.SW','''  st.pc_sw=F.SW
  for k,v in [(67,127 if i%2 else 0),(66,0 if i%4<2 else 127),(68,127 if i%7 else 0)]:
   h._half(M.frame_offset(k)+146*track,v<<8)
  for a0,v0 in h.mem.w.items():poke(st,a0,v0)''')
src=src.replace('.25+(.125 if j%2 else -.125)', '.78*math.sin(.064*(32*i+j)) if i<128 else 0')
src=src.replace('  result.append([round', '''  assert all(math.isfinite(val(a+k*4)) and abs(val(a+k*4))<20 for k in (0,1))
  result.append([max(map(abs,x)),round''')
exec(src)
y=run(0,res=127,track=15,n=180)
assert y[-1][0]<1e-4
print('LPG sweep PASS',max(row[0] for row in y))
