"""Run cf95.py first. Apply only the WaveTone entry point and the ANLG kernel to HW94 DSP."""
from pathlib import Path
from hashlib import sha256
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
from anlg95 import OUT,patch,kernel
from build94 import STOCK
from verify94 import SHA as BASE_SHA
BASE=Path('../builds/HW94/DN2-HW94-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW95-candidate.syx')
DEST=Path('../builds/HW95')
def build():
 assert sha256(BASE.read_bytes()).hexdigest()==BASE_SHA
 old=load(BASE.read_bytes()).container.find(7).unpack()
 new=patch(old)
 cf=(OUT/'cf.bin').read_bytes()
 src,obj=kernel()
 (OUT/'anlg.asm').write_text(src)
 (OUT/'op4.bin').write_bytes(new)
 data=assemble(STOCK.read_bytes(),cf,new)
 packed=load(data).container
 assert packed.find(7).unpack()==new and packed.find(3).unpack()==cf
 CANDIDATE.write_bytes(data)
 print('DSP',len(new),'ANLG',len(obj)+12,'CF',len(cf))
 print(CANDIDATE,len(data),sha256(data).hexdigest())
if __name__=='__main__':raise SystemExit('HW95 withdrawn. Run cf95.py and build95a.py.')
