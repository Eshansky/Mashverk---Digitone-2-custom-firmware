# Param -> slot, record id, native coarse minimum/maximum, OP-4 maximum
TYPE=6
labels='ALGO FDBK FBOP PHAS DTUN FMAM TIME CENV'.split()+[o+k for o in 'ABCD' for k in ('MOD','FRQ','FIN','LEV','DLY','ATK','DEC','END')]
# Use the original slot of each record throughout: parameter locks, frame, and the MOD list.
ids=[238,239,247,246,240,241,242,243,251,250,212,245,248,252,249,253,254,255,256,257,258,259,260,261,262,*range(227,235),208,209,210,211,235,236,237]
assert len(ids)==len(set(ids))==40
slot_order=[32,26,28,29,25,30,31,39, 27,35,36,38,40,41,42,43, 33,44,45,47,48,49,50,51, 37,52,53,54,55,56,57,58, 46,59,60,61,62,63,64,34]
# Slot 34 has only 101 positions. Put a small enumeration here, keeping every ADSR at 128.
slot_order[2],slot_order[-1]=slot_order[-1],slot_order[2]
slot_order[-1],slot_order[0]=slot_order[0],slot_order[-1]
# Use record 207 (MIX) for the full-width release in slot 32.
ids[7]=207
ranges={25:(4,124),26:(0,120),27:(0,1),28:(0,100),29:(0,100),31:(4,124),33:(0,1),34:(0,100),37:(0,3),39:(0,2),46:(0,2)}
tops=[11,127,3,4,127,127,127,2]+[1,127,127,127,127,127,127,127]*4
for j in range(12,40,8):
 slot_order[j:j+4]=[slot_order[j+3],*slot_order[j:j+3]]
assert sorted(slot_order)==list(range(25,65))
params=[(s,ids[s-25],*ranges.get(s,(0,127)),t) for s,t in zip(slot_order,tops)]
def raw(i,v):
 s,r,lo,hi,t=params[i]
 return (lo+round(v*(hi-lo)/t))<<8

# Duplicate FM record IDs for the SYN editor only. MOD enumerates ids above.
extra_ids=[205,206,213,215,217,218,219,220]
extra_slots=[30,31,36,38,40,41,42,43]
extra_labels=['WAV'+op for op in 'ABCD']+['FLT'+op for op in 'ABCD']
assert not set(extra_ids).intersection(ids)
def packed(i,patch):
 s=params[i][0]
 if s not in extra_slots:return raw(i,patch[i])
 k=extra_slots.index(s)
 return raw(i,patch[i]) | (patch[40+k] ^ (64 if k>=4 else 0))

# HW37: display positions -> original logical indices, independent of sound slots.
global_order=[0,2,1,4,3,5,6,7]
global_knobs=[global_order.index(i) for i in range(8)]
