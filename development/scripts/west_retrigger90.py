"""Synchronise a WEST retrigger with the stock 32-sample voice fade.

I3 and R14 point at the current slot. Private words 0..10 belong to the
oscillators and motion. 11 is the queued trigger, 12 the last block,
16..48 hold 32 decoded SYN values and the pitch, within the 56-word slot.
The shared AMP, frame, trigger mask and other voices are never written here.
"""
from dnfw.perc import guard as G, program as P

def emit(p, C, a):
    assert 16 + 33 <= 224 // 4
    # R7 is the trigger to render now. R8 is the one to queue for next time.
    p.ld(7, C['trig'])
    p.iconst(8, 0)
    p.ldi(6, 11, 3)
    p.ld(4, G.BLOCKS)
    p.ldi(5, 12, 3)
    p.sti(12, 3, 4)
    p.iop(5, 4, '-', 5)
    p.ld(0, C['lev'])
    p.st(a + 128, 0)
    p.iconst(11, 64)
    p.iop(14, 11, '+', 14)
    p.seti(1, 14)
    p.iconst(0, a)
    p.seti(4, 0)

    def transfer(direction):
        # Keep the original attack frame across short p-locks and slides.
        def one():
            if direction == 'save':
                p.ldpost(0, 4)
                p.stpost(1, 0)
            elif direction == 'restore':
                p.ldpost(0, 1)
                p.stpost(4, 0)
            else:
                p.ldi(0, 0, 1)
                p.ldi(1, 0, 4)
                p.stpost(1, 1)
                p.stpost(4, 0)
        p.loop_r(9, 11, lambda: [one() for _ in range(3)])

    def decide():
        # A note after a gap, e.g. a resting or stolen slot, starts immediately.
        # Only examine a previous buffer for an active, contiguous WEST voice.
        def tail():
            p.ldi(0, 1, 3)
            def listen():
                p.ld(0, C['buf'])
                p.seti(2, 0)
                p.fconst(4, 0)
                p.iconst(11, 0x7fffffff)
                for k in range(28, 32):
                    p.ldi(0, k, 2)
                    p.iop(0, 0, 'AND', 11)
                    p.fop(4, 4, 'MAX', 0)
                p.fconst(11, P.MNM_QUIET_LEVEL)
                def queue():
                    p.ipass(8, 7)
                    p.iconst(7, 0)
                p.if_(4, 'GE', 11, queue)
            p.ifz(0, 'NE', listen)
        p.iconst(11, 1)
        p.if_(5, 'EQ', 11, tail, kind='i')

    def queued():
        # Adjacent notes consume the previous event and keep the new one.
        p.ipass(8, 7)
        p.ipass(7, 6)
    p.ifz(6, 'NE', queued, lambda: p.ifz(7, 'NE', decide))
    p.sti(11, 3, 8)
    p.st(C['trig'], 7)
    p.ifz(8, 'NE', lambda: transfer('swap'),
          lambda: p.ifz(6, 'NE', lambda: transfer('restore'), lambda: transfer('save')))
    p.ld(0, a + 128)
    p.st(C['lev'], 0)
    p.ld(0, C['sbase'])
    p.seti(2, 0)
