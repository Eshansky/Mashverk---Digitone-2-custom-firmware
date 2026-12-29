"""Run vector 191 from booted ColdFire machine(s). No bypass of the FX writer.
Only external event provided is audio clock. If needed request audio resume through
stock's 40027bdc(0) once. Stop at RTE and verify its exact return frame.
"""
from pathlib import Path
import sys,struct,hashlib,json
import unicorn.m68k_const as K
from unicorn import UC_HOOK_CODE, UcError
from emu import snapshot
from dnfw.firmware.load import load
from dnfw.mods import platform
root=Path(__file__).parent.resolve()
version=sys.argv[1]
snapver=sys.argv[2] if len(sys.argv)>2 else version
stock=version=='stock'
def image(v):
    p=Path(f'../builds/HW{v}/DN2-HW{v}-OS1.11.syx') if v!='stock' else Path('../firmware/Digitone_II_OS1.11.syx')
    if v=='124':p=root/'stage'/p.name
    raw=p.read_bytes()
    if v!='stock':assert hashlib.sha256(raw).hexdigest()==(p.parent/'SHA256SUMS').read_text().split()[0]
    return load(raw).container.find(3).unpack()
def parts(raw):
    main,other=platform.split(raw)
    return {0x40000400:main,**{c.load:c.image for tag,v in other if tag==platform.area.CODE for c in (platform.area.CodeChunk.unpack(v),)}}
def read(pc,n=4):return int.from_bytes(u.mem_read(pc,n),'big')
snapfile=sys.argv[3] if len(sys.argv)>3 else snapver
m,_,saved=snapshot.restore(str(root/(snapfile+'.snap')))
u=m.uc
target=image(version)
if version!=snapver:
    assert {version,snapver}=={'95','95a'}
    old=parts(image(snapver))
    new=parts(target)
    assert set(old)==set(new) and all(len(old[k])==len(new[k]) for k in old)
    edits=[(k+j,x,y)for k in old for j,(x,y)in enumerate(zip(old[k],new[k])) if x!=y]
    assert len(edits)==1
    a,x,y=edits[0]
    assert a==0x4670f2d5 and read(a,1)==x
    print('Paired experiment on identical booted RAM, one byte from release',version,hex(a),hex(x),'->',hex(y))
    u.mem_write(a,bytes([y]))
m.install_isa_patches_scoped(target,0x40000400)
m.install_mmio()
m.install_exceptions()
pc=lambda:u.reg_read(K.UC_M68K_REG_PC)
sp=lambda:u.reg_read(K.UC_M68K_REG_A7)
regs=[getattr(K,'UC_M68K_REG_'+l+str(i)) for l in 'DA' for i in range(8)]
get=lambda:tuple(u.reg_read(k) for k in regs)
orig=pc()
vector=read(0x400002fc)
print('build',version,'snapshot',snapver,'pc',hex(orig),'sp',hex(sp()),'vector 191',hex(vector),'kit',hex(read(0x800052a0)))
assert vector==0x40025e36
RTE=0x40027bc6
expected=None
if not stock:
    env=json.loads((root.parent/('machines123/cf' if version!='94' else '')/'hw41/env.json').read_text())
    expected=env['transport77']
    print('FX target',hex(read(read(0x400275cc)+12)),'expected',hex(expected))
    assert (read(read(0x400275cc)+12)!=expected)==(version=='95')
trace=[]
seen=[]
def hook(uc,a,size,data):
    seen.append(a)
    if a==0x4013783c and trace and trace[-1][0]==hex(a):return
    if len(trace)<30:trace.append((hex(a),hex(sp())))
    if 0x400275ca not in seen:return
    if version=='95' and a==0x46801e5c:
        print('HW95 wrong entry, actual return',hex(read(sp())), 'stack +124',hex(read(sp()+124)),'args',[hex(read(sp()+k)) for k in range(128,156,4)])
    if a==0x46801e5a and version=='95':print('unexpected return',hex(read(sp())))
    if a in (0x4011ea6a,0x00180000,0x00000000):uc.emu_stop()
