"""Identify first occurrence of invalid words in the Python timing snapshot and compare a filter-control variant."""
from pathlib import Path
original=Path(__file__).with_name('digikit114.py').read_text()
instrument='''
import sys as _sys
def trace():
 conc=_sys.modules['sharc_core.memory']._concrete_address
 orig=fx._dm_write
 known=set()
 def stamp(state,address,size,value):
  a=conc(address)
  if a is not None and 0x2e3c00<=a<0x2e3c80 and size==4:
   k=getattr(value,'value',0) & 0xffffffff
   pc=state.pc_sw
   sig=(pc,k==0xffffffff)
   if sig not in known:
    known.add(sig)
    print("write at",hex(pc),hex(a),hex(k),flush=True)
  return orig(state,address,size,value)
 for mod in list(_sys.modules.values()):
  if getattr(mod,'_dm_write',None) is orig:setattr(mod,'_dm_write',stamp)
trace()
'''
original=original.replace('  exec(s)\n elif suite', '''  s=s.replace('counts,undo=m._count_memory()',instrument+'\\ncounts,undo=m._count_memory()').replace("if case in ('set','setFX'):f.header(FR.FILTER,t,t%8)","if case in ('set','setFX'):f.header(FR.FILTER,t,t%8 if case=='set' or t!=2 else 0)")
  exec(s)
 elif suite''')
exec(original)
