"""Delay page G, FX slot 70, kit-local reserve, transport alongside Ping Pong."""
import struct
from dnfw.patch.assemble import assemble
def install(main,chunk,*,linked):
 addr,image=chunk
 data=bytearray(image)
 def hook(pc,expected,body,resume=None):
  i=pc-0x40000400;old=bytes.fromhex(expected);entry=addr+len(data)
  assert len(old)>=6 and main[i:i+len(old)]==old,hex(pc)
  main[i:i+len(old)]=bytes.fromhex('4ef9')+struct.pack('>I',entry)+bytes.fromhex('4e71')*((len(old)-6)//2)
  data.extend(assemble('.text\n'+body+'\n jmp '+hex(resume if resume is not None else pc+len(old))+'\n',base=entry))
 hook(0x400c9e04,'42b942432f0c',' move.l %d0,%sp@-\n move.l #332,%d0\n move.l %d0,0x42432f0c\n move.l %sp@+,%d0')
 hook(0x400dc800,'23c042c647a8',' move.l %d0,%sp@-\n move.l #332,%d0\n move.l %d0,0x42c64ac0\n move.l %sp@+,%d0\n move.l %d0,0x42c647a8')
 # The four reserved bytes at 156 are zeroed by the stock writer.
 hook(0x400dce10,'256b00ca0098','''
 move.l %a3@(202),%a2@(152)
 moveq #0,%d0
 move.b %a3@(140),%d0
 andi.l #127,%d0
 beq.s 1f
 ori.l #0x44494600,%d0
 move.l %d0,%a2@(156)
1:''')
 hook(0x400dcdbe,'2368009800ca','''
 move.l %a0@(152),%a1@(202)
 move.l %a0@(156),%d0
 eori.l #0x44494600,%d0
 cmpi.l #127,%d0
 bls.s 1f
 moveq #0,%d0
1: lsl.l #8,%d0
 move.w %d0,%a1@(140)''')
 # Working-project edits bypass the full writer. Stock maps FX slot 70
 # to stored id 0, so its normal store would overwrite the first word.
 # Keep the original continuation for both event shapes. Do not extend
 # the common FX map: it is also used for unrelated destinations.
 for pc,old,compare,store,resume in (
  (0x40030068,'37804a0460be','cmpi.l #70,%d2','move.w %d0,%a3@(4,%d4:l:2)',0x4003002c),
  (0x400300ca,'37802a046066','move.l %a0,%d1\n cmpi.l #70,%d1','move.w %d0,%a3@(4,%d2:l:2)',0x40030136)):
  hook(pc,old,f'''
 {compare}
 beq.s 1f
 {store}
 bra.s 3f
1: lsr.l #8,%d0
 andi.l #127,%d0
 beq.s 2f
 ori.l #0x44494600,%d0
2: move.l %d0,%a3@(156)
3:''',resume)
 # The PERF frame writer carries DIFF and the original Ping Pong bit.
 # Use the current MOD/FX link. A cached env.json may refer to a different
 # executable (HW95 entered the previous function's epilogue at start).
 tx=linked["transport77"]
 assert not tx%2 and 0x46800000<=tx<0x46900000
 hook(0x400275ca,'48780010486a0d14',f"""
 lea -16(%sp),%sp
 movem.l %d0-%d1/%a0-%a1,(%sp)
 jsr {tx:#x}
 movem.l (%sp),%d0-%d1/%a0-%a1
 lea 16(%sp),%sp
 .word 0x4878,0x0010,0x486a,0x0d14""")
 assert addr+len(data)<0x46710000
 return addr,bytes(data)
