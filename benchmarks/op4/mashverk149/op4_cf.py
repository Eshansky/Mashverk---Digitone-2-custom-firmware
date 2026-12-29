import op4_trim
import op4_hw2
import op4_extra, op4_cc, tempfile, shutil
from pathlib import Path
from dnfw.waverider import coldfire as cf, cpage, pages
from dnfw.patch.assemble import assemble
from dnfw.firmware.load import load
from op4_layout import *
out=Path('../benchmarks/op4')
stock=load(Path('../firmware/cache/dn2.syx').read_bytes()).container.find(3).unpack()
import wave_layout as w
import chip_layout as ch
cf.MACHINE_NAMES[8]=('CHIP','CHP')
import cz17_layout as cz
cf.MACHINE_NAMES[9]=('CZ PHASE','CZ')
import west_layout as mi
cf.MACHINE_NAMES[10]=("WEST","WST")
import drum_layout as dr
cf.MACHINE_NAMES.update({5:("PERC","PRC"),14:("KICK","KIK"),11:("SNARE","SNR"),12:("METAL","MTL"),13:("EP-73","EP7")})
cf.LIST_NEW=(0,2,1,3,14,5,11,12,6,8,9,10,16,17,18,20,21,13,15,4,19)
# Stock 0..3 / drums 5,11,12 / custom synths 6..10 / MIDI 4.
cf.MACHINE_NAMES[16]=('VECTOR','VEC')
cf.MACHINE_NAMES.update({20:('STRING','STR'),21:('LOGIC','LOG')})
cf.MACHINE_NAMES[19]=('BUS','BUS')
cf.MACHINE_NAMES[18]=('CYCLE','CYC')
cf.MACHINE_NAMES[17]=('SPECTRAL','SPC')
cf.MACHINE_NAMES[15]=('TWIN','TWN')
cf.MACHINE_NAMES[7]=("RETIRED","---")
cf.MACHINE_NAMES[6]=("OP-4","OP4")
cf.SHIMS=cf.SHIMS.replace('slot_shim:',"""slot_shim:
    move.l %sp@(12),%d0
    cmpi.l #5,%d0
    beq.w wave_slot
    cmpi.l #11,%d0
    beq.w wave_slot
    cmpi.l #16,%d0
    beq.w wave_slot
    cmpi.l #0x14,%d0
    beq.w wave_slot
    cmpi.l #0x15,%d0
    beq.w wave_slot
    cmpi.l #19,%d0
    beq.w wave_slot
    cmpi.l #18,%d0
    beq.w wave_slot
    cmpi.l #17,%d0
    beq.w wave_slot
    cmpi.l #15,%d0
    beq.w wave_slot
    cmpi.l #14,%d0
    beq.w wave_slot
    cmpi.l #13,%d0
    beq.w wave_slot
    cmpi.l #12,%d0
    beq.w wave_slot
    cmpi.l #6,%d0
    beq.w wave_slot
    cmpi.l #7,%d0
    beq.w wave_slot
    cmpi.l #8,%d0
    beq.w wave_slot
    cmpi.l #9,%d0
    beq.w wave_slot
    cmpi.l #10,%d0
    bne.s op_continue
wave_slot:
    move.l %a0,%d0
    subi.l #25,%d0
    cmpi.l #39,%d0
    bhi.s op_continue
    lea op_ids,%a1
    move.l %a1@(0,%d0:l:4),%d0
    jmp 0x400dc0ac
op_continue:""")+'\nop_ids: .long '+','.join(map(str,ids+extra_ids))+'\n'
cf.SHIMS2=cf.SHIMS2.replace('    cmpi.l  #5,%d3',"""    cmpi.l #5,%d3
    beq.w op_32
    cmpi.l #11,%d3
    beq.w op_32
    cmpi.l #16,%d3
    beq.w op_32
    cmpi.l #0x14,%d3
    beq.w op_32
    cmpi.l #0x15,%d3
    beq.w op_32
    cmpi.l #19,%d3
    beq.w op_32
    cmpi.l #18,%d3
    beq.w op_32
    cmpi.l #17,%d3
    beq.w op_32
    cmpi.l #15,%d3
    beq.w op_32
    cmpi.l #14,%d3
    beq.w op_32
    cmpi.l #13,%d3
    beq.w op_32
    cmpi.l #12,%d3
    beq.w op_32
    cmpi.l #6,%d3
    beq.s op_all
    cmpi.l #7,%d3
    beq.w op_32
    cmpi.l #8,%d3
    beq.w op_32
    cmpi.l #9,%d3
    beq.w op_32
    cmpi.l #10,%d3
    bne.s op_std
op_32:
    moveq #40,%d1
    bra.s op_both
op_all:
    moveq #48,%d1
op_both:
    lea op_ids,%a1
    moveq #-1,%d3
op_find:
    move.l %a1@+,%d0
    cmp.l %d0,%d2
    beq.s op_found
    subq.l #1,%d1
    bne.s op_find
    bra.s 1f
op_found:
    moveq #0,%d3
    cmpi.l #238,%d2
    bcs.s 1f
    moveq #1,%d3
    bra.s 1f
op_std:
    cmpi.l  #5,%d3""")
