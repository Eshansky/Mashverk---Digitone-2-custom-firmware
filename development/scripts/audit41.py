"""Audit the assembled HW41 image, including shared paths with older mods."""
from op4_coldfire import *
from dnfw.waverider import coldfire as cf
from dnfw.mods import arpmodes,midiarp,inkey
import re
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
for site in ('PJ_BEGIN','PJ_END','PJ_NEW','PJ_LOADED','MODAPPLY','MUTE','LINK_RX','REC_COMBO','LED','KEYNOTES'):
 a=getattr(cf,site+'_SITE')
 old=getattr(cf,site+'_STOCK')
 if isinstance(old,str):old=bytes.fromhex(old)
 assert u.mem_read(a,len(old))==old,site
print('Stock project load/new, mod application, copy, recorder, MIDI receive, keyboard OK')
for spec in (arpmodes.SPEC,inkey.SPECS['arpscale']):
 for e in spec['edits']:
  b=bytes.fromhex(e['new'])
  assert bytes(u.mem_read(e['va'],len(b)))==b,e['what']
for k in sy:
 assert not k.startswith(('mnm_','sl_rec_','sl_tclip_rec','smp_pj_','smp_pl_','smp_fb_','slc_','tn_','pf_','smp_lfo_','smp_mod_apply','smp_autopv','ana_','rt_','smp_rx')),k
 assert not k.startswith('smp_er_') or k=='smp_er_lock'
custom=b''.join(v for _,v in chunks)
assert all(name+b'\0' in custom for name in (b'PERC',b'KICK',b'KICK BODY',b'KICK ATTACK'))
for item in ['TRX-BD' ,'TRX-SD','SAMP','Slice Grid','Sample Level','Sample Slot','Slice Select','ANA','101','Sampler','Recorder','MINI','SID 6581','MONOMACHINE','PULSAR','CHAOS','MODAL','PERFORM','VO-6','DPRO-WAVE','PI-BD','EFM-BD','GND-SN']:
 assert item.encode()+b'\0' not in custom,item
print('No obsolete sample/pool hooks, parameter labels or old machine names')
a=0x80050000
u.mem_write(a,b'\xff'*(258*128))
for k,v in [(0,1),(1,29)]:
 assert call(sy['sl_lock_set'],a,3,14,k,v)
 assert call(sy['sl_lock_get'],a,3,14,k)==v
 assert call(sy['sl_lock_get'],a,3,15,k)==65535
print('Two slide rows independent')
d=Path('../benchmarks/op4')
for f in ['op4-code.bin','op4.bin']:
 print(f,'before', (Path('../backups/pre-hw41')/f).stat().st_size,'after',(d/f).stat().st_size)
for title,blob in [('before',load(Path('../builds/HW40/DN2-HW40-OS1.11.syx').read_bytes())),('after',fw)]:
 _,parts=platform.split(blob.container.find(3).unpack())
 print(title,'added code chunks',sum(len(platform.area.CodeChunk.unpack(v).image) for t,v in parts if t==platform.area.CODE))
print('AUDIT PASS')
