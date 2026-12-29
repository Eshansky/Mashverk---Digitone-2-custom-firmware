"""Digitone II OS 1.11 input regression using actual UART parser and key path.
Run with 77 (control) or 79. No dependency on scheduling DMA or RTOS tasks.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path('../emulator/digikit-6f812e9').resolve()))
from emu import device,panelin
exec(Path('scripts/live79_ui.py').read_text().rsplit('def openclose():',1)[0])
dev=device.load('../emulator/digikit-6f812e9/devices/digitone-ii.toml')
u.mem_map(0xfc070000,4096)
# Set FUNC via the OS's key-to-wire lookup, prime input for the header byte.
call(0x4011f7cc,17)
assert rd(0x445a0df0)==16
u.mem_write(0x4029eb7c,b'\1')
u.mem_write(0x445a1e00,bytes(64))
put(0x445a15fc,0)
put(0x445a0df4,0)
records=[]
def capture(uc,pc,length,data):
 p=rd(uc.reg_read(UC_M68K_REG_A7)+8)
 records.append(bytes(uc.mem_read(p,16)))
# Intercept scheduler queue send. Queue receive stub points at q in live79_ui.
u.mem_write(0x40001896,bytes.fromhex('70014e75'))
u.hook_add(UC_HOOK_CODE,capture,begin=0x40001896,end=0x40001896)
def press(code,on,end=0x80001000,drop=False):
 ch,bit=dev.wire_for(code)
 assert rd(0x401f39dc+4*(8*ch+bit))==code
 wire=panelin.encode_buttons(ch,(1<<bit) if on else 0)
 for v in wire:call(0x4011fcdc,v)
 assert len(records)==1,records
 raw=records.pop()
 k,flags=struct.unpack_from('>II',raw,4)
 assert k==code and raw[0]==0
 print('wire',wire.hex(),'->',k,flags,'page',rd(state),end=' ')
 u.mem_write(q,raw)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.reg_write(UC_M68K_REG_D2,ev)
 go(0x4002f178,0x4002f184)
 assert u.reg_read(UC_M68K_REG_D0)==q
 assert (u.mem_read(q,1)[0]==255)==drop
 if drop:
  go(0x4002f184,0x4002f178)
 else:
  go(0x4002f184,0x4002f206)
  assert (rd(ev+12),rd(ev+16))==(code,flags)
  put(sp,0x80001000,screen,ev)
  u.reg_write(UC_M68K_REG_A7,sp)
  go(0x4005ed12,end)
 print('->',rd(state))
def combo():
 trace.clear()
 old=rd(state)
 press(17,1)
 press(50,1)
 assert rd(state)==old
 if rev=='77':
  press(50,0,0x4005f00c)
  assert not rd(state) and cf.REC_COMBO_SITE in trace
  print('HW77 UART: reproduced stock unison branch')
  return
 press(50,0)
 press(17,0)
 assert trace.count(sy['live77_combo'])==1 and not (set(trace)&{0x4005f00c,0x4002916c})
 assert rd(state)==(0 if old else 1)
combo()
if rev=='79':
 def pair(key):
  press(key,1,drop=True)
  press(key,0,drop=True)
 for key in (13,15):
  pair(key)
  assert rd(state)==1
 pair(14)
 assert rd(state)==2
 for key in (25,40):
  pair(key)
 assert rd(state+4)==0x7ffe
 pair(11)
 assert rd(state)==1
 press(50,1)
 press(50,0,drop=True)
 assert rd(state)==2
 combo()
 press(50,1)
 press(50,0,0x4005efa6)
 assert not rd(state)
 print('HW79 UART: open, page switch, close and stock VOICE menu route PASS')