for a in (expected,vector,0x40026f0a,0x40026f26,0x400274ba,0x400275a2,0x400275ca,0x400275d2,0x400275de,0x4002760a,0x46801e5a,0x46801e5c,0x46801e6c,0x40137726,0x4013783c,0x4011ea6a,0x00180000,0x00000000):
    u.hook_add(UC_HOOK_CODE,hook,begin=a,end=a)
def gate():return [read(a) for a in range(0x4058e544,0x4058e554,4)]
def resume():
    ctx=u.context_save()
    m.ensure(0x46a20000)
    top=0x46a21000
    sentinel=0x46a22000
    u.mem_write(top,struct.pack('>II',sentinel,0))
    u.reg_write(K.UC_M68K_REG_A7,top)
    u.emu_start(0x40027bdc,sentinel,count=1000)
    assert pc()==sentinel
    u.context_restore(ctx)
    print('Invoked stock audio resume(0), gate flags',gate())
def irq(i):
    seen.clear();trace.clear()
    before=get()
    p=pc()
    sr=u.reg_read(K.UC_M68K_REG_SR)
    ctr=read(0x4058e8d4)
    assert m.raise_vector(191,level=5) and pc()==vector
    frame=bytes(u.mem_read(sp(),8))
    assert read(sp()+4)==p
    try:u.emu_start(vector,RTE,count=1500000)
    except UcError as ex:print('STOP',ex)
    if i==0 or pc()!=RTE or (i<3 and 0x400275ca in seen):
        print('irq',i,'trace',trace,'end',hex(pc()),'SP diff vs entry',sp()-before[-1]+8,'new pages',m.fault_report()[:3],flush=True)
    if pc()!=RTE:
        assert version=='95' and 0x400275ca in seen and 0x46801e5c in seen[seen.index(0x400275ca):] and 0x400275d2 not in seen
        print('HW95 failed inside real vector 191 at',hex(pc()),'before normal continuation')
        return 'broken'
    assert get()[:-1]==before[:-1] and sp()==before[-1]-8
    assert bytes(u.mem_read(sp(),8))==frame
    assert read(0x4058e8d4)==(ctr+1)&0xffffffff
    # Stop at the interrupted PC, even if it is inside a translated block.
    h=u.hook_add(UC_HOOK_CODE,lambda uc,a,s,d:uc.emu_stop(),begin=p,end=p)
    try:u.emu_start(RTE,p,count=1)
    finally:u.hook_del(h)
    assert pc()==p and get()==before,(hex(pc()),hex(p),get(),before)
    assert (sr&0xff00)==(u.reg_read(K.UC_M68K_REG_SR)&0xff00)
    if 0x400275ca not in seen:return 'idle'
    assert version!='95'
    path=[0x400274ba,0x400275a2,0x400275ca]+([] if stock else [expected])+[0x400275d2,0x400275de,0x4002760a]
    assert [a for a in seen if a in path]==path,seen
    return 'ok'
print('initial gate flags',gate(),'SR',hex(u.reg_read(K.UC_M68K_REG_SR)),'RAM',snapfile,flush=True)
valid=0
digest=hashlib.sha256()
for i in range(130):
    result=irq(i)
    if result=='broken':break
    if result=='idle':
        assert i==0,(i,gate(),trace)
        resume()
        continue
    valid+=1
    digest.update(u.mem_read(0x80005e60,2688))
    if valid==128:break
print('active IRQs',valid,'frame digest',digest.hexdigest(),'PC',hex(pc()),'SP',hex(sp()),'flags',gate())
if version=='95':assert result=='broken'
else:
    assert valid==128 and pc()==orig
    print('additional fault pages',len(m.fault_report()))
    print('128 active IRQs, full route, unchanged interrupted registers and SP PASS')
