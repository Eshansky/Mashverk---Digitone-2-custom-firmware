from pathlib import Path
exec(Path(__file__).with_name('proof119.py').read_text().split('aa=[')[0])
vec={1:86,2:40,3:105,4:12,5:49,6:84,7:127,8:32,9:64,10:82,11:95,12:102,13:127,14:60,15:86}
spec={1:49,2:101,3:86,4:86,5:93,6:98,8:121,9:68,10:114,11:102,12:76,13:54,14:63,15:28}
inserts=[set(map(tuple,v)) for v in json.loads((y/'insert119.json').read_text())]
frames=[paint(t,p,s)for t,s in [(16,vec),(17,spec)] for p in (0,1)]+inserts
png('HW121',frames,2,4)
print('6 examples PASS')
