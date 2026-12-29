from lab107 import *
src=Path('scripts/init69_test.py').read_text()
src=src[:src.index('assert len(INIT)==')].replace("Path('../benchmarks/op4/hw41/symbols.json')","(y/'cf/hw41/symbols.json')").replace('kit+52+222,bytes([arg(2)])','kit+52+arg(1)*1163+222,bytes([arg(2)])')
exec(src)
defaults=[64,64,64,127,64,65,0,0]
expect={k:val<<8 for k,val in zip(dr.ids,defaults)}
for track in range(16):
 snd=kit+52+track*1163
 for source in range(16):
  u.mem_write(snd+222,bytes([source]));wrote={}
  call(sy['smp_machine_commit'],0,track,15,1,1)
  assert wrote==({} if source==15 else expect),(track,source,wrote)
  assert bytes(u.mem_read(snd+222,1))==b'\x0f'
print('TWIN 256 switches: 16 source types x 16 tracks; defaults and reselect PASS')
