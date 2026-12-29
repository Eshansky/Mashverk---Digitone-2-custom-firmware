"""Restrict the LINK build to PERC and OP-4. Keep TDM telemetry for CPU/SKIP."""
from dnfw.waverider import coldfire as cf, cpage, pages
from dnfw.patch import cbuild
from contextlib import contextmanager
import re
def cut(s,a,b,new='',start=0):
 i=s.index(a,start)
 return s[:i]+new+s[s.index(b,i):]
def pages_only(s):
 s=cut(s,'op_normal:','1:  move.l  %sp@(8)','op_normal: cmpi.l #4,%d0\n    bne.s regular_four\n    moveq #5,%d0\n    rts\nregular_four: cmpi.l #5,%d0\n    bne.s 7f\n    moveq #2,%d0\n    rts\n7:  cmpi.l #2,%d0\n    bne.s 8f\n    moveq #1,%d0\n    rts\n8:  moveq #4,%d0\n    rts\n')
 s=cut(s,'op_else:', '2:  addq.l  #4,%sp','op_else: cmpi.l #4,%d0\n    bne.s ch_else\n    move.l %sp@(16),%d0\n    cmpi.l #5,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #cz_desc,%d0\n    bra.w 2f\nch_else: cmpi.l #3,%d0\n    bne.s wave_else\n    move.l %sp@(16),%d0\n    cmpi.l #4,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #chip_desc,%d0\n    bra.w 2f\nwave_else: cmpi.l #5,%d0\n    bne.s 7f\n    move.l %sp@(16),%d0\n    cmpi.l #2,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #west_desc,%d0\n    bra.w 2f\n7:  move.l %sp@(16),%d0\n    cmpi.l #1,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #wave_desc,%d0\n    bra.w 2f\n')
 s=cut(s,'| d0 = kind - 1. Only','0:  move.l  %sp@(8)','    bra.s 9f\n')
 s=cut(s,'mnm_label_tables:', '\ndescriptors:')
 s=cut(s,'mnm_descriptors:', '\nop_desc:',pages._rep('subtitle',pages.SUBTITLE)+'\n'+'\n'.join(pages._rep(f'title_{i}',x)for i,x in enumerate(pages.TITLES))+'\n'+'\n'.join(f'lab_{k}: .asciz "{v}"' for k,v in pages.LABELS.items())+'\n.align 2')
 s=s.replace('    move.l  %d1,%d0\n1:  move.l  %sp@+,%d1','    move.l  %d1,%d0\n    cmpi.l #9,%d0\n    bcs.s 8f\n    addq.l #1,%d0\n    bra.s 1f\n8:  cmpi.l #1,%d0\n    bne.s 1f\n    moveq #9,%d0\n1:  move.l  %sp@+,%d1')
 s=s.replace('regular_four: cmpi.l #5,%d0\n    bne.s 7f','regular_four: cmpi.l #5,%d0\n    bcs.s 7f')
 s=s.replace('regular_four: cmpi.l #5,%d0\n    bcs.s 7f','regular_four: cmpi.l #5,%d0\n    bcs.s 7f\n    bne.s 4f\n    moveq #4,%d0\n    rts\n4:').replace('wave_else: cmpi.l #5,%d0\n    bne.s 7f\n    move.l %sp@(16),%d0\n    cmpi.l #2','wave_else: cmpi.l #5,%d0\n    bne.s 7f\n    move.l %sp@(16),%d0\n    cmpi.l #4')
 text=''
 for i,num in enumerate([8,6,7,9,10]):
  text+=f'cmpi.l #{num},%d0\n    bne.s dr{i}_next\n    move.l %sp@(16),%d0\n    cmpi.l #{2},%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #dr{i}_desc,%d0\n    bra.w 2f\ndr{i}_next: '
 s=s.replace('op_else: cmpi.l','op_else: '+text+'cmpi.l')
 s=s.replace('op_normal: cmpi.l', 'op_normal: cmpi.l #11,%d0\n    bne.s tw_more\n    moveq #2,%d0\n    rts\ntw_more: cmpi.l')
 s=s.replace('op_else: ', 'op_else: cmpi.l #11,%d0\n    bne.s tw_next\n    move.l %sp@(16),%d0\n    cmpi.l #2,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #tw_desc,%d0\n    bra.w 2f\ntw_next: ')
 for n,tag in [(12,'vec'),(13,'spec')]:
  s=s.replace('op_normal: ',f'op_normal: cmpi.l #{n},%d0\n    bne.s {tag}_more\n    moveq #2,%d0\n    rts\n{tag}_more: ')
  s=s.replace('op_else: ',f'op_else: cmpi.l #{n},%d0\n    bne.s {tag}_next\n    move.l %sp@(16),%d0\n    cmpi.l #2,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #{tag}_desc,%d0\n    bra.w 2f\n{tag}_next: ')
 s=s.replace('op_normal: ','op_normal: cmpi.l #14,%d0\n    bne.s cy_more\n    moveq #3,%d0\n    rts\ncy_more: ')
 s=s.replace('op_else: ','op_else: cmpi.l #14,%d0\n    bne.s cy_next\n    move.l %sp@(16),%d0\n    cmpi.l #3,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #cy_desc,%d0\n    bra.w 2f\ncy_next: ')
 s=s.replace('op_normal: ','op_normal: cmpi.l #15,%d0\n    bne.s bus_more\n    moveq #1,%d0\n    rts\nbus_more: ')
 s=s.replace('op_else: ','op_else: cmpi.l #15,%d0\n    bne.s bus_next\n    tst.l %sp@(16)\n    bne.w 6b\n    move.l #bus_desc,%d0\n    bra.w 2f\nbus_next: ')
 for n,tag in [(16,'string'),(17,'logic')]:
  s=s.replace('op_normal: ',f'op_normal: cmpi.l #{n},%d0\n    bne.s {tag}_more\n    moveq #1,%d0\n    rts\n{tag}_more: ')
  s=s.replace('op_else: ',f'op_else: cmpi.l #{n},%d0\n    bne.s {tag}_next\n    tst.l %sp@(16)\n    bne.w 6b\n    move.l #{tag}_desc,%d0\n    bra.w 2f\n{tag}_next: ')
 return s.replace('bne.s spec_more\n    moveq #2','bne.s spec_more\n    moveq #3').replace('bne.s spec_next\n    move.l %sp@(16),%d0\n    cmpi.l #2','bne.s spec_next\n    move.l %sp@(16),%d0\n    cmpi.l #3')
