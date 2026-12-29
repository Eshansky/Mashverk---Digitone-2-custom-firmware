| The normal track mirror ends at 100. Extended targets never address it.
.globl dest105_eval
dest105_eval:
 cmp.l %d7,%d1
 bcs.s 1f
 movea.l 52(%sp),%a0
 jmp 0x40137a9e
1: tst.l %d7
 bmi.s 2f
 | Same depth and fractional MAC as the normal destination path.
 .word 0x736c,0x0052,0x0681,0xffff,0xc000,0xd281
 .word 0xa001,0x0800,0xa1c0,0x2540,0x006c
 move.l 48(%sp),%d1
 move.l %d0,-(%sp)
 move.l %d7,-(%sp)
 move.l %d1,-(%sp)
 move.l %a5,-(%sp)
 jsr collect105
 lea 16(%sp),%sp
2: jmp 0x40137ad2

| At the ParameterSet virtual call the resolved Sound is in a0.
.globl dest105_lookup
dest105_lookup:
 move.l 4(%sp),%d0
 cmp.l #100,%d0
 bhi.s 1f
 jmp 0x400dc02a
1: move.l %d0,-(%sp)
 move.l %a0,-(%sp)
 jsr id105
 addq.l #8,%sp
 rts

| Append only to the audio ParameterSet. Stock sorting and group navigation
| still run. a3 points at the vector handle. The original tst sets the CCR.
.globl dest105_list
dest105_list:
 move.l 52(%sp),-(%sp)
 move.l (%a3),-(%sp)
 move.l %a5,-(%sp)
 jsr append105
 lea 12(%sp),%sp
 tst.b 0x405c6dd0
 jmp 0x400395c4
