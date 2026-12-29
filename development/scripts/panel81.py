"""Instruction counts for identical panel and 16-voice control cases."""
from pathlib import Path
import json
def run(rev):
 src=Path('scripts/live81_ui.py').read_text().split("if rev=='77':\n func(1)")[0]
 base=Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW'+rev)
 setup=Path('scripts/live77_ui_test.py').read_text()
 if rev=='80':
  base=base.replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw81/env.json')
  setup=setup.replace('../benchmarks/op4/hw41/symbols.json','../backups/pre-hw81/symbols.json')
 src=src.replace("src=Path('scripts/live77_ui_test.py').read_text()", "src=setup").replace("exec(startup)","exec(base)\nexec(startup[startup.index('dest='):])")
 e=dict(base=base,setup=setup)
 exec(src,e)
 exec('screen=0x44040000\n'+Path('scripts/perf81_render.py').read_text().split('screen=0x44040000')[1].split('clock(0xffffff00)')[0].lstrip(),e)
 u=e['u'];counts={};calls=[0]
 def hit(uc,pc,length,data):calls[0]+=1
 u.hook_add(e['UC_HOOK_CODE'],hit)
 def measure(k,fn):
  calls[0]=0
  value=fn()
  counts[k]=calls[0]
  return value
 e['clock'](120)
 frame=0x80005e60
 for i in range(16):
  key=e['kit']+52+1163*i
  e['put'](0x800052a8+i*4,key)
  e['put'](0x80005e60+348+146*i,110<<24)
  u.mem_write(key+222,b'\x07')
 def tick():e['call'](e['env']['env_tick'])
 measure('idle',tick)
 e['openclose']()
 pics=[measure('PERF',e['display'])]
 e['setpos'](0,40)
 pics.append(measure('FILT popup',e['display']))
 measure('FILT16',tick)
 e['setpos'](2,56)
 measure('FILT + DUB',tick)
 e['switch']()
 pics.append(measure('track mask',e['display']))
 e['openclose']()
 for i in range(16):
  key=e['kit']+52+1163*i
  for k,v in [(8,512),(9,4096),(10,0),(11,256),(12,127<<8),(14,256),(15,127<<8),(16,65535)]:
   e['call'](e['env']['ext_set'],key,k,v)
 tick();tick()
 measure('Pulse Gate 16',tick)
 return counts,pics
a,p=run('80');b,q=run('81')
assert p==q and all(a.values()) and all(b.values())
print(json.dumps([a,b]))
print('Identical panel bitmaps PASS')