def prune(root):
 # Retain only the slide pair. The old recorder consumed a third lock lane.
 f=root/'slides/slide.c'
 s=f.read_text()
 s=cut(s,'/* ---- v0.41: the REC trig','/* ---- v0.40: copy and paste')
 s=cut(s,'    u32 r = sl_lock_get(table, t, step, 2);','\n}')
 s=''.join(line for line in s.splitlines(True) if not any(k in line for k in ('sl_tclip_rec','u16 rec, pad;', 'e->pad = 0;', 'else e->rec = value;')))
 s=s.replace('k == 1 ? SL_RAM_SLEN : SL_RAM_REC','SL_RAM_SLEN').replace(' || h == SL_RAM_REC','')
 s=s.replace('h == SL_RAM_SLEN ? 1 : 2','1').replace('e->slen = e->rec =','e->slen =').replace('seen == 7','seen == 3')
 s=s.replace('m[0] == SL_RAM_SLEN ? SL_ID_SLEN : SL_ID_REC','SL_ID_SLEN').replace(' && s[0] != SL_ID_REC','').replace('s[0] == SL_ID_SLEN ? SL_RAM_SLEN : SL_RAM_REC','SL_RAM_SLEN')
 s=s.replace(' && cr == 0xFFu','').replace('k < 3; k++','k < 2; k++').replace('k < 2 ? (c >> (16 * k)) & 0xFFFF : cr == 0xFFu ? 0xFFFFu : cr','(c >> (16 * k)) & 0xFFFF')
 s=s.replace('step > 127 || k > 2','step > 127 || k > 1')
 s=cut(s,'    /* v0.41 (dnfw.slides SAMPLE_SLIDE','    if (type == SL_PERC_TYPE)',"""    if(type>=5 && type<=21)
        return (sl_synth[type-5][slot>>5]>>(slot&31))&1;
""")
 s=s.replace('    if ((sl_shared','    if(slot==66 && VSOUND(v) && VSOUND(v)[223]==6)return 1;\n    if ((sl_shared')
 s=cut(s,'    if (type == SL_PERC_TYPE)', '    return 0;\n}')
 s=s.replace('(tv > 127 ? 127 : tv) * SL_PERC_N >> 7', 'tv >= 53 ? SL_PERC_N-1 : (tv*34)>>7')
 assert 'SL_ID_REC' not in s and 'SL_RAM_REC' not in s
 f.write_text(s)
 import plock146;plock146.slides146(root)
 f=root/'sampler/hooks.S'
 s=cut(f.read_text(),'        .globl  smp_rx_hook','        .globl  smp_quant_hook')
 s=cut(s,'        .globl  smp_pj_begin_hook','        .globl  kb_rec_hook')
 s=cut(s,'        .globl  smp_lfo_hook','        .globl  ms_icon_hook')
 f.write_text(s)
 f=root/'sampler/rec.c' 
 s=f.read_text()
 # PTN + KEYBOARD must reach stock without global sustain or synthetic NO.
 s=cut(s,'/* v0.64 KEYBOARD HOLD (docs/kbhold.md','u32 smp_ui_pop(')
 s=cut(s,'    u8 *it = kh_press;', '    if (!it)', '    u8 *it = (u8 *)UI_POP(queue);\n')
 s=cut(s,'    /* v0.64 KEYBOARD HOLD: PTN held','    if (it[0] == IT_KEY && code == K_SRC)')
 s=cut(s,'    extern void tn_poll' ,'    /* v0.48: a turned control')
 s=cut(s,'    if (!rec_overlay && !smp_lst_open && !smp_fb_open) {   /* v0.69: PERFORM','    if (!rec_overlay) {                          /* v0.23: SLICE')
 s=s.replace('return rec_state == 1 || rec_state == 2;', 'return 0;')
 s=cut(s,'    extern void smp_marquee_poll','\n}', '    sn_poll();',s.index('void rec_poll(void)\n{'))
 s=cut(s,'    u32 keep = 0;', '    int was = track',start=s.index('u32 smp_machine_commit('))
 s=cut(s,'    if ((keep >> 8)', '    u32 owner=UI_OWNER();','    if((type==5||type==11||type==12||type==13||type==14)&&track<16&&KIT&&SOUND_TYPE(track)==(int)type&&was!=(int)type){u32 o=UI_OWNER();for(int j=0;o&&j<(16);j++){u32 ps=PARAM_SET(o,drids[j],track);if(ps)SET_VALUE(ps,drids[j],(u32)drdef[type==5?0:type-10][j],track,0,0,1);}}\n    if(type==10 && track<16 && KIT && SOUND_TYPE(track)==10 && was!=10){u32 o=UI_OWNER();for(int j=0;o && j<32;j++){u32 ps=PARAM_SET(o,scids[j],track);if(ps)SET_VALUE(ps,scids[j],(u32)scdefault[j],track,0,0,1);}}\n    if(type==9 && track<16 && KIT && SOUND_TYPE(track)==9 && was!=9){\n    u32 o=UI_OWNER();\n    for(int j=0;o && j<40;j++){u32 ps=PARAM_SET(o,czids[j],track);if(ps)SET_VALUE(ps,czids[j],(u32)czdefault[j],track,0,0,1);}\n    }\n    if(type==8 && track<16 && KIT && SOUND_TYPE(track)==8 && was!=8){\n    u32 o=UI_OWNER();\n    for(int j=0;o && j<32;j++){u32 ps=PARAM_SET(o,chids[j],track);if(ps)SET_VALUE(ps,chids[j],(u32)chdefault[j],track,0,0,1);}\n    }\n    if(type==7 && track<16 && KIT && SOUND_TYPE(track)==7 && was!=7){\n    u32 o=UI_OWNER();\n    for(int j=0;o && j<22;j++){u32 ps=PARAM_SET(o,wids[j],track);if(ps)SET_VALUE(ps,wids[j],(u32)wdefault[j],track,0,0,1);}\n    }\n    if(type==6 && track<16 && KIT && SOUND_TYPE(track)==6 && was!=6){\n')
 s=cut(s,'  } else if (mi >= 0)', '    int heavy = vc_one_voice','  }\n')
 s=cut(s,'        /* v0.55: SAMP at 127','    u32 flags = (u32)it','    }\n')
 s=cut(s,'    if (!rec_overlay) {                          /* v0.23: SLICE','\n}', '    return (u32)it;')
 s=cut(s,'        if (rec_phase != PH_SNAME)','    if (!up && (sn_seen','        return;\n    }\n',s.index('static void sn_poll(void)\n{'))
 s=cut(s,'        if (rec_phase == PH_SNAME) {','        smp_overlay_dirty = 1;',start=s.index('static void sn_poll(void)\n{'))
 s=cut(s,'        if (rec_overlay && rec_phase == PH_NAME) {','        smp_func_held = down;')
 s=cut(s,'    if (it[0] == IT_KEY && !down && code == rpt_code)','    if (it[0] == IT_KEY && smp_question_up())')
 s=s.replace('    sn_poll();','').replace('        slc_stock_asked = 0;','')
 s=cut(s,'        if (down && code >= 25 && code <= 40)', '\n    }',start=s.index('u32 smp_ui_pop('))
 f.write_text(s)
 f=root/'sampler/link.c' 
 s=cut(f.read_text(),'    u32 cw[CMD_WORDS];',"    /* the DSP's packet",start=f.read_text().index('void smp_tdm(u32 h)'))
 s=s.replace('        smp_pos_in(v + 1);','')
 s=cut(s,'    if (v[0] != TX_MAGIC)','\n}',start=s.index('void smp_tdm(u32 h)'))
 s=cut(s,'        if (!snd ||','\n}', '    }',s.index('void smp_lfo_fix(void)'))
 s=cut(s,'    u32 vm = snap_slots();','\n}', '    MOD_APPLY(mirror);',s.index('void smp_mod_apply(void *mirror)'))
 f.write_text(s)
 f=root/'sampler/fmt.c'
 s=cut(f.read_text(),'    if (smp_samp_direct &&','    int fk = func_kind')
 s=cut(s,'    if(ty==6){return F_NONE;}','\n}', '    return F_OFF;')
 s=cut(s,'    if (fk == F_TUNE)','    if (id == SMP_BUF_ID &&')
 s=cut(s,'    if (id == SMP_BUF_ID &&','\n}', '    return value;',s.index('int smp_quant('))
 f.write_text(s)
 f=root/'waverider/page.c'
 s=f.read_text().replace('m <= WR_TYPES_LAST','m <= 15').replace('    smp_formats(on);','')
 s=cut(s,'    extern int tn_visible','    /* v0.80: stock', '    sl_screen(1, 0);\n')
 s=cut(s,'    smp_er_poll();','    jmp_poll();')
 s=cut(s,"    /* the RECORDER's meter",'    return IS_DIRTY(screen);','''    extern int gr_visible(void),smp_overlay_dirty;
    (void)gr_visible();
    extern void live79_poll(void *);
    live79_poll(screen);
    if(smp_overlay_dirty){smp_overlay_dirty=0;SET_DIRTY(screen);}
''')
 s=cut(s,'    int mi = mnm_index(kind);','\n}', '    return;',s.index('void wr_page_draw(void *view, void *canvas)\n{'))
 s=s.replace('return m >= 5','if(m==5){return 9;}if(m>=13&&m<=21){return m-3;}\n    return m >= 5').replace('on == 1 ? 16 + perc_type() : on','on')
 s=cut(s,'    for (int k = 0; k < WR_NAMED; k++) {','    if(on>=2&&on<=12)op_formats(1);')
 f.write_text(s)
