from pathlib import Path
exec(Path(__file__).with_name('preview137.py').read_text())
def meter(src,gain):
 at=0x4689f000
 put(at,rd(at)+1,0)
 u.mem_write(at+8,bytes(32))
 if src:u.mem_write(at+8+(src-1)*2,struct.pack('>H',gain))
 call(env['env_tick'])
def frame(s,g,args,d,lk=(),toggle=0):
 meter(s,g)
 return draw137(s,args,d,lk,toggle)
demo=[frame(1,14832,(20,70,83,53),90),frame(16,5822,(42,16,120,85),67,(),1)]
png('Follower137',demo,1,5)
png('Mod137',[frame(0,0,(20,70,83,53),90)]+demo+[frame(1,23305,(2,4,120,24),90,[322,323])],2,5)
print('PASS meter preview')
