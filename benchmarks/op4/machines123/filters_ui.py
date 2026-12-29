from pathlib import Path
exec(Path(__file__).with_name('ui.py').read_text().split("exec(compile(source")[0])
exec(source[:source.index('# Actual FX vector')])
src=Path('scripts/track_eq70_test.py').read_text()
exec(src[src.index('constant(0x40030e66'):src.index('assert ids()==')])
exec((y/'ui.py').read_text().split('import zlib\ndef show')[1].split('def ids()')[0].join(['import zlib\ndef show','']).replace('handler()','rd(vt+16)'))
from fx100 import filters
for k in range(3):
 u.mem_write(snd+223,bytes([8+k]))
 print(ids())
 assert ids()==[45,46,47,48,393+3*k,394+3*k,395+3*k,49]
 for j,v in zip(ids(),[12,67,80,43]+[t[3]for t in filters[k]]+[74]):
  call(0x40037b74,ps,j,v<<8,0,0,1,1)
  assert (call(0x4006538e,view,j,ps+3500)&65535)==v<<8,(j,v)
 show('flt'+str(k))
 assert page(1)==13 and page(0)==12