@contextmanager
def context(root):
 for f in (root/'sampler').glob('*.c'):
  # Split explicitly initialized data so dead recorder/pool state can be discarded.
  it=iter(range(10000))
  s=re.sub(r'section\("\.data"\)',lambda _:f'section(".data.op{next(it)}")',f.read_text())
  f.write_text(s)
 prune(root)
 from pathlib import Path
 def sub(name,a,b):
  path=root/name
  data=path.read_text()
  assert a in data,a
  path.write_text(data.replace(a,b))
 # Overlay only. All four shared addresses come from the immutable HW109 receiver.
 import json
 sy=json.loads(Path(__file__).with_name('symbols.json').read_text())
 names=Path(__file__).with_name('names110.inc').read_text()
 for sym in ('bank','ready109','rev109','phase','mutating'):
  names=names.replace('TWADDR_'+sym,hex(sy[sym])+'u')
 sub('waverider/page.c','void wr_page_draw(void *view, void *canvas)\n{', 'void tw_samples111(void *,void *,int);\nvoid wr_page_draw(void *view, void *canvas)\n{')
 with (root/'waverider/page.c').open('a') as dst:dst.write('\n'+names+'\n')
 sub('sampler/rec.c','    if((type==5',"""    if(type==15 && track<16 && KIT && SOUND_TYPE(track)==15 && was!=15){
        u32 owner=UI_OWNER();
        static const u8 init[]={64,64,64,127,64,65,0,0,0,64,0,0};
        for(int j=0;owner&&j<12;j++){
            u32 ps=PARAM_SET(owner,drids[j],track);
            if(ps)SET_VALUE(ps,drids[j],(u32)init[j]<<8,track,0,0,1);
        }
    }
    if((type==5""")
 addr=next(int(l.split()[0],16) for l in Path(__file__).with_name("symbols").read_text().splitlines() if l.endswith(" shown109"))
 sub('waverider/page.c','int wr_poll(void *screen)', 'static int name_tick112(void);\nint wr_poll(void *screen)')
 sub('waverider/page.c','    if(smp_overlay_dirty){',"""    static u32 shown __attribute__((section(".data")))=0;
    u32 n=*(volatile u32 *)TWREADY;
    if(name_tick112()&&wr_active()==12)smp_overlay_dirty=1;
    if(shown!=n){shown=n;if(wr_active()==12)smp_overlay_dirty=1;}
    if(smp_overlay_dirty){""".replace("TWREADY",hex(addr)+"u"))
 sub('sampler/link.c','    periods++;',"""    static u32 ack107 __attribute__((section(".data")))=0;
    ((void (*)(u32,u32))0x46860000u)(h,ack107);
    periods++;""")
 sub('sampler/link.c','    if (v[0] == POS_MAGIC) {','    if (v[0] == POS_MAGIC) { ack107=v[56];')
 sub('sampler/link.c','ack107=v[56];',"""ack107=v[56];
        volatile u32 *shared=(volatile u32 *)0x4689f000u;
        volatile u16 *level=(volatile u16 *)(shared+2);
        u32 occupied136=0;
        for(unsigned i=0;i<16;i++){
            u32 raw=v[1+i];
            level[i]=raw&32767;
            occupied136|=(raw>>15)<<i;
        }
        /* Four spare idle words, nibbles indexed by logical track. The ISR
           holds a transient across the gap between display polls. */
        for(unsigned j=0;j<4;j++)shared[24+j]=v[57+j];
        unsigned src143=shared[17]-17u;
        if(src143<16 && shared[16]){
            unsigned q=(v[57+(src143>>2)]>>((src143&3)*4))&15;
            if(shared[28]!=src143 || shared[0]-shared[29]>75 || q>=shared[30]){
                shared[28]=src143;shared[29]=shared[0];shared[30]=q;
            }
        }
        shared[1]=occupied136;shared[0]++;
 """)
 from panels115 import patch
 patch(root)
 from ui127 import cycle
 cycle(root)
 from panel131 import extend131
 extend131(root)
 from panel135 import install
 install(root)
 import fix140;fix140.install(root)
 import shutil
 q141=Path(__file__).parent/'sources'
 for n141 in ('sampler','waverider'):shutil.copytree(root/n141,q141/n141,dirs_exist_ok=True)
 import edit141;edit141.install(root)
 import install142;install142.install(root)
 for name in ['waverider/page.c','sampler/rec.c','sampler/link.c','sampler/fmt.c']:
  (Path(__file__).parent/('generated-'+Path(name).name)).write_text((root/name).read_text())
 from pathlib import Path
 def inject(rel,old,new):
  f=root/rel
  src=f.read_text()
  assert src.count(old)==1,old
  f.write_text(src.replace(old,new))
 inject('sampler/rec.c','    if (it[0] == IT_KNOB && code >= 1 && code <= 8) {','    extern int live77_event(u8 *,u32);\n    if(live77_event(it,code)){it[0]=IT_DROP;return (u32)it;}\n    if (it[0] == IT_KNOB && code >= 1 && code <= 8) {')
 inject('waverider/page.c','    sl_screen(1, 0);','    extern int live77_draw(void *);\n    if(live77_draw(canvas)){sl_screen(1,1);return;}\n    sl_screen(1, 0);')
 # Keep the shared settings sector intact, including bits written by earlier builds.
 j=root/'jump/jump.c'
 s=j.read_text().replace('extern u8 smp_autopv;', 'static u32 saved_bits __attribute__((section(".data")))=0;')
 s=s.replace('if ((set_changed & SET_AUTOPV) == 0)','').replace('    smp_autopv = (sector[2] & SET_AUTOPV) != 0;', 'saved_bits = sector[2] & ~SET_JUMP;')
 s=s.replace('(smp_autopv ? SET_AUTOPV : 0)','saved_bits')
 # Retain the storage interlock. Erase commands and their state are absent.
 e=root/'sampler/erase.c'
 e.write_text('int smp_er_lock __attribute__((section(".data"))) = 0;\n')
 s=cut(s,'/* v0.64 KEYBOARD HOLD','/* v0.81 (QA')
 s=cut(s,'    if (kh_close == 2)', '    if ((code == K_YES')
 j.write_text(s)
 icons(root)
 orig=cpage.LINK_ENTRIES,cbuild.CFLAGS,cf.NEW_TYPES,cf.TYPES_LAST,pages.TYPES_LAST,cf.SHIMS,cf.SHIMS2
 try:
  cpage.LINK_ENTRIES=cpage.SLIDE_ENTRIES+('rc_batch ms_icon_hook ms_label_hook kb_rec_hook smp_machine_commit smp_ui_pop wr_screen wr_lfo_mask smp_tdm_hook jmp_cue jmp_key smp_quant_hook wr_names smp_knob_d smp_knob_at smp_dsp_load smp_skipped_any'.split())+[r[2] for r in cf.JUMP_ISR_SITES]
  import subprocess
  art=subprocess.check_output(['node','scripts/perf89.cjs'], text=True)
  panel=root/'perf80.c'
  panel.write_text(art+__import__("setup138").panel())
  cpage.LINK_SOURCES=cpage.LINK_SOURCES+[panel.resolve()]
  cpage.LINK_ENTRIES.extend(["fxgrid146","seq139","group138_view","live79_led","live77_combo","live77_event","live77_draw","live77","smp_overlay_dirty"])
  cbuild.CFLAGS+=('-Wno-unused-function','-Wno-unused-variable','-Wno-unused-const-variable')
  cf.NEW_TYPES=(5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21)
  cf.SHIMS,cf.SHIMS2=[x.replace(f'#{cf.TYPES_LAST},%', '#21,%') for x in (cf.SHIMS,cf.SHIMS2)]
  cf.TYPES_LAST=pages.TYPES_LAST=21
  yield
 finally:
  cpage.LINK_ENTRIES,cbuild.CFLAGS,cf.NEW_TYPES,cf.TYPES_LAST,pages.TYPES_LAST,cf.SHIMS,cf.SHIMS2=orig

