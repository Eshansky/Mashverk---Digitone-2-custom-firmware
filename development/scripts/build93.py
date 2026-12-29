"""Rebuild HW93 with the six fixed output trims from the ATLAS trial."""
from hashlib import sha256
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
from op4_dsp import build
from verify92 import SHA as BASE_SHA

BASE = Path('../builds/HW92/DN2-HW92-OS1.11.syx')
STOCK = Path('../firmware/Digitone_II_OS1.11.syx')
OUT = Path('../benchmarks/op4/hw93')
CANDIDATE = Path('../builds/OP4-HW93-candidate.syx')
DEST = Path('../builds/HW93')
GAINS = {'OP-4':6, 'CHIP':6, 'WEST':3, 'CZ PHASE':3, 'WAVE':2, 'EP-73':2}
SECTION_SHA = '419d1f207a2fb4bbdceb2bf2988068007ce7d7c1090664cb9bfa48b89c28eb6f'
CODE_SHA = 'e1a83343fd7e30988f5fbe07f36589ec2d8482d57607a3cd4101b96b9655fc68'

def write_new(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise FileExistsError(path)
    else:
        with path.open('xb') as f:
            f.write(data)

def make():
    assert __debug__ and sha256(BASE.read_bytes()).hexdigest() == BASE_SHA
    (OUT/'hw41').mkdir(parents=True,exist_ok=True)
    stock=STOCK.read_bytes()
    cf=load(BASE.read_bytes()).container.find(3).unpack()
    stream=build(load(stock).container.find(7).unpack(),gain_db=GAINS,out=OUT)
    assert sha256(stream).hexdigest()==SECTION_SHA
    assert sha256((OUT/'op4-code.bin').read_bytes()).hexdigest()==CODE_SHA
    (OUT/'op4.bin').write_bytes(stream)
    data=assemble(stock,cf,stream)
    packed=load(data).container
    assert packed.find(7).unpack()==stream and packed.find(3).unpack()==cf
    write_new(CANDIDATE,data)
    print(CANDIDATE,len(data),sha256(data).hexdigest())
if __name__=='__main__':
    make()
