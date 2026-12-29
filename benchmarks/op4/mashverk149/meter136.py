"""Sixteen unsigned peak values and physical AMP occupancy in the idle position lanes."""
from dsp135 import *
from dnfw.sampler import machines as SM
START=SIDE+256
def meter136():
 g=z.start('meter136');c=g.iconst;i=g.iop
 # In this build the old playback position slots contained zero. Keep the
 # sequence number, guard telemetry, sampler ACK and checksum path intact.
 c(0,0x258f68);g.seti(1,0)
 c(0,SM.LINK_BUF+4);g.seti(3,0)
 c(9,16);c(8,0x7fffffff);c(10,0x2547a0+28)
 g.place('again');c(0,0)
 # One word is already live. Fold three at a time, prefetching during MAX.
 # Finish sample 64 outside the loop to avoid touching a neighbour's data.
 g.ldpost(1,1)
 g.e('LCNTR = 21, DO peakend UNTIL LCE;')
 for k in range(3):
  i(1,1,'AND',8)
  if k==2:g.raw('peakend:')
  g.e('R0 = MAX(R0, R1), R1 = DM(I1, M6);')
 i(1,1,'AND',8)
 g.e('R0 = MAX(R0, R1);')
 # Scale full range to 0.25 at the input tap. Clamp before fixed conversion.
 g.fconst(12,32767/131072);i(0,0,'MIN',12)
 c(12,17);g.e('R0 = FIX F0 BY R12;')
 g.seti(4,10);g.ldi(1,0,4);c(12,5);g.e('COMP(R1,R12);');g.jump('EQ','free')
 c(12,4);g.e('COMP(R1,R12);');g.jump('NE','busy')
 g.ldi(1,3,4);i(1,1,'AND',8);c(12,0x37800000);g.e('COMP(R1,R12);');g.jump('LT','free')
 g.place('busy');c(12,32768);i(0,0,'OR',12)
 g.place('free');g.stpost(3,0);c(12,44);i(10,10,'+',12)
 g.e('R9 = R9 - 1;');g.jump('NE','again')
 c(0,0);g.jump_abs('',D.SMP_SW+81,'guard telemetry')
 return loc.asm(g,'meter136',START)
def replace136(dst,root):
 meter=(root.parent/'twin107/cf/hw41/meter.bin').read_bytes()
 adr=D.SMP_L2_LOAD
 assert bs.read_span(dst,adr,170)==meter[:170]
 assert meter[66:72]==bytes.fromhex('00112d0084f9')
 bs.write_span(dst,adr+66,jump(sw(START)))
