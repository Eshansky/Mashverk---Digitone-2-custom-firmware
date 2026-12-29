from pathlib import Path
import sys,types,runpy
cf=types.ModuleType("op4_coldfire")
exec(Path('scripts/op4_coldfire.py').read_text().replace("HW74","HW80"),cf.__dict__)
sys.modules["op4_coldfire"]=cf
assert cf.fw.container.find(7).unpack()==Path("../benchmarks/op4/op4.bin").read_bytes()
runpy.run_path("scripts/"+sys.argv[1]+".py",run_name="__main__")

