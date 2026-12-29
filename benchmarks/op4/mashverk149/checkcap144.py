from live136 import *
def settype(t,m):u.mem_write(snd(t)+222,bytes([m]))
def allowed(t,m=19):return call(sysym['gr_allowed'],t,m)
setup136()
for t in range(16):settype(t,0)
for t in [15,2,12,5]:
 assert allowed(t)==1
 settype(t,19)
for t in range(16):
 same=t in [2,5,12,15]
 assert allowed(t)==int(same),(t,allowed(t))
 assert allowed(t,0)
 if not same:
  raw=u.mem_read(snd(t),1163)
  assert call(sysym['smp_machine_commit'],0,t,19,0,0)==0
  assert u.mem_read(snd(t),1163)==raw
assert call(sysym['gr_visible'])
assert rd(sysym['gr_refused'])==0
assert b'4 PER PATTERN' in (y/'cf.bin').read_bytes()
settype(5,0);assert allowed(1)
print('MACHINE SEL accepts BUS #1-4, existing BUS, rejects all 12 fifth destinations. No mutation or guard debit. Freeing a track unblocks selection.',flush=True)
for t in range(16):settype(t,19 if t in (0,4,6,10,11,14) else 0)
half(pat+122196,16)
for t in range(16):
 u.mem_write(pat+1701*t,bytes(32));u.mem_write(pat+76368+256*t,b'\xff'*256)
half(pat+4*1701,1);half(pat+76368+4*256,0);u.mem_write(pat+27216,bytes([4,0,60,100,16,0]))
for n in [0,1]:
 call(rcv['twin_poll'],0)
 print('import 6 buses, valid/gated',hex(rd(SH+56)),hex(rd(SH+52)))
 assert rd(SH+56)==[0x451,0xc50][n] and rd(SH+52)==16
 settype(0,0)
print('PASS mixed GATED and THRU, loaded over-limit project, first four only, release and reassign')
