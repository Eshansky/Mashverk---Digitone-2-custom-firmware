from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
slides=[]
for t,page,knob in [(7,1,1),(9,2,6),(10,0,4),(8,0,1)]:
 init(t)
 slides.append(render())
 put(sy['smp_knob_code'],knob+1);put(sy['smp_knob_at'],rd(0x4058e8d4))
 slides.append(render())
 put(sy['smp_knob_code'],0)
png('turn',slides,2,3)
png('turnWave',slides[:2],2,4)
