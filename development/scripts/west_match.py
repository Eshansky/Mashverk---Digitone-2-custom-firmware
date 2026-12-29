from west_test import *
from west_demo import render
v=sc.defaults
x=audio(v,16)
y=list(render(v,60,16))
print('first',x[:4],y[:4])
print('max error',max(abs(i-j) for i,j in zip(x,y)))
assert max(abs(i-j) for i,j in zip(x,y))<.003
