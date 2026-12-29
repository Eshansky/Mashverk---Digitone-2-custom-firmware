from pathlib import Path
def txt(n):return Path(n+'.py').read_text()
def save(n,s):Path(n+'.py').write_text(s)
slots='32,35,36,38,40,41,42,43'
save('locks142',txt('locks141').replace('17+t%2','20+t%2').replace('25,64,63',slots).replace('SPECTRAL/CYCLE','STRING/LOGIC').replace('3 controls','8 controls'))
save('kits142',txt('kits141').replace('[17,18,7][i%3]','[20,21][i%2]').replace('25,64,63',slots).replace(' and original ID 7',' on STRING and LOGIC'))
s=txt('route141').replace('25,64,63',slots).replace('18 if k==63 else 17','20+((t//2)%2)').replace('targets[(t//2)%3]','targets[(t//2)%8]').replace('targets[t%3]','targets[t//2]').replace('targets[i%3]','targets[i//2]').replace('SHFT, COMB and SYNC','eight synth slots')
save('route142',s)
s=txt('fresh141').split('for track in (0,6,15):')[0]+'''
 if new in (20,21):
  values=[read(a+20+2*k,2) for k in ('''+slots+''')]
  print('init',values)
  assert values==[n<<8 for n in ([64,52,115,74,95,57,96,105] if new==20 else [64,0,16,0,64,32,16,102])]
for track in (0,6,15):
 for m in (20,21,18,17,21,20):test(track,m)
print('PASS native machine change and init',p.name)
'''
save('fresh142',s)
save('knobs142',txt('snap140').split('for t,j in [(16,0)')[0]+'''
for t in [20,21]:
 snap(t,0,67<<8,-1,64<<8);snap(t,0,67<<8,1,76<<8)
 for d in (1,-1):
  for j in ([1,2,3,7] if t==20 else [7]):snap(t,j,50<<8,d,(100 if d>0 else 0)<<8)
for j in [4,5,6]:
 snap(20,j,17<<8,1,32<<8)
for j in [1,2,3,4,5,6]:
 unit=16 if j in [1,2,6] else 32
 for d in [1,-1]:
  for a in range(0,128,unit):snap(21,j,a<<8,d,min(128-unit,max(0,a+unit*d))<<8)
print('PASS octave snaps, levels, dial stops and all discrete choices')
''')
