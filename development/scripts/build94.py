"""HW94. Apply PERF once to the main bus before its USB and DAC branches."""
from pathlib import Path
from hashlib import sha256
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as dsp
from op4_dsp import build
from build93 import STOCK,GAINS,CODE_SHA,write_new
from verify93 import SHA as BASE_SHA
import live77_dsp as pf, diff54 as df
BASE=Path('../builds/HW93/DN2-HW93-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW94-candidate.syx')
OUT=Path('../benchmarks/op4/hw94')
DEST=Path('../builds/HW94')
def expected(prev):
    """The two jump sites and the old trampoline tail are the only edits."""
    expected=bytearray(prev)
    def replace(at,old,new):
        assert len(old)==len(new) and bs.read_span(prev,at,len(old))==old
        bs.write_span(expected,at,new)
    replace(dsp.sw_to_load(dsp.PVMIX_SITE_SW),df.jump(pf.MAIN),dsp.PVMIX_SITE_STOCK[:6])
    replace(dsp.sw_to_load(pf.OUTPUT_SW),pf.OUTPUT_PROLOGUE,df.jump(pf.MAIN))
    replace(pf.BASE+0x2000+2084-24,dsp.PVMIX_SITE_STOCK+df.jump(dsp.PVMIX_SITE_SW+9),
            bytes(12)+pf.OUTPUT_PROLOGUE+df.jump(pf.OUTPUT_SW+3))
    return bytes(expected)
def make():
    assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==BASE_SHA
    (OUT/'hw41').mkdir(parents=True,exist_ok=True)
    stock=STOCK.read_bytes()
    base=load(BASE.read_bytes()).container
    cf=base.find(3).unpack()
    stream=build(load(stock).container.find(7).unpack(),gain_db=GAINS,out=OUT,shared_main=True)
    assert sha256((OUT/'op4-code.bin').read_bytes()).hexdigest()==CODE_SHA
    (OUT/'op4.bin').write_bytes(stream)
    assert stream==expected(base.find(7).unpack())
    data=assemble(stock,cf,stream)
    packed=load(data).container
    assert packed.find(7).unpack()==stream and packed.find(3).unpack()==cf
    write_new(CANDIDATE,data)
    print(CANDIDATE,len(data),sha256(data).hexdigest())
if __name__=='__main__':make()
