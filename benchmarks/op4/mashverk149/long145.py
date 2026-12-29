from groups145 import *
p,a,*_=run('ref',B=980)
q,b,*_=run('delay',B=980,extra=[(86,98)])
assert np.array_equal(q,p) and np.max(abs(a-b))>1e-7
print('delay response verified',np.max(abs(a-b)),np.where(np.max(abs(a-b),axis=1)>1e-7)[0][0])
