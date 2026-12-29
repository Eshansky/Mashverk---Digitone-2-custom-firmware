from windows import bs,D
def compact(x):
 changes=0; out=bytearray()
 for h in bs.walk(x).blocks:
  if h.target==0x200d2000:
   assert h.count==4352 and not h.flags and not h.argument
   dat=x[h.payload_at:h.end]
   assert dat[:6]!=bytes(6) and dat[6:2304]==bytes(2298)
   out+=bs.block(h.target,dat[:32])
   out+=bs.block(h.target+32,flags=bs.FLAG_FILL,count=2272)
   out+=bs.block(h.target+2304,dat[2304:])
   changes+=1
  else:out+=x[h.offset:h.end]
 assert changes==1
 ret=D._finish(out)
 for h in bs.walk(ret).blocks:
  if 0x200d1400<=h.target<0x200d4000:assert not (h.target|h.count)&31
 assert bs.walk(x).entry_point==bs.walk(ret).entry_point
 assert bs.load_regions(x)==bs.load_regions(ret)
 assert len(x)-len(ret)==2240
 print('Unchanged whole map:',len(x),'->',len(ret),len(bs.walk(ret).blocks),'blocks, saved',len(x)-len(ret),'PASS')
 return ret
