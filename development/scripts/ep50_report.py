from pathlib import Path
from collections import Counter
import sys
a=Counter();p=Counter();u=Counter();w=set();r=set()
for l in Path(sys.argv[1]).read_text().splitlines():
 s,k,x,n=l.split();x=int(x,16);n=int(n)
 a[s,k]+=n;p[s,hex(x&~4095),k]+=n;u[s,x]+=n
 (r if k=='rd' else w).add(x)
print(a,sum(a.values()),len(r),len(w),len(r-w))
print(p.most_common(12))
print([(s,hex(x),n) for (s,x),n in u.most_common(6)])
