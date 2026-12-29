"""Real parameter-set lookup, active sound and track changes between key events."""
from routes72 import *
setup(0x401e1038,1)
put(view+2048,16,38)
put(view+136,5)
const(0x4011c7ba)
assert rd(rd(view)+8)==env['fx70_button']
assert call(rd(rd(view)+136),view)==38
left,right,up,down,yes,no=13,15,11,14,10,12
def read(t):
 return tuple(call(env['ext_get'],sound(t),j)&65535 for j in range(20))
def snapshot():return [read(t) for t in range(16)]
def cursor():return rd(env['pulse_cursor'])
for i in range(16):
 settype(i,(i%13)+1)
 select(i)
 assert param(338,0xffffffff)==ps(i)
 assert call(rd(rd(view)+196),view,338,0xffffffff)==ps(i)
 call(env['ext_set'],sound(i),9,16<<8)
 for j in range(4):call(env['ext_set'],sound(i),16+j,0x7654)
# Exercise up/down on the sound returned to the editor by the same dispatch as G.
calls=[]
codehook(0x40041a40,lambda a:calls.append((a(0),a(1),a(2))))
# Stop at original handler for unrelated events. The real navigation
# itself is tested separately in editor74_test.
stock=0x4006787c
def stop(uc,pc,length,data):uc.emu_stop()
u.hook_add(UC_HOOK_CODE,stop,begin=stock,end=stock)
def send(code,flags=1,expect_stock=False):
 ev=0x80091000
 put(ev+12,code,flags)
 put(sp,0x80001000,view,ev)
 u.reg_write(UC_M68K_REG_A7,sp)
 calls.clear()
 u.emu_start(env['fx70_button'],0x80001000,count=300000)
 assert u.reg_read(UC_M68K_REG_PC)==(stock if expect_stock else 0x80001000),(code,flags,hex(u.reg_read(UC_M68K_REG_PC)))
 if not expect_stock:assert u.reg_read(UC_M68K_REG_D0)&255==1
 if calls:assert calls==[(owner,338,0xffffffff)],calls
def press(k):
 send(k)
 send(k,16)
def plain(k):send(k,1,True)
for i in range(16):
 select(i)
 before=snapshot()
 plain(left)
 plain(up)
 press(yes)
 assert cursor()==i
 press(up)
 after=snapshot()
 expected=list(before)
 row=list(before[i])
 row[16+i//4]|=8<<(4*(i%4))
 expected[i]=tuple(row)
 assert after==expected,(i,before[i],after[i])
 press(down)
 assert snapshot()==before
 press(right)
 assert cursor()==(i+1)%16
 # Switch track without any intervening draw. No arrow may write the new sound.
 select((i+1)%16)
 plain(up)
 plain(right)
 select(i)
 plain(up)
 assert snapshot()==before
print('16 tracks, 16 step positions, real LVL lookup, no cross-track changes PASS')
for k in (1,2,3,4,5,6,7,8,16):
 press(yes)
 plain(k)
 plain(up)
for k in (left,right,up,down,yes,no):send(k,3,True)
press(yes)
for k in (up,down,yes,no):send(k,3,True)
for k in (left,right):
 send(k,3)
 send(k,18)
press(no)
plain(no)
# A FUNC rotation belongs only to the active editor. Check all 20 extension
# words on all tracks, including silent levels, plus the stock kit memory.
for t in range(16):
 call(env['ext_set'],sound(t),9,(t+1)<<8)
 for j in range(4):call(env['ext_set'],sound(t),16+j,((0x348b+0x9acf*j)^t)&65535)
for t in range(16):
 select(t)
 origin=bytes(u.mem_read(kit,23921))
 orig=snapshot()
 press(yes)
 send(right,3)
 send(right,18)
 after=snapshot()
 assert bytes(u.mem_read(kit,23921))==origin
 assert [row for i,row in enumerate(orig) if i!=t]==[row for i,row in enumerate(after) if i!=t]
 assert orig[t][:16]==after[t][:16]
 def pattern(row):return [row[16+i//4]>>(4*(i%4))&15 for i in range(16)]
 old=pattern(orig[t])
 assert pattern(after[t])==[old[t]]+old[:t]+old[t+1:]
 send(left,3)
 send(left,18)
 assert snapshot()==orig
 select((t+1)%16)
 send(right,3,True)
 assert snapshot()==orig and bytes(u.mem_read(kit,23921))==origin
print('FUNC shifts isolated across 16 sounds, stock kit unchanged PASS')
before=snapshot()
# Verify a held page key and TRK leave the stock shortcuts available.
const(0x4011f7e4,1)
u.ctl_flush_tb()
plain(yes)
assert snapshot()==before
print('Page keys, TRK, FUNC combinations and stock NO PASS')