def icons(root):
 from dnfw import msicons as m
 def draw(c):
  for i in range(4):
   x=1+i*8;y=(i%2)*10+2
   c.box(x,y,x+6,y+6);c.fill(x+2,y+2,x+4,y+4)
   if i<3:
    c.line(x+3,y+3,x+11,y+3);c.line(x+11,y+3,x+11,15 if not i%2 else 5)
 def chip(c):
  for i in range(3):
   x=1+i*11
   c.line(x,4,x+4,4);c.line(x+4,4,x+4,17);c.line(x+4,17,x+10,17)
   if i<2:c.line(x+10,17,x+10,4)
 def cz(c):
  import math
  y=11
  for x in range(1,34):
   phase=(x-1)%16
   v=round(11-8*math.cos(math.pi*(phase/3 if phase<3 else 1+(phase-3)/13)))
   c.line(x-1,y,x,v);y=v
 prev=m.ORDER,m.TYPE_ICON,m._DRAW
 try:
  m.ORDER=('PERC','OP-4','CHIP','CZ','WEST','SNARE','METAL','EP-73','KICK','TWIN')
  m.TYPE_ICON={15:'TWIN',5:'PERC',14:'KICK',11:'SNARE',12:'METAL',13:'EP-73',6:'OP-4',8:'CHIP',9:'CZ',10:'WEST'}
  def sc(c):
   import math
   for x in range(1,33):
    def y(z):return 10+int(8*math.sin(4*math.sin(z*.19)))
    c.line(x,y(x),x+1,y(x+1))

  def kick(c):
   import math
   for a in range(2):
    for i in range(64):
     c.line(16+round((10-4*a)*math.cos(i*.1)),10+round((10-4*a)*math.sin(i*.1)),16+round((10-4*a)*math.cos((i+1)*.1)),10+round((10-4*a)*math.sin((i+1)*.1)))
  def snare(c):
   c.box(4,9,29,18);c.line(6,0,20,10);c.line(27,0,13,10)
   for x in range(6,29,5):c.line(x,11,x,16)
  def hat(c):
   c.line(16,2,16,20)
   for y in (6,12):
    c.line(1,y+3,16,y);c.line(16,y,31,y+3);c.line(1,y+3,31,y+3)
  def twin(c):
   for y,dir in [(5,1),(16,-1)]:
    c.line(2,y,31,y)
    for i in range(13):
     x=16+dir*(2*i-12);v=(13-i)//3
     c.line(x,y-v,x,y+v)
  def piano(c):
   c.box(1,3,32,18)
   for x in range(5,32,4):c.line(x,4,x,17)
   for x in (5,9,17,21,25):c.fill(x-1,4,x+1,11)
  m._DRAW=dict(m._DRAW,**{'TWIN':twin,'EP-73':piano,'OP-4':draw,'CHIP':chip,'CZ':cz,'WEST':sc,'PERC':kick,'KICK':kick,'SNARE':snare,'METAL':hat})
  def vector(c):
   c.box(6,1,27,20)
   for x in (6,27):
    for y in (1,20):c.fill(x-1,y-1,x+1,y+1)
   c.line(6,20,19,8);c.line(19,8,27,20);c.line(6,1,19,8);c.line(19,8,27,1);c.fill(17,6,21,10)
  def spectrum(c):
   for j,h in enumerate([4,10,16,8,5,15,20,11,5,3]):
    x=2+3*j;c.fill(x,21-h,x+1,20)
  m.ORDER+=('VECTOR','SPECTRAL')
  m.TYPE_ICON.update({16:'VECTOR',17:'SPECTRAL'})
  m._DRAW.update(VECTOR=vector,SPECTRAL=spectrum)
  def cycle(c):
   import math
   for a in range(3):
    h=6+a*5
    for i in range(23):
     x=i+2+2*a
     def y(j):return h-round(4*math.sin(j*math.pi*2/23)**(1+2*a))
     c.line(x,y(i),x+1,y(i+1))
  m.ORDER+=('CYCLE',)
  m.TYPE_ICON[18]='CYCLE'
  m._DRAW['CYCLE']=cycle
  def route(c):
   for y in (3,10,17):
    c.box(2,y-2,6,y+2);c.line(7,y,12,y);c.line(12,y,17,10)
   c.line(17,10,30,10);c.line(25,5,30,10);c.line(25,15,30,10)
  m.ORDER+=('BUS',)
  m.TYPE_ICON[19]='BUS'
  m._DRAW['BUS']=route
  m.ORDER+=('STRING','LOGIC')
  m.TYPE_ICON.update({20:'STRING',21:'LOGIC'})
  def strings(c):
   import math
   for b in (5,11,17):
    last=b
    for x in range(3,31):
     y=b+round(3*math.sin((x-2)*.35+(b-11)*.1))
     c.line(x-1,last,x,y);last=y
   for x in (1,31):c.line(x,2,x,20)
  def logic(c):
   for y,step in [(2,7),(9,14),(16,5)]:
    for x in range(2,31):
     def b(x):return ((x-2)//step)%2 if step!=5 else (((x-2)//7)^((x-2)//14))%2
     c.line(x,y+4*b(x),x+1,y+4*b(x));c.line(x+1,y+4*b(x),x+1,y+4*b(x+1))
  m._DRAW.update(STRING=strings,LOGIC=logic)
  from artwork import syn
  (root/'sampler/msicon_art.h').write_text(syn(m))
 finally:m.ORDER,m.TYPE_ICON,m._DRAW=prev
