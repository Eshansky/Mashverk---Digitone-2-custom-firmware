from unicorn import Uc,UC_ARCH_M68K,UC_MODE_BIG_ENDIAN
from unicorn.m68k_const import *
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.mods import platform
from op4_layout import params,ids,extra_ids,extra_slots
import struct
u=Uc(UC_ARCH_M68K,UC_MODE_BIG_ENDIAN)
u.ctl_set_cpu_model(UC_CPU_M68K_CFV4E)
fw=load(Path('../builds/OP4-HW74-candidate.syx').read_bytes())
main,chunks=platform.split(fw.container.find(3).unpack())
u.mem_map(0x40000000,0x8000000)
u.mem_map(0x80000000,0x100000)
u.mem_write(0x40000400,main)
for tag,v in chunks:
 if tag==platform.area.CODE:
  c=platform.area.CodeChunk.unpack(v)
  u.mem_write(c.load,c.image)
def put(a,*xs):u.mem_write(a,struct.pack('>'+len(xs)*'I',*xs))
def rd(a):return int.from_bytes(u.mem_read(a,4),'big')
sp=0x800eff00
kit=0x80010000
put(0x800052a0,kit)
u.mem_write(kit+52+222,b'\x06')
def call(addr,*xs):
 put(sp,0x80001000,*xs)
 u.reg_write(UC_M68K_REG_A7,sp)
 try:u.emu_start(addr,0x80001000,count=3000000)
 except Exception:print(hex(u.reg_read(UC_M68K_REG_PC)));raise
 assert u.reg_read(UC_M68K_REG_PC)==0x80001000,hex(u.reg_read(UC_M68K_REG_PC))
 return u.reg_read(UC_M68K_REG_D0)
import json
env=json.loads(Path('../benchmarks/op4/hw41/env.json').read_text())
call(env['lfo4_init'])
