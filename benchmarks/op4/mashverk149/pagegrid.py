from pathlib import Path
import json
exec(Path(__file__).with_name('pages127.py').read_text())
right=[set(map(tuple,x)) for x in json.loads((y/'filter_pixels.json').read_text())]
png('HW131', [p for pair in zip(images,right) for p in pair],2,4)
