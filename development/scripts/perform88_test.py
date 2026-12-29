"""Replay both packed panels and compare actual OLED bits to the original OS title routine."""
from pathlib import Path
from verify88 import BUILD,OUT,SHA,BASE,previous_sha
import hashlib
assert __debug__
dest=OUT/'checks'
work=Path('../benchmarks/perform88')
def run(revision):
 path,sha=(BUILD,SHA) if revision==88 else (BASE,previous_sha)
 assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
 assert path.read_bytes()==Path('../builds/OP4-HW%d-candidate.syx'%revision).read_bytes()
 d=dest if revision==88 else work/'control'
 d.mkdir(exist_ok=True)
 ui=Path('scripts/live81_ui.py').read_text().replace('HW81','HW%d'%revision)
 ui=ui.replace('exec(startup)','exec(startup)\ndest=screen_dir')
 pre=ui.split("if rev=='77':\n func(1)")[0]
 env=dict(screen_dir=d)
 if revision==88:
  exec(ui,dict(env))
 render=Path('scripts/perf81_render.py').read_text()
 render=render.replace("Path('scripts/live81_ui.py').read_text()","panel_src").replace('HW81','HW%d'%revision)
 render=render.replace("out=Path('../benchmarks/op4/hw41')","out=screen_dir")
 if revision==88:
  status=Path('scripts/perf81_status.py').read_text().replace("Path('scripts/perf81_render.py').read_text()","render_src")
  exec(status,dict(env,panel_src=ui,render_src=render))
 env['panel_src']=ui
 exec(render,env)
 raw=(d/'perf81-all.bin').read_bytes()
 assert len(raw)==1024*641
 return [raw[i:i+1024] for i in range(0,len(raw),1024)],env

def pixels(frame):
 return {(x,y) for x in range(128) for y in range(64) if frame[x*8+7-y//8] & (1<<(y&7))}
def title(env,name):
 call,c,u=env['call'],env['c'],env['u']
 obj=0x44507eb0
 font,height=call(0x40115d04,obj),call(0x40115ea2,obj)
 assert (font,height)==(0x4028fa9c,10)
 u.mem_write(c+32,bytes(1024))
 u.mem_write(0x8006a100,name+b'\0')
 call(0x401153f4,c,font,18,64-height,0xffffffff,0x8006a100)
 glyphs=pixels(bytes(u.mem_read(c+32,1024)))
 assert glyphs and min(x for x,y in glyphs)==18 and max(y for x,y in glyphs)<10
 return glyphs

def main():
 old,_=run(87)
 new,e=run(88)
 assert new[1:639]==old[1:639]
 print('638 encoder positions including popups match HW87, bit for bit.')
 for i in (0,639,640):
  a,b=pixels(old[i]),pixels(new[i])
  caption=title(e,b'TRACKS' if i else b'PERFORM')
  unchanged={(x,y) for x,y in a if not (15<=x<90 and y<10)}
  if i:
   instruction={(x,y) for x,y in a if 10<=y<21}
   assert instruction and min(y for x,y in instruction)==11 and max(y for x,y in instruction)==15
   shifted={(x,y+3) for x,y in instruction}
   unchanged=(unchanged-instruction)|shifted
   assert not any(y in (10,11,12,13,19,20) for x,y in b)
  assert b==unchanged|caption,(i,len(b^(unchanged|caption)))
  print('Native title and layout verified',i,len(caption),'pixels in title')
 print('All pixels match stock title, original controls and 3 px caption shift. PASS',SHA)
if __name__=='__main__':main()
