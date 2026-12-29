from pathlib import Path
from op4_layout import global_order
from drum_layout import models
folder=Path('../builds/HW63')
rows=(folder/'checks/names.tsv').read_text().splitlines()
labels={}
for line in rows:
 t,j,s,l=line.split('\t')
 labels.setdefault((int(t),int(j)),[]).append((s,l))
guide=['# HW63 · Названия параметров','Полные названия для верхней строки и короткие подписи MOD. Для OP-4 на шестой странице указаны коды параметров. На эту страницу по-прежнему нельзя назначать LFO.','','[Вернуться к HW62](../HW62/DN2-HW62-OS1.11.syx)','']
for t,name in [(14,'KICK'),(5,'PERC'),(11,'SNARE'),(12,'METAL'),(6,'OP-4'),(7,'WAVE'),(8,'CHIP'),(9,'CZ PHASE'),(10,'WEST'),(13,'EP-73')]:
 guide+=['## '+name,'','| SYN | Ручка | TYPE | Код | Верхняя строка |','|---|---|---|---|---|']
 for i in range(sum(t==a for a,_ in labels)):
  j=global_order[i] if t==6 and i<8 else i
  variants=labels[t,j]
  for k,(short,long) in enumerate(variants):
   mode=(models[0][k+1] if t==5 else models[t-10][k]) if len(variants)>1 else ''
   guide.append(f'| {i//8+1} | {"ABCDEFGH"[i%8]} | {mode} | {short} | {long} |')
 guide+=['']
(folder/'PARAMETERS.md').write_text('\n'.join(guide))
