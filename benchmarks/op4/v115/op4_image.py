"""Synth-only SHARC stream. No legacy drum tables in the boot stream."""
from dnfw.waverider import dsp as D
from dnfw.image import bootstream
from dnfw.md import core as MD
from dnfw.sampler import program as S
from dnfw.perc import guard as G
from pathlib import Path
import struct
out=Path('../benchmarks/op4')
# Raw voice peaks only. The guard adds its own margin at run time.
# Keep the two HW82 static weight arrays independent of these refinements.
def guard_peaks():
 from hw21_weights import peaks
 validation={12:7171}  # highest additional cost in HW82/checks, METAL
 return {ty:max(cost,validation.get(ty,0)) for ty,cost in peaks.items()}

def md_only():
 import op4_trx
 op4_trx.configure()
 from dnfw.perc import program as P
 P.MNM_TYPES={6:0,7:1,8:2,9:3,10:4,5:5,11:6,12:7,13:8,14:9,15:10}
 P.CUSTOM_COSTS=guard_peaks()
 if P.CUSTOM_COSTS.keys()!=P.MNM_TYPES.keys():
  raise ValueError('Missing synth CPU Guard calibration')
 MD._mnm_values=lambda:[]
 MD._mnm_pairs=lambda:0
 MD._ZPACK=None
 MD.TABLE_LAYOUT=MD._table_layout()
 MD.Z_N=len(MD._z_values())
 assert MD.TABLE_LAYOUT['mnm'][1]==0
def meter():
 p=S.Prog("emit",prefix="meter",fast=True)
 p.raw(".SECTION/PM seg_pmco;")
 p.raw(".GLOBAL wr_meter.;")
 p.raw("wr_meter.:")
 p.jump_abs("",12439552,"TWIN RX")
 S.tdm_tx(p,None,meter_only=True)
 G.end_mark(p)
 p.e(f"JUMP {D.PING_SW:#x};")
 p.emit_subs()
 p.raw(".wr_meter..end:")
 p.raw("      .type wr_meter.,STT_FUNC;")
 return p.text()
def synth_limit(p,*args):
 # With no sampler voices the reservation is always zero. Keep the HW3 limit.
 p.iconst(0,0);p.st(G.RESERVE,0)
 p.ld(8,G.LIMIT);p.st(G.LIMIT_PERC,8)
def synth_lookup():
 # Word zero is the -1 sentinel. Only registered synths use the common
 # renderer. The original frame still carries the individual machine ID.
 from dnfw.perc import program as P
 words=[0]*(1+D.MACHINE_TYPES)
 words[1:1+P.MACHINE_TYPE]=D.LOOKUP_STOCK[:P.MACHINE_TYPE]
 for ty in P.MNM_TYPES:
  if not P.MACHINE_TYPE<=ty<D.MACHINE_TYPES:
   raise ValueError(f'Invalid custom machine ID {ty}')
  words[1+ty]=P.MACHINE_TYPE
 return struct.pack(f'<{len(words)}I',*words)
def stream(stock,code,table,telemetry,flt,*,shared_main=False):
 md_only()
 assert len(code)+len(table)<=len(D.objects()['perc'])
 assert len(telemetry)+128<=D.SMP_L2_SPAN
 orig=D.spans,D.ddr_spans,D.l2_spans,D.lookup16,D._smp_tables
 def regions():
  spans=[r for r in orig[0]() if r[1] not in {D.dm_to_load(a) for a in (D.SMP_SCRATCH_DM,D.SMP_STAGE_DM,D.SMP_DEC_DM,D.REC_GAIN_DM,D.REC_GAIN_DM+16)}]
  name,at,blob=spans[-1]
  assert at==D.dm_to_load(D.PING_CODE_DM)
  offset=BANK-D.PING_CODE_DM
  assert offset>=len(D.objects()['ping'])+64 and offset+len(wave)<=len(blob)
  assert not any(blob[offset:offset+len(wave)+644])
  import kick52_layout as k
  start=k.BASE-D.PING_CODE_DM
  assert start>offset+len(wave)+644 and start+len(k.bank)<=len(blob) and not any(blob[start:start+len(k.bank)])
  blob=blob[:start]+k.bank+blob[start+len(k.bank):]
  spans[-1]=(name,at,blob[:offset]+wave+blob[offset+len(wave):])
  import fast81
  spans[-1]=(name,at,fast81.fast_data(spans[-1][2]))
  return spans
 def ddr():
  r=[r for r in orig[1]() if r[1]<D.SMP_POOL_DDR and r[1]!=D.MD_DELAY_DDR]
  return r
 from wave_osc2 import expand
 wave=expand(Path('scripts/wave_bank.bin').read_bytes())
 from wave_dsp import BANK,CACHE,NEXT
 assert len(wave)==9216 and BANK+len(wave)==CACHE
 wave=bytearray(wave)
 for i in range(8):
  pos=8192+64*i
  delta=struct.unpack_from('<I',wave,pos)[0]-0x200B1000
  assert delta in (256,2304,4352,6400)
  struct.pack_into('<I',wave,pos,BANK+delta)
 wave=bytes(wave)
 import diff54 as df,live77_dsp as perf
 objs=df.objects()
 assert D.SMP_L2_LOAD+len(telemetry)+128<=df.BASE
 diffusion=b''.join(objs)
 def l2():
  r=[r for r in orig[2]() if r[1] not in {D.PERC_L2_LOAD,D.SMP_L2_LOAD,D.SMP_TABLES_L2,D.MAIN_TAP_L2,D.MNM_DT_L2}]
  obj=code.ljust(len(D.objects()['perc'])-len(table),bytes(1))+table
  assert len(code)<=perf.BASE-D.PERC_L2_LOAD
  import fast81
  obj=fast81.expdata(perf.install(obj,len(table),shared_main),len(table))
  assert D.SMP_L2_LOAD+len(telemetry)+128<=0x200B1000 and 0x200B3400+len(flt)+128<D.PVMIX_L2_LOAD
  import west_layout as sc
  assert 0x200B3400+len(flt)+128<=sc.BASE and sc.BANK+len(sc.bank)<=D.PVMIX_L2_LOAD
  return r+[('Delay diffusion',df.BASE,diffusion+bytes(df.END-df.BASE-len(diffusion))),('WEST tables',sc.BANK,sc.bank),('LPG',0x200B3400,flt+bytes(128)),('Custom synths',D.PERC_L2_LOAD,obj+bytes(64)),('CPU/SKIP',D.SMP_L2_LOAD,telemetry+bytes(128))]
 try:
  D.lookup16=synth_lookup
  D._smp_tables=lambda:b''
  D.spans,D.ddr_spans,D.l2_spans=regions,ddr,l2
  data=bytearray(D.section7(stock))
 finally:
  D.spans,D.ddr_spans,D.l2_spans,D.lookup16,D._smp_tables=orig
 bootstream.write_span(data,D.sw_to_load(D.PVMIX_SITE_SW),D.PVMIX_SITE_STOCK)
 df.patch(data,objs)
 perf.hooks(data,shared_main)
 routes=synth_lookup()
 assert bootstream.read_span(data,D.dm_to_load(D.LOOKUP16_DM-4),len(routes))==routes
 assert bootstream.read_span(data,D.dm_to_load(BANK),len(wave))==wave
 assert not any(bootstream.read_span(data,D.dm_to_load(CACHE),NEXT+4-CACHE))
 assert len(data)<1048576,len(data)
 print('DSP',len(data))
 return D._finish(data)
