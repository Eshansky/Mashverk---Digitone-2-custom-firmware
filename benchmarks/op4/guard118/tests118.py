from pathlib import Path
p=Path(__file__).resolve().parent
n=p.parent/'weights117'
for label in ('poly','chords','sustain','mix','boundary','longmix'):
 src=(n/(label+'117.py')).read_text().replace('from timed117 import','from timed118 import').replace('candidate117 as fw','candidate118 as fw').replace("'HW117'","'HW118'").replace('Run(hw116)','Run(hw117)')
 if label=='poly':
  src=src.replace('G.PERIOD,G.COST_PERC,G.MARK0','G.PERIOD,G.MARK0').replace('(a,build.prev)','(a,weights)').replace("  if case!='swap':","""  if j==0:
   for engine in (a,b):
    initial=[engine.raw[(ty if k!=18 else ty[i])-16] for i in range(n)]
    assert engine.peaks(n)==initial,(engine.peaks(n),initial)
    assert engine.costs(n)==[v//2 for v in initial]
  if case!='swap':""")
 (p/(label+'118.py')).write_text(src)
