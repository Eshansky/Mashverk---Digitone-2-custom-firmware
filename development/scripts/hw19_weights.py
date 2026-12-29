"""One fixed weight per type in MACHINE SEL. Peaks from HW18-weights.csv with 25% headroom."""
peaks={5:40013,6:19078,7:19085,8:8423,9:13106,10:11640}
weights={k:(5*v+3)//4 for k,v in peaks.items()}
def configure(path):
 text=path.read_text()
 assert '#define GR_LIMIT 320000u' in text
 head,tail=text.split('gr_weight[GR_TYPES] = {')
 values=[int(x) for x in tail.split('}')[0].split(',')]
 assert values[5:11]==[45035,37830,54674,28913,29376,11278]
 for k,v in weights.items():values[k]=v
 path.write_text(head+'gr_weight[GR_TYPES] = {'+', '.join(map(str,values))+'};\n')
