"""LPG shares LP4 frequency and resonance. DAMP owns slot 66 only for LPG."""
import struct
from dnfw.patch.assemble import assemble
addr=0x4670f000
def install(main):
 def edit(a,old,new):
  i=a-0x40000400; old=bytes.fromhex(old)
  assert len(old)==len(new) and main[i:i+len(old)]==old,hex(a)
  main[i:i+len(old)]=new
 def ptr(a,old,x):edit(a,'%08x'%old,struct.pack('>I',x))
 data=bytearray(struct.pack('>8I',0,1,4,3,5,2,6,7))
 edit(0x4004db0c,'48780018',bytes.fromhex('48780020'))
 edit(0x4004db32,'41e80018',bytes.fromhex('41e80020'))
 ptr(0x4004db2e,0x401ddd58,addr+32)
 ptr(0x4004db38,0x401ddd40,addr)
 table=addr+32
 i=0x401f77ac-0x40000400
 data.extend(main[i:i+72])
 data.extend(struct.pack('>6I',table+96,table+96,0,table+100,table+100,0)+b'LPG\0PAR EQ\0\0')
 for a in (0x400dc3a4,0x400dc3ca):edit(a,'7205',bytes.fromhex('7207'))
 ptr(0x400dc3b6,0x401f77ac,table)
 ptr(0x400dc3de,0x401f77b0,table+4)
 edit(0x400dd2bc,'143c0007',bytes.fromhex('143c0009'))
 def hook(a,old,asm):
  edit(a,old,b'\x4e\xf9'+struct.pack('>I',addr+len(data))+b'\x4e\x71'*((len(old)-12)//4))
  data.extend(assemble('.text\n'+asm))
 hook(0x400dc096,'7405b48965c2',"""
 moveq #6,%d2
 cmp.l %a1,%d2
 bcs.s 2f
 bne.s 1f
 tst.l %d1
 bne.s 3f
 move.l #331,%d0
 jmp 0x400dc0ac
3: moveq #1,%d2
 movea.l %d2,%a1
1: jmp 0x400dc09c
2: jmp 0x400dc05e
""")
 # Independent title with the same COW string header used for SYN pages.
 data.extend(struct.pack('>III',3,3,0xffffffff))
 mi=addr+len(data)
 data.extend(b'LPG\0')
 md=addr+len(data)
 data.extend(struct.pack('>11I',mi,mi,45,46,47,48,39,40,331,49,10))
 data.extend(struct.pack('>III',13,13,0xffffffff))
 ei=addr+len(data)
 data.extend(b'Parametric EQ\0\0\0')
 ed=addr+len(data)
 data.extend(struct.pack('>11I',ei,ei,*range(341,349),10))
 ids=addr+len(data)
 data.extend(struct.pack('>9I',345,347,344,341,44,346,342,348,343))
 hook(0x400dc03a,'b28865202208',f"""
 cmpa.l #7,%a1
 bne.s 1f
 move.l %a0,%d2
 subi.l #66,%d2
 cmpi.l #8,%d2
 bhi.s 1f
 movea.l #{ids:#x},%a1
 move.l %a1@(0,%d2:l:4),%d0
 jmp 0x400dc0ac
1: cmp.l %a0,%d1
 bcs.s 2f
 move.l %a0,%d1
 jmp 0x400dc040
2: jmp 0x400dc05e
""")
 hook(0x400c24b0,'7205202f0004',f"""
 move.l %sp@(4),%d0
 cmpi.l #7,%d0
 bne.s 2f
 move.l #{ed:#x},%d0
 rts
2: cmpi.l #6,%d0
 bne.s 1f
 move.l #{md:#x},%d0
 rts
1: moveq #5,%d1
 jmp 0x400c24b6
""")
 hook(0x4006eca0,'7005b08465000094',"""
 moveq #6,%d0
 cmp.l %d4,%d0
 bcs.s 2f
 bne.s 1f
 moveq #1,%d4
1: jmp 0x4006eca8
2: jmp 0x4006ed3a
""")
 # FLTR normally suppresses knobs belonging to its combined frequency
 # graph. DAMP owns a separate cell just like ENV. Preserve the stock
 # branch flags for every other ID, including #320.
 hook(0x4006ef14,'bdfc00000140',"""
 cmpa.l #331,%a6
 bne.s 1f
 jmp 0x4006ee52
1: cmpa.l #320,%a6
 jmp 0x4006ef1a
""")
 edit(0x4006eb9e,'bdfc00000141',bytes.fromhex('bdfc0000014c'))
 assert len(data)<0x800
 return addr,bytes(data)
