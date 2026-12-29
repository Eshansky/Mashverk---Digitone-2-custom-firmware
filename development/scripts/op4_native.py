from pathlib import Path
import tempfile,subprocess,shlex
import sharc_waverider_m3 as m3
import sharc_resolve_jumps as resolve
from dnfw.waverider import dsp
def assemble(text,sw=dsp.PERC_SW):
    m3.m1.SELAS='selas'
    m3.m1._wsl_path=lambda p:shlex.quote(str(p.resolve()))
    m3.m1._wsl=lambda command,work:subprocess.run(shlex.split(command),cwd=work,capture_output=True,text=True)
    with tempfile.TemporaryDirectory() as tmp:
        src,be,offs=resolve.resolve(text,sw,Path(tmp))
    return src,dsp.sharc_object.load_bytes(be),offs
if __name__=='__main__':
    text=Path('csrc/waverider/sharc/perc.asm').read_text()
    old=dsp.objects()['perc'];_,obj,_=assemble(text)
    print(len(old),len(obj),obj==old)
    assert obj==old
