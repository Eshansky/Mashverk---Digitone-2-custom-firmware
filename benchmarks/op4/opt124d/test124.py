from pathlib import Path
import sys,importlib.util
p=Path(__file__).resolve().parent
def load_test(t):
 spec=importlib.util.spec_from_file_location('lab'+t,p.parent/'machines123'/(t+'.py'))
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 assert hasattr(mod,'new')
 mod.new=fw
 return mod
import local124 as fw
import response
print(response.__file__)
regression=load_test('regression')
response=load_test('response')
stress=load_test('stress')
stress.motion(7,10,16,512)
stress.motion(6,8,16,256)
stress.motion(7,9,16,256)
regression.isolation();regression.legacy();response.check()
print('PASS')
