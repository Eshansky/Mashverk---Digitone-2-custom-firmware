"""Shared synth dispatch. The live guard still sees the original key, cost and ordering."""
import struct
from dnfw.perc import program as P, machines as M
from dnfw.waverider import dsp as D
from dnfw.image import bootstream
import kick52_layout as kick, cz17_layout as cz

# The old GRAN voice state is empty in this synth-only image. The left
# neighbour is KICK's time bank and the right neighbour is voice scratch.
SINE=D.GRAN_STATE_DM
CZ=SINE+0x440
COST=SINE+0x700
EXP=D.PERC_L2_LOAD+0x18900
def tables():
 from op4_dsp import SLOT_COSTS
 assert set(P.MNM_TYPES)==set(SLOT_COSTS)==set(range(5,16))
 assert [P.MNM_TYPES[t]+1 for t in range(5,16)]==[6,1,2,3,4,5,7,8,9,10,11]
 costs=struct.pack('<16I',*(SLOT_COSTS.get(i,0) for i in range(16)))
 return [(SINE,D._perc_sine()[:257*4]),(CZ,cz.bank),(COST,costs)]
def fast_data(blob):
 end=kick.BASE+len(kick.bank)
 for a,v in tables():
  k=a-D.PING_CODE_DM
  assert end<=a and a+len(v)<=D.MNM_RENDER_DM
  assert k>=0 and k+len(v)<=len(blob) and not any(blob[k:k+len(v)])
  blob=blob[:k]+v+blob[k+len(v):]
  end=a+len(v)
 return blob
def expdata(blob,used):
 from live77_dsp import LUT
 data=D._perc_tables()[:513*4]
 at=EXP-D.PERC_L2_LOAD
 assert LUT+128*16<=EXP and at+len(data)<=len(blob)-used
 assert not any(blob[at:at+len(data)])
 return blob[:at]+data+blob[at+len(data):]
def check(data):
 for a,v in tables():
  assert bootstream.read_span(data,D.dm_to_load(a),len(v))==v
 assert bootstream.read_span(data,EXP,2052)==D._perc_tables()[:2052]
def slot_cost(p,u):
 # Header is a fixed 16-entry little-endian array of halfwords. Unknown
 # types saturate at the extra zero entry, never to the last real engine.
 p.ld(2,M.FRAME+148+4*(u//2))
 if u&1:p.lsh(2,2,-16)
 else:p.iconst(12,65535);p.iop(2,2,'AND',12)
 p.iconst(12,15);p.if_(2,"GT",12,lambda:p.iconst(2,0),kind="i")
 p.lsh(2,2,2);p.iconst(12,COST);p.iop(2,12,'+',2);p.seti(1,2)
 p.ldi(4,0,1);p.ipass(14,4)
def order(p,keys,order,normal):
 # For an ordered chord, or when all voices are stock, rank is identity.
 # New notes, steals and mixed timbres retain the ordinary comparison sort.
 unsorted=p.label('rank');done=p.label('ordered')
 p.ld(0,keys)
 for j in range(1,16):
  a=j&1
  p.ld(a,keys+4*j);p.e(f'COMP(R{a}, R{1-a});');p.jump('LT',unsorted)
 for j in range(16):p.iconst(9,j);p.st(order+4*j,9)
 p.iconst(9,16);p.jump('',done)
 p.place(unsorted);normal();p.place(done)
def prefix(p,L):
 # Input is ORDER, sorted by unique (age,slot). Include the weight even
 # when the subsequent time check skips a voice. Resting slots cost zero.
 p.lsh(12,9,2);p.iconst(11,P.MNM_SCRATCH+P.MNM_COSTS_OFF)
 p.iop(12,11,'+',12);p.seti(1,12);p.ldi(0,0,1)
 p.ld(8,L.C['mcost']);p.iop(0,8,'+',0);p.st(L.C['mcost'],0)
def budget(p,L):
 p.ld(8,L.C['mcost']);p.ld(9,L.C['t'])
 p.lsh(12,9,2);p.iconst(11,P.MNM_SCRATCH+P.RESTS_OFF)
 p.iop(12,11,'+',12);p.seti(1,12);p.ldi(5,0,1)
 p.iconst(12,P.MNM_QUIET_BLOCKS)
 p.if_(5,'GE',12,lambda:p.iconst(8,P.MNM_BUDGET+1),kind='i')
 p.iconst(12,P.MNM_BUDGET)
 p.if_(8,'GT',12,lambda:(p.iconst(0,1),p.st(L.C['mskip'],0)),kind='i')
def voice_setup(p,L):
 C=L.C
 p.ld(9,C['t']);P.raw_type(p,2)
 # Only the ten contiguous custom IDs can reach this path.
 p.iconst(12,5);p.iop(0,2,'-',12)
 p.ifz(0,'EQ',lambda:p.iconst(0,6),lambda:p.if_(0,'GT',12,lambda:p.inc(0),kind='i'))
 p.st(C['mnm'],0)
 p.lsh(12,9,7);p.iconst(11,L.state);p.iop(12,11,'+',12)
 p.seti(2,12);p.st(C['sbase'],12)
 p.ld(0,P.MNM_SCRATCH+P.TRIG_EFF_OFF);p.lsh(0,0,-16)
 p.iconst(1,1);P._shift_by(p,1,9);p.iop(0,0,'AND',1);p.st(C['trig'],0)
 # The legacy machine's silent-tail branch requires mnm==0, impossible here.
 p.lsh(12,9,2);p.iconst(11,P.BUFFERS);p.iop(12,11,'+',12)
 p.seti(1,12);p.ldi(0,0,1);p.st(C['buf'],0)
 p.iconst(0,0);p.st(C['tmp'],0)


def peak4(p):
 # Process four consecutive samples in order without dropping either
 # sign. Never read beyond the last word of the render buffer.
 p.ldpost(6,4)
 for j in range(4):
  r=6-(j&1)
  p.fop(7,7,'MAX',r)
  if j<3:p.e(f'F{r} = F13 - F{r}, R{11-r} = DM(I4, M6);')
  else:p.fop(r,13,'-',r)
  p.fop(7,7,'MAX',r)
