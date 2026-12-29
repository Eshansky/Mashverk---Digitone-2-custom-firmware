"""Restrict the custom build to TRX. Keep HW14 TYPE ranges for sounds and locks."""
def configure():
 from dnfw.md import machines as mm,voice as v,rom
 from dnfw.perc import machines as pm
 mm.MACHINES=tuple(m for m in mm.MACHINES if m.NAME.startswith('TRX-'))
 mm.NAMES=pm.NAMES=tuple(m.NAME for m in mm.MACHINES)
 assert mm.NAMES==mm.ORDER[:14] and len(mm.ORDER)==34
 pm.N=v.N=len(mm.NAMES)
 pm.TYPE_SCALE=len(mm.ORDER)
 v.INIT_FIRST=[k for k,m in enumerate(mm.MACHINES) if getattr(m,'INIT_FIRST',False)]
 v.ALL=mm.MACHINES;v.N_ALL=v.N;v.DELAY_ALSO=[]
 v._DLY=[]
 rom.DSP_TABLES={k:t for k,t in rom.DSP_TABLES.items() if k not in rom._PI_TABLES}
 rom.HOST_TABLES={k:t for k,t in rom.HOST_TABLES.items() if k in ('P','D','Q','R')}
