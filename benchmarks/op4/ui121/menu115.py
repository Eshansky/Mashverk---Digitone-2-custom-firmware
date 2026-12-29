from lab97 import *
exec((y/'scan115.py').read_text().split('counts=Counter()')[0])
exec((y.parent/'insert-lab/heap_model.py').read_text().replace('from lab import *',''))
tram=0x80065000;out=tram+1024
u.mem_write(tram,bytes.fromhex("206f00042f2f000c2f2f000c4eb94003951e508f4e75"))
u.mem_write(snd+222,bytes([int(sys.argv[1]),0]))
call(sy['wr_names'])
# Model ColdFire FF1 (unsupported by this isolated Unicorn CPU).
assert bytes(u.mem_read(0x400396f4,2))==bytes.fromhex('04c0')
def ff1(uc,pc,size,_):uc.reg_write(UC_M68K_REG_D0,32-uc.reg_read(UC_M68K_REG_D0).bit_length())
u.mem_write(0x400396f4,bytes.fromhex('4e71'))
u.hook_add(UC_HOOK_CODE,ff1,begin=0x400396f4,end=0x400396f4)
steps=0
for mode in (4,5,2,0,1,3):
 call(env['select97'],snd,0,mode)
 for mask in pages:
  cursor=heap_start;freed.clear()
  raw=([101,102,103,105,108] if mask!=0x200 else [])+[[109,110,111,112,113,116],[117,119],list(range(120,128)),[120,121,122,123,126,127],list(range(120,128)),[]][mode]
  call(tram,out,ps,mask)
  v=rd(out)
  ids=[rd(i) for i in range(rd(v),rd(v+4),4)]
  slots=[slot(i) for i in ids]
  print(mode,hex(mask),len(ids),len(set(slots)),[a for a in slots if a>100])
  assert sorted(a for a in slots if a>100)==raw
  assert len(slots)==len(set(slots))
  for j,s in enumerate(slots):
   if s<101 and all(a<101 for a in slots[max(0,j-1):j+2]):continue
   for step in (-1,1):
    cursor=heap_start;freed.clear()
    b=call(0x400399e0,ps,s<<8,(step<<8)&0xffffffff,mask)>>8
    expected=slots[max(0,min(j+step,len(ids)-1))]
    assert b==expected,(s,step,b,expected)
    steps+=1
print(steps,'native encoder steps on all added destinations including edges of lists PASS')
