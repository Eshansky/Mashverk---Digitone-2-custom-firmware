import west_layout as w
# Keep the first eight physical records assigned to the same functions as HW130.
order=[0,7,2,1,8,9,10,11,12,13,14,15,16,17,18,19,20,4,5,21,3,6,22,23]
ids=[w.ids[j] for j in order]
slots=[w.slots[j] for j in order]
# A fresh lane for SYNC. Never read the old octave setting as a switch.
ids[18],slots[18]=236,63
screen=ids.copy()

assert slots[18]==63 and ids[18]==236
initial=[64,104,0,0,64,64,64,6,64,0,0,0,64,64,64,6,64,0,0,0,64,0,64,0]
assert len(set(ids))==len(set(slots))==len(initial)==24
grid=['1/64','1/32','1/16T','1/16','1/8T','1/8','1/4T','1/8.','1/4','1/4.','1/2','1/2.','1','2','4','8']
beats=[1/16,1/8,1/6,1/4,1/3,1/2,2/3,.75,1,1.5,2,3,4,8,16,32]
def duration(i):return round(10*800**(i/127))
