from pathlib import Path
exec(Path("scripts/hw49_stress.py").read_text().split("# Relocate")[0])
base=m2.word(init.state,PP.BUFFERS)
for a in range(0x240000,0x260000,4):
 x=m2.word(init.state,a) or 0
 if base<=x<base+2048: print(hex(a),hex(x), (x-base)//128)
