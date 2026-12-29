from pathlib import Path
p=Path(__file__).resolve().parent
base=p.parent/'opt116b'
for name in ('candidate116.py','bootcf116.py','bootdsp116.py','audio_irq.py','auto116.py'):
 s=(base/name).read_text().replace('116','117')
 if name=='auto116.py':
  s=s.replace("OUT=TEST.parent/'v115/cf'","OUT=TEST").replace("root.parent/'v115'/'app-frames.bin'","root.parent/'opt116b'/'app-frames.bin'").replace("from compare117 import chosen as new115","from bench115 import e,cm").replace("sh=new115()","sh=e.sf.Frame(e.sf.image_from_sec7(pkg.dsp),TEST/'final.snap.gz',cls=cm.CSim)")
 if name=='bootcf116.py':
  s=s.replace("    print('TWIN installed", """    table=js.loads((out.parent/'v115/cf/hw41/symbols.json').read_text())['gr_weight']
    assert bytes(m.uc.mem_read(table,72))==expected(table,72)
    assert (rd(table+64),rd(table+68))==(8519,7348)
    print('ColdFire table verified',rd(table+64),rd(table+68))
    print('TWIN installed""")
 if name=='bootdsp116.py':
  s=s.replace('check(s.mem)',"""check(s.mem)
from dnfw.waverider import dsp as D
assert [s.mem.r(D.GRAN_STATE_DM+0x700+t*4) for t in (16,17)]==[8519,7348]
print('SHARC fixed table verified 8519,7348')""")
 (p/name.replace('116','117')).write_text(s)