assert 'op_found' in cf.SHIMS2
oid=[p[1] for p in params]+extra_ids
ui_ids=[oid[j] for j in global_order]+oid[8:]
labels=labels+extra_labels
pages.MNM_LABELS[0]=dict(zip(oid,labels))
original=pages.source
def source(*args):
 s=original(*args).replace('3:  moveq   #2,%d1','''3:  cmpi.l #1,%d0
    bne.s op_normal
    moveq #6,%d0
    rts
op_normal: moveq   #2,%d1''',1)
 a,b=s.split('wr_page:')
 s=a+'wr_page:'+b.replace('5:  moveq   #','''5:  cmpi.l #1,%d0
    bne.s op_else
    move.l %sp@(16),%d0
    cmpi.l #6,%d0
    bcc.w 6b
    moveq #44,%d1
    mulu.w %d1,%d0
    addi.l #op_desc,%d0
    bra.w 2f
op_else: moveq   #''',1)
 s+='\n.align 2\nop_desc:\n'
 for k in range(6):s+=f'.long op{k},op{k},'+','.join(map(str,ui_ids[k*8:k*8+8]))+',10\n'
 for k,name in enumerate(['GLOBAL','A','B','C','D','WAVE']):s+=pages._rep(f"op{k}",f"OP4 {name}")+"\n"
 s+='\n.align 2\nwave_desc:\n'
 s+='.long wv0,wv0,0,0,0,0,0,0,0,0,10\n'+pages._rep('wv0','RETIRED')+'\n'
 s+='\n.align 2\nchip_desc:\n'
 for k in range(4):s+=f'.long ch{k},ch{k},'+','.join(map(str,ch.ids[k*8:k*8+8]))+',10\n'
 for k,name in enumerate(['PULSE','WAVE','ARP','MACRO']):s+=pages._rep(f'ch{k}',f'CHIP {name}')+'\n'
 s+='\n.align 2\ncz_desc:\n'
 for k in range(5):s+=f'.long cz{k},cz{k},'+','.join(map(str,cz.ids[k*8:k*8+8]))+',10\n'
 for k,name in enumerate(cz.pages):s+=pages._rep(f'cz{k}',f'CZ {name}')+'\n'
 s+='\n.align 2\nwest_desc:\n'
 for k in range(4):s+=f'.long west{k},west{k},'+','.join(map(str,mi.ids[k*8:k*8+8]))+',10\n'
 for k,name in enumerate(['OSC','MOD','CURV','RAND']):s+=pages._rep(f'west{k}',f'WEST {name}')+'\n'
 for i,name in enumerate(['PERC','SNARE','METAL','EP-73','KICK']):
  s+='\n.align 2\ndr%d_desc:\n'%i
  for k in range(2):s+=f'.long dr{i}_{k},dr{i}_{k},'+','.join(map(str,dr.ids[k*8:k*8+8]))+',10\n'
  for k,title in enumerate(['HAMMER','PICKUP'] if i==3 else ['BODY','ATTACK']):s+=pages._rep(f'dr{i}_{k}',name+' '+title)+'\n'
 s+='\n.align 2\ntw_desc:\n'
 for k,row in enumerate(([dr.ids[j] for j in (0,1,1,3,4,5,5,6)],[dr.ids[8],0,0,dr.ids[2],dr.ids[10],dr.ids[11],dr.ids[9],dr.ids[7]])):
  s+=f'.long tw{k},tw{k},'+','.join(map(str,row))+',10\n'
 for k,label in enumerate(('TWIN SAMPLES','TWIN SETUP')):s+=pages._rep(f'tw{k}',label)+'\n'

 for tag,names in [('vec',['VECTOR XY','VECTOR OSC']),('spec',['SPECTRAL','PARTIALS'])]:
  s+='\n.align 2\n'+tag+'_desc:\n'
  for k in range(2):s+=f'.long {tag}{k},{tag}{k},'+','.join(map(str,dr.ids[8*k:8*k+8]))+',10\n'
  if tag=='spec':
   s+='.long spec2,spec2,238,237,0,0,0,0,0,0,10\n'
   names=names+['SPECTRAL SHIFT']
  for k,name in enumerate(names):s+=pages._rep(tag+str(k),name)+'\n'
 import layout131 as cy
 s+='\n.align 2\ncy_desc:\n'
 for k in range(3):s+=f'.long cy{k},cy{k},'+','.join(map(str,cy.screen[k*8:k*8+8]))+',10\n'
 for k,title in enumerate(['OSC 1','OSC 2','SUB']):s+=pages._rep(f'cy{k}','CYCLE '+title)+'\n'
 s+='\n.align 2\nbus_desc:\n.long bus0,bus0,252,256,0,0,0,0,0,0,10\n'+pages._rep('bus0','BUS')+'\n'
 for tag in ('string','logic'):
  s+='\n.align 2\n'+tag+'_desc:\n.long '+tag+'0,'+tag+'0,'+','.join(map(str,dr.ids[:8]))+',10\n'+pages._rep(tag+'0',tag.upper())+'\n'
 return op4_trim.pages_only(s).replace('beq.s   1f','beq.w   1f')
