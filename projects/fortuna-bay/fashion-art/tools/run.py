import sys
from lib import Pack, write_index
import p00, p01
parts = sys.argv[1:] or []
pack = Pack()
p00.build()
p01.build(pack)
for m in parts:
    __import__(m).build(pack)
write_index(pack)
print("prompts:", pack.n)
