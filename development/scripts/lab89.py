from pathlib import Path
src=Path('scripts/live81_check.py').read_text().replace("load(Path('../builds/OP4-HW81-candidate.syx').read_bytes()).container.find(7).unpack()","Path('../benchmarks/op4/op4.bin').read_bytes()")
if __name__=='__main__':exec(src)
else:
 exec(src.split('for ping in')[0])
 stop=z.MAIN+(len(z.parts()[-1][1])-24)//2
 def main():return run(z.D.PVMIX_SITE_SW,stop)
