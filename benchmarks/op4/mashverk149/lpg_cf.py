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
 data=bytearray(struct.pack('>11I',0,1,4,3,5,2,6,7,8,9,10))
 edit(0x4004db0c,'48780018',bytes.fromhex('4878002c'))
 edit(0x4004db32,'41e80018',bytes.fromhex('41e8002c'))
 ptr(0x4004db2e,0x401ddd58,addr+44)
 ptr(0x4004db38,0x401ddd40,addr)
 table=addr+44
 i=0x401f77ac-0x40000400
 data.extend(main[i:i+72])
 names=[b'LPG',b'PAR EQ',b'FORMANT',b'DUAL PEAK',b'ACID LP']
 labels=bytearray()
 for n in names:
  nptr=table+11*12+len(labels)
  data.extend(struct.pack('>3I',nptr,nptr,0))
  labels.extend(n+bytes(1))
 data.extend(labels);data.extend(bytes((-len(data))%4))
 for a in (0x400dc3a4,0x400dc3ca):edit(a,'7205',bytes.fromhex('720a'))
 ptr(0x400dc3b6,0x401f77ac,table)
 ptr(0x400dc3de,0x401f77b0,table+4)
 edit(0x400dd2bc,'143c0007',bytes.fromhex('143c000c'))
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
 newdesc=[]
 for k,n in enumerate([b'Formant',b'Dual Peak',b'Acid LP']):
  data.extend(struct.pack('>III',len(n),len(n),0xffffffff))
  title=addr+len(data)
  data.extend(n+bytes(1));data.extend(bytes((-len(data))%4))
  newdesc.append(addr+len(data))
  base=393+3*k
  data.extend(struct.pack('>11I',title,title,45,46,47,48,base,base+1,base+2,49,10))
 fltmap=addr+len(data)
 for k in range(3):data.extend(struct.pack('>3I',394+3*k,393+3*k,395+3*k))
 ids=addr+len(data)
 data.extend(struct.pack('>9I',345,347,344,341,44,346,342,348,343))
 hook(0x400dc03a,'b28865202208',f"""
 cmpa.l #65,%a0
 bne.s other140
 cmpi.l #4,%d0
 beq.s other140
 move.l #410,%d0
 jmp 0x400dc0ac
other140:
 cmpa.l #8,%a1
 bcs.s older
 cmpa.l #10,%a1
 bhi.s older
 move.l %a0,%d2
 subi.l #66,%d2
 cmpi.l #2,%d2
 bhi.s older
 move.l %a1,%d0
 subq.l #8,%d0
 mulu.w #3,%d0
 add.l %d0,%d2
 movea.l #{fltmap:#x},%a1
 move.l %a1@(0,%d2:l:4),%d0
 jmp 0x400dc0ac
older: cmpa.l #7,%a1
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
 cmpi.l #8,%d0
 bne.s 3f
 move.l #{newdesc[0]:#x},%d0
 rts
3: cmpi.l #9,%d0
 bne.s 4f
 move.l #{newdesc[1]:#x},%d0
 rts
4: cmpi.l #10,%d0
 bne.s 5f
 move.l #{newdesc[2]:#x},%d0
 rts
5: cmpi.l #7,%d0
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
