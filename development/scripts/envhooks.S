.text
.globl env_hook,env_frame_hook
env_hook:
 move.l 4(%sp),%a0
 move.l 144(%a0),%d0
 cmpi.l #3,%d0
 bne.s 1f
 jmp env_draw
1: .word 0x4fef,0xffbc,0x48d7,0x7cfc
 jmp 0x4010e0bc
env_frame_hook:
 lea -16(%sp),%sp
 movem.l %d0-%d1/%a0-%a1,(%sp)
 jsr env_tick
 movem.l (%sp),%d0-%d1/%a0-%a1
 lea 16(%sp),%sp
 .word 0x4878,0xe,0x486a,0xcf4
 jmp 0x400275aa
| The modal window builds its own list. Use the same mask as the encoder.
.globl env_dest_window
env_dest_window:
 btst #16,%d0
 bne.s 1f
 btst #15,%d0
 beq.s 2f
 movea.w #0x0200,%a0
 bra.s 3f
1: movea.w #0x0600,%a0
3: move.l %a0,-28(%a6)
2: jmp 0x4006732e
