"""Check the two active DDR tables before playing either cold boot."""
from timed117 import *
import candidate117 as hw117
import candidate118 as hw118
from dnfw.waverider import dsp as dspmod
from dnfw.perc import costs as costsmod
from pathlib import Path
p=Path(__file__).resolve().parent
rawaddr=dspmod.WORST_DDR+costsmod.MNM_BASE*4
class Run(Run):
 def __init__(self,fw=hw117):
  super().__init__(fw)
  assert fw in (hw117,hw118)
  self.raw=(12000,14000) if fw==hw117 else (6815,5878)
  assert tuple(self.r(rawaddr+4*k) for k in (16,17))==self.raw
 def peaks(self,n):
  return [self.r(PP.MNM_SCRATCH+PP.GPEAKS_OFF+4*i) for i in range(n)]
 def costs(self,n):
  return [self.r(G.COST_PERC+4*i) for i in range(n)]
