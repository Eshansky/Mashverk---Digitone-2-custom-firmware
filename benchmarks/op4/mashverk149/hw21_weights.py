from settings135 import peak135 as peaks
weights={k:(5*v+3)//4 for k,v in peaks.items()}
def configure(path):
 text=path.read_text()
 assert '#define GR_LIMIT 320000u' in text
 head,tail=text.split('gr_weight[GR_TYPES] = {')
 values=[int(x) for x in tail.split('}')[0].split(',')]
 assert values[5:11]==[45035,37830,54674,28913,29376,11278]
 for k,v in weights.items():
  if k<16:values[k]=v
 from settings135 import fixed135
 values=values[:16]+[fixed135[i] for i in range(16,22)]
 head=head.replace("GR_TYPES 21","GR_TYPES 22")
 path.write_text(head+'gr_weight[GR_TYPES] = {'+', '.join(map(str,values))+'};\n')
