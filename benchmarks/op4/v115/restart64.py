from pathlib import Path
import runpy,sys
x=Path(__file__).with_name("restart.py")
sys.argv=[str(x),"64"]
runpy.run_path(str(x),run_name='__main__')
