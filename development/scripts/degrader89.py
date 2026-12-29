"""Stereo repeat line shared with brake. All offsets are byte addresses.
The stereo channels use identical positions and envelopes. No unprimed read."""
from dnfw.waverider import dsp as D
from dnfw.sampler.machines import MIX_BUF
# Below COLOUR (+0x100), above the old UI transport state (+0x98).
LO,PENDING,ARM,CUT,REQUEST,ENABLE,TTL,OPEN,WET,DELAY,HEAD,HISTORY=range(D.PERC_L2_LOAD+0x178a0,D.PERC_L2_LOAD+0x178d0,4)

def decode(p,masked,clean,done):
 # Two consecutive parts separated by exactly one legacy control packet.
 # If a half is lost, the old data expires and both processors fade dry.
 def part1():
  masked(2,0,255);p.st(LO,2)
  # tick runs at entry, before dispatch. 3 -> 2 on the legacy packet,
  # 2 -> 1 on the high byte. Any other distance must fail closed.
  p.iconst(2,3);p.st(PENDING,2)
  clean();p.jump('',done)
 p.iconst(12,6);p.if_(1,'EQ',12,part1,kind='i')
 def part2():
  p.ld(2,PENDING)
  def commit():
   masked(2,0,0x200);p.st(CUT,2)
   masked(2,0,0x400);p.st(ARM,2)
   masked(2,0,255);p.lsh(2,2,8)
   p.ld(3,LO);p.iop(2,2,'OR',3)
   masked(3,0,0x800)
   p.ifz(3,'EQ',lambda:p.iconst(2,0))
   p.iconst(12,128)
   p.if_(2,'LT',12,lambda:p.iconst(2,0),kind='i')
   p.lsh(2,2,2);p.st(REQUEST,2)
   p.iconst(2,1);p.st(ENABLE,2)
   p.iconst(2,6);p.st(TTL,2)
  p.iconst(12,1);p.if_(2,'EQ',12,commit,kind='i')
  p.iconst(2,0);p.st(PENDING,2)
  clean();p.jump('',done)
 p.iconst(12,7);p.if_(1,'EQ',12,part2,kind='i')

def tick(p):
 p.ld(1,PENDING)
 def down():
  p.iconst(12,1);p.iop(1,1,'-',12);p.st(PENDING,1)
 p.ifz(1,'NE',down)

def process(p,brake,vinyl_wet,ring,n,end):
 """Entry after BRK. R1..15 and I0..2 saved by the common preamble."""
 f=p.fop
 p.ld(0,ENABLE);p.ifz(0,'EQ',lambda:p.jump('',end))
 p.ld(0,TTL)
 def decay():
  p.iconst(12,1);p.iop(0,0,'-',12);p.st(TTL,0)
 p.ifz(0,'NE',decay)
 def expire():
  for addr in [CUT,ARM,REQUEST]:p.st(addr,0)
 p.ifz(0,'EQ',expire)
 # Wet is the repeat amount. OPEN is attenuation (0=through).
 p.ld(7,WET);p.ld(6,OPEN)
 p.ld(0,CUT);p.fconst(5,0)
 def attack():
  p.fconst(12,1);p.if_(6,'LT',12,lambda:p.fconst(5,1/64))
 def release():p.ifz(6,'NE',lambda:p.fconst(5,-1/64))
 p.ifz(0,'NE',attack,release)
 # BRK and FREZ must never both own the ring. Finish the current
 # crossfade before serving a change in direction or loop length.
 p.ld(2,brake);p.ld(3,vinyl_wet);p.iop(2,2,'OR',3)
 p.ld(1,ARM);p.ifz(2,'NE',lambda:p.iconst(1,0))
 p.ld(8,HISTORY);p.ld(9,REQUEST)
 p.ifz(1,'EQ',lambda:p.iconst(9,0))
 p.if_(9,'GT',8,lambda:p.iconst(9,0),kind='i')
 p.ifz(7,'EQ',lambda:p.st(DELAY,9))
 p.ld(10,DELAY)
 p.if_(9,'NE',10,lambda:p.iconst(9,0),kind='i')
 p.fconst(4,0)
 def rise():
  p.fconst(12,1);p.if_(7,'LT',12,lambda:p.fconst(4,1/64))
 def fall():p.ifz(7,'NE',lambda:p.fconst(4,-1/64))
 p.ifz(9,'NE',rise,fall)
 # A single DROP pass needs no DDR traffic.
 cutonly=p.label('cutonly')
 p.iop(2,7,'OR',1);p.ifz(2,'EQ',lambda:p.jump('',cutonly))
 p.st(HISTORY,8)
 p.iconst(11,4*(n-1))
 # Delay, head, and amount are common to both channels.
 for ch in range(2):
  p.ld(14,HEAD);p.ld(7,WET);p.ld(6,OPEN)
  p.iconst(15,ring+ch*n*4)
  p.iconst(12,MIX_BUF+128*ch);p.seti(0,12);p.seti(1,12)
  p.fconst(8,1)
  def sample():
   p.e('F7 = F7 + F4, R3 = DM(I0, M6);')
   f(6,6,'+',5)
   # Reject non-finite inputs before they can circulate.
   p.lsh(1,3,-23);p.iconst(12,255);p.iop(1,1,'AND',12)
   p.if_(1,'EQ',12,lambda:p.iconst(3,0),kind='i')
   def blend():
    p.iop(0,14,'-',10);p.iop(0,0,'AND',11)
    p.iop(0,15,'+',0);p.seti(2,0);p.ldi(2,0,2)
    # Copy at unity. This makes continuous repetitions bit-exact.
    def mix():
     f(2,2,'-',3);f(2,2,'*',7);f(3,2,'+',3)
    p.if_(7,'LT',8,mix,lambda:p.ipass(3,2))
   p.ifz(7,'NE',blend)
   # Store BEFORE the dropout. This also stores the entry splice, so
   # subsequent repeats cross the loop boundary continuously.
   p.iop(0,15,'+',14);p.seti(2,0);p.sti(0,2,3)
   f(1,8,'-',6);f(3,3,'*',1);p.stpost(1,3)
   p.iconst(12,4);p.iop(14,14,'+',12);p.iop(14,14,'AND',11)
  p.loop_r(13,32,sample)
 p.st(HEAD,14);p.st(WET,7);p.st(OPEN,6)
 p.ld(8,HISTORY);p.iconst(12,128);p.iop(8,8,'+',12)
 p.iconst(12,n*4);p.iop(8,8,'MIN',12);p.st(HISTORY,8)
 p.jump('',end)
 p.place(cutonly)
 p.iconst(0,0);p.st(HEAD,0);p.st(HISTORY,0)
 p.iop(2,6,'OR',5)
 def dry():
  p.ld(0,TTL);p.ifz(0,'EQ',lambda:p.st(ENABLE,0))
  p.jump('',end)
 p.ifz(2,'EQ',dry)
 p.fconst(8,1)
 for ch in range(2):
  p.ld(6,OPEN)
  p.iconst(12,MIX_BUF+128*ch);p.seti(0,12);p.seti(1,12)
  def drop():
   p.e('F6 = F6 + F5, R3 = DM(I0, M6);')
   f(1,8,'-',6);f(3,3,'*',1);p.stpost(1,3)
  p.loop_r(13,32,drop)
 p.st(OPEN,6)
