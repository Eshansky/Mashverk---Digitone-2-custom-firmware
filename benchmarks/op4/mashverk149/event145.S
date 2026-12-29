/* Non-muted, condition-checked event. Keep the stock queue and object
   lifetime, redirect only the assignment of audio lanes. */
    .globl event145
event145:
    lea -16(%sp),%sp
    movem.l %d0-%d1/%a0-%a1,(%sp)
    move.l %a0,-(%sp)
    jsr classify145
    addq.l #4,%sp
    tst.l %d0
    bne.s 1f
    movem.l (%sp),%d0-%d1/%a0-%a1
    lea 16(%sp),%sp
    move.l 32(%a0),%d0
    blt.s 2f
    jmp 0x4002656c
2:  jmp 0x4002657c
1:  movem.l (%sp),%d0-%d1/%a0-%a1
    lea 16(%sp),%sp
    jmp 0x40026e50
