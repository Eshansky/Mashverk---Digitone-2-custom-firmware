"""Control All uses the destination track's real machine and the source page/knob.
Ordinary SYN drawing receives a canonical WaveTone type, so the active-track
fallback remains necessary there. Only redirect the group resolver's two calls.
"""
from dnfw.patch.assemble import assemble
import struct
# type 5..14 in kit order, linked from the same pages as the panel
panels=('dr0_desc','op_desc','wave_desc','chip_desc','cz_desc','west_desc',
        'dr1_desc','dr2_desc','dr3_desc','dr4_desc','tw_desc','vec_desc','spec_desc','cy_desc','bus_desc','string_desc','logic_desc')
counts=(2,6,1,4,5,4,2,2,2,2,2,2,3,3,1,1,1)

def install(main,chunk,b):
 addr,original=chunk
 data=bytearray(original)
 def redirect(site,old,asm):
  off=site-0x40000400
  assert main[off:off+6]==struct.pack('>HI',0x4eb9,old),hex(site)
  start=addr+len(data)
  assert start%2==0
  main[off:off+6]=struct.pack('>HI',0x4eb9,start)
  data.extend(assemble('.text\n'+asm,base=start))
 # 0x4003134e returns the actual type, even for an inactive track.
 # Use the original stock reader from just after its active-track shim.
 assert main[0xc24ee-1024:0xc24f2-1024]==bytes.fromhex('2f027404')
 assert main[0xc24fa-1024:0xc2504-1024]==bytes.fromhex('b48165204a806d1ce989')
 rows=[]
 for label,n in zip(panels,counts):
  ptr=b['layout'][label]
  for page in range(n):
   off=ptr-b['chunk']['load']+page*44
   assert struct.unpack_from('>I',b['chunk']['code'],off+40)==(10,)
  rows.append(f' .long {ptr:#x},{n}')
 redirect(0x40064ece,0x400c24ee,"""
 move.l %sp@(4),%d1
 move.l %sp@(8),%d0
 cmpi.l #4,%d1
 bhi.s custom
 move.l %d2,%sp@-
 moveq #4,%d2
 jmp 0x400c24fa
custom:
 subq.l #5,%d1
 cmpi.l #16,%d1
 bhi.s missing
 lsl.l #3,%d1
 lea pages,%a0
 adda.l %d1,%a0
 cmp.l %a0@(4),%d0
 bcc.s missing
 moveq #44,%d1
 mulu.w %d1,%d0
 add.l %a0@,%d0
 rts
missing:
 move.l #0x42432bd4,%d0
 rts
 .align 2
pages:
"""+'\n'.join(rows))
 # ATK..REL/ENV are normally shared, but PAR EQ uses those slots for
 # different knobs. Send both directions through the stock FLTR1 lookup.
 # FLTR2 and all non-filter pages retain their original routing.
 redirect(0x40064f14,0x400dbeb6,"""
 move.l %sp@(4),%d0
 subi.l #45,%d0
 cmpi.l #4,%d0
 bls.s byposition
 subi.l #296,%d0
 cmpi.l #7,%d0
 bls.s byposition
 subi.l #52,%d0
 cmpi.l #8,%d0
 bls.s byposition
 jmp 0x400dbeb6
byposition:
 moveq #1,%d0
 rts
""")
 assert addr==0x4670f000 and len(data)<=0x800
 print('Control All tables and code',len(data)-len(original))
 return addr,bytes(data)
