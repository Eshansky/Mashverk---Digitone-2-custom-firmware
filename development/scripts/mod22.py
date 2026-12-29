from pathlib import Path
import struct,json,tempfile,shutil
import build_lfo4_browser as l
from dnfw.patch import area,cbuild
br=l.bridge
def install(main,*,linked=None,anlg=False,workspace=Path("../benchmarks/op4")):
 def edit(p,a,b):
  s=p.read_text();assert s.count(a)==1,a;p.write_text(s.replace(a,b))
 with tempfile.TemporaryDirectory() as d:
  t=Path(d)/'env'
  shutil.copytree(br.SRC/'lfo4',t)
  from dnfw.waverider.coldfire import LOAD_BOUND,NEW_TYPE
  limit=main[LOAD_BOUND-br.BASE+1]
  assert NEW_TYPE+2<=limit<=127
  edit(t/'hooks.S','moveq   #6,%d2',f'moveq   #{limit},%d2')
  edit(t/'store.c','if (!any || is_default(value))','if (!any || value[6]!=0x2300 || is_default(value))')
  edit(t/'init.c','    ext_init();','''    static const u16 def[]={0,48<<8,90<<8,0,40<<8,256,0x2300,0x4000,1280,4096,0,1280,32512,0,256,0,0x7f7f,0x7f7f,0x7f7f,0x7f7f};
    for(u32 j=0;j<20;j++)ext_default[j]=def[j];
    ext_init();''')
  p=t/'page.c';s=p.read_text()
  p.write_text(s[:s.index('static void build(void)\n{')]+'''static void build(void){
    static const struct {u32 len,cap,refs;char text[13];} name={12,12,0xffffffff,"Mod Envelope"};
    static const u16 ids[]={321,322,323,325,327,0,324,329};
    lfo4_page_record[0]=(u32)name.text;
    lfo4_page_record[1]=(u32)name.text;
    for(u32 k=0;k<8;k++)lfo4_page_record[2+k]=ids[k];
    lfo4_page_record[10]=10;
}
''' +s[s.index('/* Called from the top'):])
  edit(p,'static const u8 POSITION','static const u8 __attribute__((unused)) POSITION')
  edit(t/'valuehooks.S','cmp.l   #LFO4_ENTRYN,%d0','cmp.l   #349,%d0')
  edit(t/'widget.c','if (entry < LFO4_ENTRY0','if (entry == 332) return DN2_COMPANION + DN2_COMPANION_STRIDE * 119;\n    if (entry == 331) return DN2_COMPANION + DN2_COMPANION_STRIDE * 40;\n    if (entry < LFO4_ENTRY0')
  edit(t/'widget.c' ,'return DN2_COMPANION + DN2_COMPANION_STRIDE * (LFO3_ENTRY0 + entry - LFO4_ENTRY0);','''static const u16 src[]={45,46,47,LFO3_ENTRY0+3,48,LFO3_ENTRY0+5,50,LFO3_ENTRY0+7,LFO3_ENTRY0+8,LFO3_ENTRY0+9};
    return DN2_COMPANION + DN2_COMPANION_STRIDE * src[entry-LFO4_ENTRY0];''')
  old=struct.unpack_from('>I',main,0x400272d6-br.BASE)[0]
  assert old==0x40137726
  for f in ('mod22.c','envhooks.S','grid89.inc','panels69.inc','fx70.inc','eq70.inc','pulse70.h','pulse69.inc'):shutil.copy('scripts/'+f,t/f)
  ui=json.loads((workspace/'hw41/symbols.json').read_text())
  edit(t/'mod22.c','void env_tick(void){',f"#define LIVE_UI {ui['live77']:#x}u\n"+Path('scripts/perf77_frame.inc').read_text()+"\nvoid env_tick(void){")
  edit(t/'mod22.c','else pulses[i].gain=0;\n    }','else pulses[i].gain=0;\n    }\n    perform77();')
  import math
  (t/'times.h').write_text('#define OLD '+hex(old)+'u\nstatic const unsigned short ticks[]={'+','.join(str(round(1+18000*(math.exp(i/18)-1)/(math.exp(127/18)-1))) for i in range(128))+'};\n')
  import pages69
  pages69.extend(t,edit)
  if anlg:
   edit(t/'valuehooks.S','cmp.l   #349,%d0','cmp.l   #350,%d0')
   edit(t/'widget.c','    if (entry>=333','    if (entry==349) return DN2_COMPANION+DN2_COMPANION_STRIDE*252;\n    if (entry>=333')
  entries=['transport77','fx_pages','pulse_record','pulse_edit_record','fx74_knob','fx69_draw','eq69_draw','pulse_cursor','fx70_button']+l.RELEASE['entries']+['env_dest_window','env_draw','env_hook','env_pre','env_tick','env_frame_hook','lfo4_on_load','lfo4_on_save']
  code=cbuild.build([t/n for n in l.RELEASE['sources']+('mod22.c','envhooks.S')],base=br.CODE_VA,include=[br.SRC/'include',br.SRC/'telemetry'],entries=entries,defines=())
 def jump(va,stub,orig):
  at=va-br.BASE;n=len(orig)
  assert main[at:at+n]==orig,(hex(va),main[at:at+n].hex(),orig.hex())
  main[at:at+n]=b'\x4e\xf9'+struct.pack('>I',code[stub])+b'\x4e\x71'*((n-6)//2)
 for name,va,stub,replay,n in br.SITES:
  j=code[replay]-br.CODE_VA;jump(va,stub,code.image[j:j+n])
 l.table.ADDED=28+int(anlg)
 r=bytearray(l.table._records(bytes(main)))
 for dst,src in [(321,45),(322,46),(323,47),(325,48),(327,50)]:
  for a,b in [(16,32),(48,52),(56,64)]:
   i=(dst-1)*60;j=(src-1)*60;r[i+a:i+b]=r[j+a:j+b]
 for k,v in [(322,48),(323,90),(325,40),(327,1)]:struct.pack_into('>I',r,(k-1)*60+24,v<<8)
 # Duplicate the full-range Q knob's ordinary filter record and its companion.
 # Startup deliberately only indexes stock entries. LPG resolves #331 directly.
 # The stock formatter reads at biased entry +52 and +56, i.e. the
 # first two words following a 60-byte row. DAMP is the final entry.
 end=330*60
 label=l.table.TABLE_VA+(348+int(anlg))*60
 old=struct.pack('>I',label)
 assert r[:end].count(old)==10
 r[:end]=r[:end].replace(old,struct.pack('>I',label+8))
 r[end:]=r[42*60:43*60]+r[118*60:119*60+8]+b'MOD ENV\0DAMP\0Diffusion\0DIFF\0'
 for offset,value in [(8,6),(24,64<<8),(48,label+16),(56,label+16)]:
  struct.pack_into('>I',r,end+offset,value)
 for offset,value in [(12,70),(24,0),(32,0xffffffff),(36,0xffffffff),(40,0xffffffff),(44,0),(48,label+21),(56,label+31)]:
  struct.pack_into('>I',r,end+60+offset,value)
 pages69.rows(r,label)
 if anlg:
  from anlg95_cf import append_record
  append_record(r,label)
 pages69.patch(main,code,br.BASE)
 for patch in [l.slots.divert,l.table.relocate,l.page.hooks,l.value.divert,l.value.companion,l.ui.dest,l.pagelist.pagelist,l.browser]:patch(main,code)
 jump(0x40067320,'env_dest_window',bytes.fromhex('080000106708307c06002d48ffe4'))
 jump(0x4010e0b4,'env_hook',bytes.fromhex('4fefffbc48d77cfc'))
 jump(0x400275a2,'env_frame_hook',bytes.fromhex('4878000e486a0cf4'))
 struct.pack_into('>I',main,0x400272d6-br.BASE,code['env_pre'])
 symbols={n:code[n] for n in entries}
 if linked is not None:
  assert not linked
  linked.update(symbols)
 (workspace/'hw41/env.json').write_text(json.dumps(symbols))
 return [(area.CODE,area.CodeChunk(br.CODE_VA,code.image,code.bss,code["lfo4_init"]).pack()),(area.CODE,area.CodeChunk(l.table.TABLE_VA,bytes(r)).pack())]
if __name__=='__main__':
 from dnfw.firmware.load import load
 from dnfw.mods import platform
 install(bytearray(platform.split(load(Path('../builds/HW41/checks/preenv.syx').read_bytes()).container.find(3).unpack())[0]))
