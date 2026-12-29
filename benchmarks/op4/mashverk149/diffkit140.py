from pathlib import Path
exec(Path(__file__).with_name('kits136.py').read_text().split('for n in range(10):')[0])
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob);a=savekit();b=(X/f'control{n}.bin').read_bytes()
 print(n,len(a),[(i,x,z)for i,(x,z)in enumerate(zip(a,b)) if x!=z][:16])
