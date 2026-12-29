from gate144 import *
for t in (1,2,6):
 z=scenario('Follower '+str(t),follow=t)
 print(t,'Vs bypass',np.max(np.abs(z[:,2]-a[:,2])),np.max(abs(z[:,2])))
print('gate DSP check completed')
