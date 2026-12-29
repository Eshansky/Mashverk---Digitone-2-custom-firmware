"""HW113a — keep HW113 intact and select B for CZ and WEST."""
from pathlib import Path
import shutil
p=Path(__file__).resolve().parent
src=p.parent/'icons113'
for d in ('cf','stage','fresh','sections107'):(p/d).mkdir(exist_ok=True)
for f in [*src.glob('*.inc'),src/'extra.S',src/'symbols',src/'symbols.json',src/'ret',src/'cf/op4.bin',src/'cf/tables.bin',src/'tables.bin',*list((src/'fresh').glob('*.bin'))]:
 shutil.copyfile(f,p/f.relative_to(src))
for f in [*src.glob('*.py'),src/'TWIN-Bank.command',src/'candidate.sh',src/'test.sh',src/'panels.cjs',src/'README-RU.md']:
 if f.stem in ('fork','publish113','linked','isolation'):continue
 s=f.read_text().replace("icons113","icons113a").replace('HW113','HW113a').replace("'113'","'113a'").replace("'113.snap'","'113a.snap'").replace('c-113-main','c-113a-main').replace('cold.py 113 zero','cold.py 113a zero')
 if f.stem=='artwork':
  s=s.replace('choice=[1,1,1,2,1,1,1] # names win when the A/B captions differ','choice=[1,1,1,2,2,2,1] # CZ: two prisms. WEST: patch cables.')
 if f.stem=='build113':
  s=s.replace("print('HW112 DSP identical, only TWIN UI callback relocated to',hex(ui['wr_poll']))","print('HW112 DSP identical, TWIN UI callback at',hex(ui['wr_poll']))")
 if f.stem=='matrix':
  s=s.replace('twin112-final','icons113').replace("'KICK','TWIN'","'KICK','TWIN','MIDI'").replace("changed=={'CHIP','CZ','WEST'}","changed=={'CZ','WEST'}").replace('Eight other custom SYN icons','Ten remaining icons')
 if f.name=='README-RU.md':
  s=s.replace('у CZ PHASE сдвинутые волны, у WEST закат над горами','у CZ PHASE две призмы, у WEST патч-кабели')
 (p/f.name).write_text(s)
