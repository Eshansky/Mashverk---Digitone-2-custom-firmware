from lab97 import *
exec(Path("scripts/arp37_test.py").read_text())
for size in [2,3,4,5,7]:
 notes=[55,59,60,64,67,71,74][:size]
 a=run_mode(Emu(),5,rng=0,notes=notes,steps=32*size,state=0x5eed)
 b=run_mode(Emu(),6,rng=0,notes=notes,steps=32*size,state=0x5eed)
 def good(x):return sum(sorted(x[i:i+size])==notes for i in range(0,len(x),size))
 print('notes',size,'perfect permutations in 32 SHUF',good(a),'RAND',good(b),'SHUF repeated across boundaries',sum(a[i-1]==a[i] for i in range(size,len(a),size)))
 assert good(a)==32 and good(b)<32
print('Short chords PASS')
