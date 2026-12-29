"""HW82. Peak per voice from measure82.py on HW81, plus 25% rounded up.
Shared by the kit selector and the fixed SHARC slot accounting only.
"""
peaks={
    5: 7023,  # PERC
    6: 21504,  # OP-4
    7: 17589,  # WAVE
    8: 8162,  # CHIP
    9: 11471,  # CZ PHASE
    10: 6462,  # WEST
    11: 6846,  # SNARE
    12: 7160,  # METAL
    13: 5252,  # EP-73
    14: 9817,
    15: 8500,  # KICK
}
weights={k:(5*v+3)//4 for k,v in peaks.items()}
def configure(path):
 text=path.read_text()
 assert '#define GR_LIMIT 320000u' in text
 head,tail=text.split('gr_weight[GR_TYPES] = {')
 values=[int(x) for x in tail.split('}')[0].split(',')]
 assert values[5:11]==[45035,37830,54674,28913,29376,11278]
 for k,v in weights.items():values[k]=v
 values=values[:16]+[15000,17500]
 head=head.replace("GR_TYPES 21","GR_TYPES 18")
 path.write_text(head+'gr_weight[GR_TYPES] = {'+', '.join(map(str,values))+'};\n')
