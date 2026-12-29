def anchor(x,sign,grid):
 return next((v for v in grid[::sign] if (v-x)*sign>0),x)
def expected(t,j,x,sign,fallback):
 if j in {5:[15],11:[15],12:[15],13:[15],14:[7,11],10:[7,15],9:[10,11]}[t]:
  return 100 if sign>0 else 0
 if j in {10:[2,4,9,23,26,31],13:[8],14:[14]}.get(t,[]):
  return anchor(x,sign,[1,64,127])
 if t==10 and j==8:return anchor(x,sign,list(range(3,128,4)))
 if t==9:
  if j in [4,5]:return anchor(x,sign,range(0,49 if j==4 else 73,12))
  if j==6:return anchor(x,sign,[0,60,120])
 if t==14 and j==1:return 127 if sign>0 else 0
 if j in {5:[5,6,7,8,10,11,13,14],11:[5,6,7,8,10,11,13,14],12:[5,6,7,8,10,11,12,13,14],10:[3,5,6,12,13,14,24,25,28],9:[7,8,9],13:[2,3,4,5,7,9,10,11,12,13,14],14:[9,12]}[t]:
  return anchor(x,sign,[0,32,64,96,127])
 return fallback
