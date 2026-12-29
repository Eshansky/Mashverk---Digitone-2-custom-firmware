from build95a import CANDIDATE,OUT,sha256,validate_delta,load,BASE,BASE_SHA
SHA='a5c16ef06a04502be10a139b611a9d54f7c54be83fac0943525bc7ae88d5ae12'
def verify_delta(build):
    data=build.read_bytes()
    assert __debug__ and sha256(data).hexdigest()==SHA
    validate_delta(data)
    assert (OUT/'op4.bin').read_bytes()==load(data).container.find(7).unpack()
if __name__=='__main__':verify_delta(CANDIDATE)
