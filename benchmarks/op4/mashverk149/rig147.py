"""ColdFire tests. From the firmware image through the original SysEx router.
Only the USB sender, unsupported stock command dispatch and eMMC I/O are stubbed.
No physical USB or block device is opened.
"""
import json,hashlib,struct,zlib
from pathlib import Path
import unicorn as uc
import unicorn.m68k_const as K
from identity import HDR, packet, decode87
from release107 import TEST, CANDIDATE,load
from dnfw.mods import platform
ROOT=TEST
LAB=ROOT.parent/'twin-lab'
BANK=0x47080000
CAP=12<<20
SENT=0x46aa0000
MSG=0x46a10000
STACK=0x46a40000
ROUTER=0x4012166e
SEND=0x401233f2
LEGACY=0x40126a0c
READ=0x4012c59a
FORBIDDEN=[0x4012c780,0x4012c4b2,0x4012c360]
def be(*a):return struct.pack('>'+'I'*len(a),*a)
def val(b):return int.from_bytes(b[:4],'big')
def orig():
    b=(LAB/'simulated-drive/01.smp').read_bytes()
    assert b[:4]==b'TWN1' and zlib.crc32(b[8:])==val(b[4:]) and b[8:13]==b'bass\0'
    return b[72:]
def block(h,x,off=0):
    return be(h,len(x),off,zlib.crc32(x,0xffffffff))+x
class Rig:
    def __init__(self,snap=None,drivers=False):
        self.symbols=json.loads((ROOT/'symbols.json').read_text())
        raw=CANDIDATE.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==(CANDIDATE.parent/'SHA256SUMS').read_text().split()[0]
        cf=load(raw).container.find(3).unpack()
        if snap:
            from emu import snapshot
            self.machine,_,_=snapshot.restore(str(snap))
            self.u=u=self.machine.uc
            # The emulator lazily supplies zero pages on *CPU* faults. Map
            # untouched pool pages for host-side mem_write of guard bytes.
            for addr in range(0x47000000,0x47d00000,0x100000):
                if not any(a<=addr<=b for a,b,_ in u.mem_regions()):
                    u.mem_map(addr,0x100000)
            self.machine.install_isa_patches_scoped(cf,0x40000400)
            assert bytes(u.mem_read(0x4012095c,4))==be(self.symbols['twin_entry'])
        else:
            self.u=u=uc.Uc(uc.UC_ARCH_M68K,uc.UC_MODE_BIG_ENDIAN)
            u.ctl_set_cpu_model(K.UC_CPU_M68K_CFV4E)
            u.mem_map(0x40000000,0x8000000)
            main,parts=platform.split(cf)
            u.mem_write(0x40000400,main)
            for tag,v in parts:
                if tag==b"ANIZ":continue
                assert tag==platform.area.CODE
                c=platform.area.CodeChunk.unpack(v)
                u.mem_write(c.load,c.image)
        self.seq=0
        self.sent=[];self.fwd=[];self.disk=[]
        self.mode='mixed'
        self.mem=lambda a,n:bytes(u.mem_read(a,n))
        self.rd=lambda a:val(self.mem(a,4))
        self.wr=lambda a,v:u.mem_write(a,be(v))
        self.wr(0x4461b68c,1);self.wr(0x4461b6b0,48340992)
        self.guard=[BANK-16,BANK+CAP,0x46860000-16,self.symbols['_end']]
        for a in self.guard:u.mem_write(a,b'GUARD '*2+b'RAM!')
        self.bss=self.symbols['bank']
        assert not any(self.mem(self.bss,64*76+44))
        for a in ([LEGACY,*FORBIDDEN] if drivers else [SEND,READ,LEGACY,*FORBIDDEN]):
            u.mem_write(a,b'\x4e\x75')
            u.hook_add(uc.UC_HOOK_CODE,self.device,begin=a,end=a)
    def device(self,u,a,*_):
        sp=u.reg_read(K.UC_M68K_REG_A7)
        arg=lambda k:self.rd(sp+4*k)
        if a==SEND:
            assert arg(1)==self.symbols['wire'] and 7<=arg(2)<=37500 and arg(3)==0 and arg(4)==2
            self.sent.append(self.mem(arg(1),arg(2)))
            u.reg_write(K.UC_M68K_REG_D0,1)
        elif a==LEGACY:
            self.fwd.append((self.mem(arg(1),arg(2)),arg(3)))
        elif a==READ:
            s,n,d=arg(1),arg(2),arg(3)
            assert 0x5d8000<=s<=0x600000-128 and not s%128 and n==65536 and d==self.symbols['scratch']
            self.disk.append(s)
            if self.mode=='error':
                u.reg_write(K.UC_M68K_REG_D0,0xffffffff)
                return
            content=bytes(n)
            if self.mode=='mixed':content=bytes(512*125)+b'\xff'*512+b'legacy'.ljust(512,b'\0')+b'X'*512
            elif self.mode=='sentinel' and s==0x5dc000:content=bytes(n-1)+b'!'
            u.mem_write(d,content)
            u.reg_write(K.UC_M68K_REG_D0,0)
        else:raise RuntimeError('Unexpected storage call')
    def route(self,wire,port=2):
        assert 7<=len(wire)<=65536
        u=self.u
        before=len(self.sent);fw=len(self.fwd)
        u.mem_write(MSG,wire)
        u.mem_write(STACK,be(SENT,MSG,len(wire),port))
        u.reg_write(K.UC_M68K_REG_SR,0x2000)
        u.reg_write(K.UC_M68K_REG_A7,STACK)
        try:u.emu_start(ROUTER,SENT,count=100000000)
        except Exception:
            print('PC',hex(u.reg_read(K.UC_M68K_REG_PC)),wire[:26].hex());raise
        assert u.reg_read(K.UC_M68K_REG_PC)==SENT and u.reg_read(K.UC_M68K_REG_A7)==STACK+4,(hex(u.reg_read(K.UC_M68K_REG_PC)),hex(u.reg_read(K.UC_M68K_REG_A7)))
        assert self.mem(MSG,len(wire))==wire
        for a in self.guard:assert self.mem(a,16)==b'GUARD '*2+b'RAM!'
        if len(self.fwd)!=fw:
            assert len(self.sent)==before and self.fwd[-1]==(wire[6:-1],port)
            return None
        if len(self.sent)==before:return b''
        assert len(self.sent)==before+1
        return self.sent[-1]
    def ask(self,op,data=b'',port=2):
        self.seq+=1
        s=struct.pack('>H',self.seq%65536)
        w=self.route(packet(s+b'\0\0'+bytes([op])+data),port)
        if w is None:return None
        if not w:return 'ignored'
        assert w[:6]==HDR and w[-1]==247
        x=decode87(w[6:-1])
        assert x[2:5]==s+bytes([op|128]),(op,x[:5])
        assert w==packet(x)
        return x[5:]
if __name__=='__main__':
    g=Rig()
    print('Ping',g.ask(1))
    print('Space',g.ask(5,b'\1'))
    print('File',g.ask(0x40,be(len(orig()))+b'/bass\0'))
    print('Block',g.ask(0x46,block(1,orig()[:32768])))
