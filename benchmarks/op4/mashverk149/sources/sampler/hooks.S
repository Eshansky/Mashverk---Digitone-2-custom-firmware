| The sample link's hooks in stock code (csrc/sampler/link.c, docs/sampler.md): each
| replaces a few bytes with a `jsr` here, calls the C, and replays what it replaced.
| (v0.20: the frame builder's hook is gone: the frame is stock's again.)

        .text
        .globl  smp_quant_hook
smp_quant_hook:
        lea     -12(%sp), %sp
        movem.l %d0-%d1/%a1, (%sp)
        move.l  %d4, -(%sp)                     | v0.32: the record id (the setter's d4)
        move.l  %d3, -(%sp)
        move.l  %d2, -(%sp)
        move.l  %d0, -(%sp)
        jsr     smp_quant
        lea     16(%sp), %sp
        move.l  %d0, %d3
        movem.l (%sp), %d0-%d1/%a1
        lea     12(%sp), %sp
        movea.l %d0, %a0
        move.w  %d3, 0x14(%a0,%d2.l*2)
        rts

| The SSI audio ISR 0x40025e36 at 0x40026098 (was: move.l %fp,%d2 ; addi.l #-72,%d2, 8
| bytes; now jsr here and a nop), v0.16: every mode's transmit fill has ended there
| (docs/link-research.md 6c), so smp_tdm(h) writes our packet into slots 8..15 of the
| transmit half h = %fp@(-56) and reads the DSP's from slots 14..15 of the receive half.
| Every register lives on in the ISR, so every one C may touch is kept; d2 leaves as the
| two replayed instructions leave it (the ISR pushes it next).
        .globl  smp_tdm_hook
smp_tdm_hook:
        lea     -20(%sp), %sp
        movem.l %d0-%d2/%a0-%a1, (%sp)
        move.l  -56(%fp), -(%sp)
        jsr     smp_tdm
        addq.l  #4, %sp
        movem.l (%sp), %d0-%d2/%a0-%a1
        lea     20(%sp), %sp
        move.l  %fp, %d2
        addi.l  #-72, %d2
        rts

| v0.38, per-project pools (csrc/sampler/pools.c, docs/project-pools.md): four detours in the
| OS's project code, each entered by a `jmp` (so the stack is as the stock code left it),
| each replaying what it replaced and going on where it left off. They only count and note
| the slot, in the OS's own task; pools.c's poll does the work in the UI task. Each bumps
| smp_blank_req too: the audio ISR's next packets empty the DSP's directory at once, so no
| sample track plays a sample of the old pool while the new one is set up.
|
| ProjectManager's load 0x40042E6E(project, slot, cb), its entry (was: lea -36(%sp),%sp ;
| movem.l %d2-%d5/%a2,(%sp)): a LOAD begins (it may fail: smp_pj_ends says when it is over)
        .globl  kb_rec_hook
kb_rec_hook:
        move.l  4(%sp), -(%sp)                  | rec (the caller's argument)
        jsr     0x40055cca                      | is grid recording on now?
        addq.l  #4, %sp
        tst.b   %d0
        bne.s   1f                              | on: stock goes on to keep and clear KEYBOARD
        tst.b   136(%a2)
        beq.s   1f                              | KEYBOARD was off when it began: nothing to give back
        clr.b   136(%a2)
        moveq   #1, %d0
        move.l  %d0, -(%sp)
        move.l  116(%a2), -(%sp)
        jsr     0x40047002                      | KEYBOARD on again (stock's release path's call)
        addq.l  #8, %sp
        moveq   #0, %d0                         | stock's answer: off
1:      rts

| v0.65 PROJECT RAM banks (docs/banks.md): the per-frame driver's jsr 0x40137726 at 0x400272d4 (the
| LFOs, once a frame for every track, seven arguments on the stack). Here: the caller's return
| put aside, so the arguments lie where the evaluator expects them; the evaluator; then
| smp_lfo_fix (link.c) puts each sample voice's bank back from its target (an LFO's raw offset
| on SAMP's word moves its low byte, the bank); d0 as the evaluator left it, the return back.
| The caller pops the arguments itself (lea 28(%sp),%sp). The audio interrupt does not nest.
        .globl  ms_icon_hook
ms_icon_hook:
        move.l  %a2, -(%sp)
        move.l  8(%sp), -(%sp)                  | the screen (stock's first argument)
        jsr     ms_icon_c
        addq.l  #8, %sp
        tst.l   %d0
        bne.s   1f
        jmp     0x401157fc
1:      rts

| At 0x4005b8c8, stock's pea 0x40210800 ("SYN"): the label pushed in its place. a2 the
| view; d0/d1/a0/a1 are free here (the text call's arguments follow from d2, d3).
        .globl  ms_label_hook
ms_label_hook:
        move.l  %a2, -(%sp)
        jsr     ms_label_c
        addq.l  #4, %sp
        movea.l (%sp)+, %a0
        move.l  %d0, -(%sp)
        jmp     (%a0)