pages.source=source
import control72
pages.LABELS_OUT+=control72.panels
# Keep generated MnM arrays at their original width.
def once(s,a,b):
 assert a in s,a
 return s.replace(a,b,1)
def build(*,anlg=False):
 import op4_trx
 op4_trx.configure()
 from init68 import INIT
 patch=INIT[6]
 import popup62
 header=popup62.header()+w.header(INIT[7])+ch.header(INIT[8])+cz.header(INIT[9])+mi.header(INIT[10])+dr.header([INIT[t] for t in dr.types])
 for name,values in [('op_param_slots',slot_order),('opids',oid),('opglobal',global_order),('opknobs',global_knobs),('opui',ui_ids[:40]),('opslots',extra_slots),('opdefault',[raw(i,v) for i,v in enumerate(patch[:40])]+[v<<8 for v in patch[40:48]]),('oplo',[p[2] for p in params]),('opspan',[p[3]-p[2] for p in params]),('optop',tops)]:
  header+='static const unsigned short '+name+'[]={'+','.join(map(str,values))+'};\n'
 header+='static const char *const oplabel[]={'+','.join('"'+l+'"' for l in labels)+'};\n'
 with tempfile.TemporaryDirectory() as temp:
  root=Path(temp)/'csrc'
  shutil.copytree('csrc',root)
  # Apply the HW87 kit budget only to this build's temporary ColdFire header.
  from hw21_weights import configure
  guard_header=root/'sampler/guard_tab.h'
  configure(guard_header)
  guard_header.write_text(once(guard_header.read_text(),'#define GR_LIMIT 320000u','#define GR_LIMIT 352000u'))
  f=root/'sampler/rec.c'
  s=f.read_text()
  pos=s.index('if (mi >= 0)',s.index('mnm_index((int)type - 4)'))
  f.write_text(s[:pos]+'''if(mi==0){
    u32 owner=UI_OWNER();
    for(int j=0;owner && j<48;j++){
      u32 ps=PARAM_SET(owner,opids[j],track);
      if(ps) SET_VALUE(ps,opids[j],(u32)opdefault[j],track,0,0,1);
    }
  } else '''+s[pos:])
  f=root/'sampler/fmt.c'
  f.write_text(f.read_text().replace('int mi = mnm_index(ty - 4);','if(ty==6){return F_NONE;} int mi = mnm_index(ty - 4);').replace('if (mi >= 0)\n        return mnm_quant','if (mi > 0)\n        return mnm_quant').replace('mnm_index(kind) >= 0','mnm_index(kind) > 0'))
  f=root/'waverider/page.c' 
  s=once(f.read_text(),'u32 wr_lfo_mask(u32 rec)\n{','''u32 wr_lfo_mask(u32 rec)
{
    if(wr_active()>=6){
        for(int j=0;j<(wr_active()==6?32:wr_active()==12?12:16);j++)if(rec==(wr_active()==6?scids:drids)[j])return 0x1e00u;
        for(int j=0;j<48;j++)if(rec==opids[j])return 0;
    }
    if(wr_active()==5){for(int j=0;j<48;j++)if(rec==opids[j])return j<40?0x1e00u:0;}
    if(wr_active()>=3){
        for(int j=0;j<(wr_active()==3?22:32);j++)if(rec==(wr_active()==3?wids:chids)[j])return 0x1e00u;
        for(int j=0;j<48;j++)if(rec==opids[j])return 0;
    }
    if(wr_active()==2) for(int j=0;j<48;j++) if(rec==opids[j])return j<40?0x1e00u:0;''')
  if anlg:
   s=once(s,'u32 wr_lfo_mask(u32 rec)\n{','''u32 wr_lfo_mask(u32 rec)
{
    if(rec==349) return KIT_POINTER && UI_TRACK<16 && KIT_POINTER[52u+1163u*UI_TRACK+222u]==1 ? 0x1e00u : 0;''')
  s=once(s,'return (v * PERC_N) >> 7;', 'return v>=53 ? PERC_N-1 : (v*34)>>7;')
  s=once(s,'static int names_on',op4_hw2.controls()+'\nstatic int names_on')
  s=once(s,'void wr_page_draw(void *view, void *canvas)',Path('scripts/op4_graph.inc').read_text()+Path('scripts/chip_graph.inc').read_text()+Path('scripts/cz17_graph.inc').read_text()+Path('scripts/west_graph.inc').read_text()+Path('scripts/pixel57.inc').read_text()+Path('scripts/drum_graph.inc').read_text()+Path('scripts/synth_graph.inc').read_text()+Path('scripts/west_motion.inc').read_text()+'\nvoid wr_page_draw(void *view, void *canvas)')
  s=once(s,'    smp_formats(on);','''    static const char *save[96] __attribute__((section(".data")))={0};
    if(names_on>=2&&names_on<=12)op_formats(0);
    if(names_on>=2&&names_on<=12)for(int j=0;j<48;j++){
        NAME_LONG(opids[j])=save[j]; NAME_SHORT(opids[j])=save[48+j];
    }
    smp_formats(on);''')
  s=once(s,'    if (key == names_on)', '''    const char *mode_name=0,*mode_long=0;
    int mode_idx=on==8?13:5;
    int pi=0;
    if(on==7||on==8||on==9){
        u8 t=UI_TRACK;
        unsigned char *kit=KIT_POINTER;
        int type=(kit && t<16)?(kit[52u+1163u*t+20u+2u*35u]&127):0;
        pi=(type*3+63)/127;
        if(pi)pi--;
        if(on==9){
            mode_name=perc_f[pi];mode_long=perc_fl[pi];
            if(key==names_on && NAME_SHORT(drids[14])!=perc_g[pi]){
                NAME_LONG(drids[14])=perc_gl[pi];
                NAME_SHORT(drids[14])=perc_g[pi];
            }
        }else{
        mode_name=(on==8?metal_f:snare_f)[(type*3+63)/127];
        mode_long=(on==8?metal_long:snare_long)[(type*3+63)/127];
        }
        if(key==names_on && NAME_SHORT(drids[mode_idx])!=mode_name){
            NAME_LONG(drids[mode_idx])=mode_long;
            NAME_SHORT(drids[mode_idx])=mode_name;
        }
    }
    if (key == names_on)''')
  s=once(s,'    names_on = key;','''    if(on>=2&&on<=12)op_formats(1);
    if(on>=2&&on<=12)for(int j=0;j<48;j++){
        save[j]=NAME_LONG(opids[j]);save[48+j]=NAME_SHORT(opids[j]);
        NAME_LONG(opids[j])=oplong[j];NAME_SHORT(opids[j])=oplabel[j];
    }
    if(on>=3 && on<=12){
        int d=on==9?0:on>=10?on-7:on-6;
        int n=on==12?12:on==3?22:on==5?40:on>=7?16:32;
        const unsigned short *ids=on==3?wids:on==4?chids:on==5?czids:on==6?scids:drids;
        const char *const *full=on==12?twfull:on==3?wlong:on==4?chlong:on==5?czlong:on==6?sclong:drlong+16*d;
        const char *const *shorts=on==12?twshort:on==3?wlabels:on==4?chlabels:on==5?czlabels:on==6?sclabels:drlabels[d];
        for(int j=0;j<n;j++){
            NAME_LONG(ids[j])=full[j];
            NAME_SHORT(ids[j])=shorts[j];
        }
    }
    if(on==9){NAME_LONG(drids[14])=perc_gl[pi];NAME_SHORT(drids[14])=perc_g[pi];}
    if(mode_name){
        NAME_LONG(drids[mode_idx])=mode_long;
        NAME_SHORT(drids[mode_idx])=mode_name;
    }
    names_on = key;''')
  s=once(s,'    int mi = mnm_index(kind);',Path('../benchmarks/op4/ui121/op4_draw.inc').read_text()+'    int mi = mnm_index(kind);')
  f.write_text(s)
  op4_extra.inject(root,once)
  for source in [*root.glob('sampler/*.c'),*root.glob('waverider/*.c')]:
   src=source.read_text()
   if '0x401F7F94' in src:source.write_text(src.replace('0x401F7F94','0x468FFFCC'))
  old=cpage.SOURCE,cpage.LINK_SOURCES
  cpage.SOURCE=f
  cpage.LINK_SOURCES=[root/p.relative_to(old[0].parents[1]) for p in old[1] if p.name not in ("md_page.c","tune.c","perf.c","pools.c","slice.c","lib.c","rectrig.c")]
  try:
   with op4_trim.context(root):return op4_extra.getter(op4_hw2.finish(stock,header),stock)
  finally:cpage.SOURCE,cpage.LINK_SOURCES=old
if __name__=='__main__':print(len(build()['c_chunk']['code']))
