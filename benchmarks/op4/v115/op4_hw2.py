"""Generate OP-4 UI constants from the same binary tables the SHARC reads."""
import struct,json
from pathlib import Path
from op4_layout import params
from dnfw.waverider import cpage,coldfire as cf
from dnfw.patch.assemble import assemble
out=Path('../benchmarks/op4')
def controls():
 tables=(out/'tables.bin').read_bytes()
 hz=[round(f*4800000) for f in struct.unpack_from('<128f',tables,768)]
 from op4_filter import frequency
 routes=[]
 for n in range(12):
  r=struct.unpack_from('<16f',tables,n*64)
  rows=[sum(1<<j for j in range(i+1,4) if r[4+i*3+j-1]) for i in range(4)]
  rows.append(sum(1<<i for i in range(4) if r[i]))
  routes.append('{'+','.join(map(str,rows))+'}')
 code='static const unsigned op_hz[]={'+','.join(map(str,hz))+'};\n'
 code+='static const u8 op_routes[][5]={'+','.join(routes)+'};\n'
 code+='static const unsigned short op_cut[]={'+','.join(str(frequency(k)) for k in range(128))+'};\n'
 callbacks=''.join('static void op_cb%d(int x,char *d){op_header(%d,x,d);}\n'%(j,j) for j in range(48))
 callbacks+='static void (*const op_cb[])(int,char*)={'+','.join('op_cb%d'%j for j in range(48))+'};'
 return code+Path('../benchmarks/op4/v115/op4_controls.inc').read_text().replace('OP_CALLBACKS',callbacks)
def finish(stock,header):
 names=['step65','ep_group','op_sort','op_group','op_event','smp_knob_code','smp_func_held','smp_quant']
 cpage.LINK_ENTRIES.extend(names)
 syms={}
 def compile_c(h,base):
  # Only TRX still uses the original per-machine label matrices.
  import re
  h=re.sub(r'(wr_named_(?:short|long)\[WR_KINDS\]\[WR_NAMED\] = \{\{[^}]*\}).*?;',r'\1};',h)
  h=re.sub(r'#define WR_KINDS \d+','#define WR_KINDS 1',h)
  # Map continuous SYN locks by actual slot. Exclude OP-4 words packing a second parameter.
  import op4_layout as op,wave_layout as wave,chip_layout as chip,cz17_layout as cz,west_layout as west
  groups=[[slot for slot,_,_,_,top in op.params if top>=32 and slot not in op.extra_slots],
          [slot for i,slot in enumerate(wave.slots[:22]) if i!=16],
          [slot for i,slot in enumerate(chip.slots) if chip.top[i]==127 and i not in (16,17,18,24,25,26,27)],
          [cz.slots[i] for i in (6,7,8,9,10,11)],
          [slot for i,slot in enumerate(west.slots) if west.top[i]==127 and i!=8]]
  dr=[s for i,s in enumerate(west.slots[:16]) if i!=1]
  groups=[dr]+groups+[dr,dr,dr,[s for i,s in enumerate(west.slots[:16]) if i!=8]]
  groups.append([west.slots[i] for i in (0,2,3,4,6,8,9)])
  groups.extend([west.slots[:16]]*2)
  rows=[]
  for group in groups:
   mask=sum(1<<slot for slot in group)
   rows.append('{'+','.join(hex((mask>>(32*k))&0xffffffff)+'u' for k in range(4))+'}')
  a=h.index('static const unsigned int sl_samp[');b=h.index('#endif',a)
  h=h[:a]+'static const unsigned int sl_synth[13][4]={'+','.join(rows)+'};\n'+h[b:]
  result=cpage.compile_page(header+h,base=base)
  syms.update(result[1])
  cf.GROUP_SOURCE=f"    jmp {syms['ep_group']:#x}\n"
  return result
 try:b=cf.compose(stock,assemble,compile_c,synth_only=True)
 finally:del cpage.LINK_ENTRIES[-len(names):]
 def edit(va,expected,repl):
  orig=bytes.fromhex(expected)
  assert len(orig)==len(repl) and stock[va-cf.BASE:va-cf.BASE+len(orig)]==orig,hex(va)
  b['edits'].append(cf.Edit(va,orig,repl,'OP4 MOD destinations'))
 # OS 1.11 dispatches VOICE on release. Replace the unison toggle at the
 # same point where the full build used its (now removed) recorder hook.
 site=cf.REC_COMBO_SITE
 assert stock[site-4-cf.BASE:site-cf.BASE]==bytes.fromhex('60000ff4')
 assert stock[cf.REC_COMBO_EXIT-cf.BASE:cf.REC_COMBO_EXIT-cf.BASE+10]==bytes.fromhex('2f022f0a4eb94011c674')
 target=struct.pack('>HIHh',0x4eb9,syms['live77_combo'],0x6000,cf.REC_COMBO_EXIT-(site+8))
 assert stock[site-cf.BASE:site-cf.BASE+len(target)]==cf.REC_COMBO_STOCK
 b['edits'].append(cf.Edit(site,cf.REC_COMBO_STOCK,target,'FUNC + VOICE release opens or closes PERF'))
 led=cf.LED_SITE
 assert stock[led-cf.BASE:led-cf.BASE+6]==cf.LED_STOCK
 b['edits'].append(cf.Edit(led,cf.LED_STOCK,struct.pack('>HI',0x4eb9,syms['live79_led']),'PERF tracks, then native LED walk'))
 # Only the list/selector group lookups. Leave the stock parameter ownership checks alone.
 for site in [0x40105ac8,0x4010653e,0x40106568,0x401065d6,0x40106780,0x40106bf2,0x40107596,0x40107bf0,0x40107c7a,0x40107c86,0x40107c92]:
  edit(site,'400dbce8',struct.pack('>I',syms['op_group']))
 ch=b['machines_chunk']
 addr=ch['load']+len(ch['code'])
 ch['code']+=assemble(f"""    move.l %a3@,%sp@-
    jsr {syms['op_sort']:#x}
    addq.l #4,%sp
    move.l %a3,%d0
    movem.l %sp@,%d2-%d6/%a2-%a6
    jmp 0x40039750
""",base=addr)
 edit(0x4003974a,'200b4cd77c7c',b'\x4e\xf9'+struct.pack('>I',addr))
 # At the page knob call D2 is the parameter record ID. The original
 # return address becomes the second argument. Keep OS argument order.
 addr=ch['load']+len(ch['code'])
 ch['code']+=assemble(f"""    move.l %d2,%sp@-
    jsr {syms['step65']:#x}
    addq.l #4,%sp
    rts
""",base=addr)
 edit(0x400675be,'4eb94011336e',b'\x4e\xb9'+struct.pack('>I',addr))
 (out/'hw41/symbols.json').write_text(json.dumps(syms))
 print('UI size',len(b['c_chunk']['code']),flush=True)
 return b
