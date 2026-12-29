from pathlib import Path
exec(Path(__file__).with_name('kits138.py').read_text().split('for n in range(10)')[0])
for n in range(4):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 a=savekit();b=(X/f'control{n}.bin').read_bytes()
 print(n,len(a),len(b),[(i,(i-60)%359,x,z)for i,(x,z) in enumerate(zip(a,b))if x!=z][:10])
 print([u.mem_read(snd(t)+222,1)[0] for t in range(16)])
 for t in range(16):u.mem_write(snd(t)+222,b'\x13')
 a=savekit()
 print("stored", [(i,(i-60)%359,x,z)for i,(x,z) in enumerate(zip(a,b)) if x!=z and x==19][:4])
 loadkit(a);print(u.mem_read(snd(0)+94,4).hex())
