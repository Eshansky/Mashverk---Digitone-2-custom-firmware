"""Synchronize selected synth and drum voices with the native voice fade, locally to one slot.

In this synth-only renderer the old 32-word PERC record (I2) uses word 0
for the machine marker. Its former effects are disabled. Use 1..7 for event
state and 8..28 for the original packed SYN words. The real input frame,
global note masks and AMP are read-only. The ordinary NaN wipe clears this
record too. Keep this out of the CHIP and WEST renderers.
"""
from dnfw.perc import machines as M, program as P, guard as G
from dnfw.waverider import dsp as D
import frame48

PENDING, TICK, PITCH, VELOCITY, STRIKE, RELEASE, KEYUP = range(1,8)
CACHE = 8
ORIGIN = M.frame_offset(25)-2

def prepare(p, L, marker):
    """R9=slot, R10=146*slot. Select SYN before the normal frame48 decoder."""
    assert marker in (2,3,5,8,9,10,11,12) and ORIGIN==216
    assert L.state==D.PERC_STATE_DM and M.V['on']==0
    assert M.STATE_WORDS*4==D.PERC_STATE_STRIDE==128
    C=L.C
    keys = marker in (5,11)
    # R7 is the trigger for this block, R8 the next. R6 is a saved event.
    p.ld(7,C['trig'])
    p.iconst(8,0)
    p.ldi(6,PENDING,2)
    if keys:p.ldi(2,RELEASE,2)
    p.ld(4,G.BLOCKS)
    p.ldi(5,TICK,2)
    p.sti(TICK,2,4)
    p.iop(5,4,'-',5)
    M.v(p,0,'on')
    p.iconst(12,marker)
    def fresh():
        p.iconst(5,0)
        p.iconst(6,0)
        if keys:p.iconst(2,0)
    p.if_(0,'NE',12,fresh,kind='i')
    # A short guard skip can interrupt a pending note. A newer strike after
    # a gap supersedes it, and an expired note must never spring back.
    def gap():
        p.iconst(12,G.OWED_LIFE)
        p.if_(5,'GT',12,fresh,lambda:p.ifz(7,'NE',fresh),kind='i')
    p.iconst(12,1)
    p.if_(5,'GT',12,gap,kind='i')

    def test_tail():
        def listen():
            p.ld(0,C['buf'])
            p.seti(1,0)
            p.fconst(4,0)
            p.iconst(11,0x7fffffff)
            for k in range(28,32):
                p.ldi(0,k,1)
                p.iop(0,0,'AND',11)
                p.fop(4,4,'MAX',0)
            p.fconst(11,P.MNM_QUIET_LEVEL)
            def queue():
                p.ipass(8,7)
                p.iconst(7,0)
            p.if_(4,'GE',11,queue)
        def active():
            # A pre-rendered silent slot already has a machine tag. Its
            # output lane can hold unrelated data before its first note.
            # Check the engine's actual gate before examining the lane.
            assert D.MNM_RENDER_BYTES >= 512+16*224
            p.lsh(11,9,8)
            p.lsh(12,9,5)
            p.iop(11,11,'-',12)
            p.iconst(12,D.MNM_RENDER_DM+512)
            p.iop(11,12,'+',11)
            p.seti(3,11)
            if marker in (8,9,10):
                # Match the drum renderer's own sleeping threshold. This
                # suppresses false retriggers from another track's FX tail.
                p.ldi(0,6,3)
                for k in (8,9):
                    p.ldi(1,k,3)
                    p.fop(0,0,'+',1)
                p.fconst(12,.00001)
                p.if_(0,'GE',12,listen)
            else:
                p.ldi(0,{2:31,3:11,5:8,11:11,12:3}[marker],3)
                p.ifz(0,'NE',listen)
        p.iconst(12,1)
        p.if_(5,'EQ',12,active,kind='i')

    def pending():
        p.ipass(8,7)
        p.ipass(7,6)
    p.ifz(6,'NE',pending,lambda:p.ifz(7,'NE',test_tail))
    p.sti(PENDING,2,8)
    p.st(C['trig'],7)

    if keys:
        # A note-off paired with a new attack belongs to the old voice.
        # An off arriving as a queued attack starts must survive its reset.
        p.iconst(1,1)
        P._shift_by(p,1,9)
        p.ld(0,P.TRIG_WORD+4)
        p.iop(0,0,'AND',1)
        p.iconst(3,0)
        def early():
            p.ifz(8,'EQ',lambda:p.ipass(3,0))
            p.iconst(0,0)
        p.ifz(6,'NE',early,lambda:p.ifz(8,'NE',lambda:p.iconst(0,0)))
        p.sti(RELEASE,2,3)
        p.iop(0,0,'OR',2)
        p.sti(KEYUP,2,0)
    if marker==11:
        # Latch the old hammer velocity before accepting an adjacent strike.
        p.ldi(4,VELOCITY,2)
        p.sti(STRIKE,2,4)
        def velocity():
            p.lsh(11,9,1)
            P.half(p,4,52,11)
            p.ifz(8,'NE',lambda:p.sti(VELOCITY,2,4),lambda:p.sti(STRIKE,2,4))
        p.ld(0,C['trig'])
        p.ifz(6,'NE',lambda:p.iconst(0,0))
        p.iop(0,0,'OR',8)
        p.ifz(0,'NE',velocity)

    # Capture the address of the live frame. Both virtual frame bases must
    # keep the slot's original halfword parity, including slots 1 and 15.
    p.iconst(12,M.FRAME+ORIGIN)
    p.iop(14,12,'+',10)
    p.iconst(12,-4)
    p.iop(14,14,'AND',12)
    p.ld(4,C['lev'])
    def previous():
        p.ldi(0,PITCH,2)
        p.st(C['lev'],0)
        p.ld(11,C['sbase'])
        p.iconst(12,4*CACHE-M.FRAME-ORIGIN)
        p.iop(11,11,'+',12)
        p.iconst(12,2)
        p.iop(10,10,'AND',12)
        p.iop(10,11,'+',10)
        # When consuming a single note, keep its SYN cache for this block.
        p.ifz(8,'EQ',lambda:p.iconst(14,0))
    p.iop(0,6,'OR',8)
    p.ifz(0,'NE',previous)
    p.ifz(14,'NE',lambda:p.sti(PITCH,2,4))
    p.st(C['c0'],14)
    frame48.prepare(p)

def commit(p,L,slots):
    """After decoding, save exactly the aligned words covering this engine."""
    assert slots and all(25<=k<=64 and M.frame_offset(k)==168+2*k for k in slots)
    words=sorted({(M.frame_offset(k)-ORIGIN+parity)//4
                  for k in slots for parity in (0,2)})
    assert 0<=words[0] and CACHE+words[-1]<M.STATE_WORDS
    def copy():
        p.seti(3,14)
        for k in words:
            p.ldi(0,k,3)
            p.sti(CACHE+k,2,0)
    p.ld(14,L.C['c0'])
    p.ifz(14,'NE',copy)
