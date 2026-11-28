from pathlib import Path
import hashlib
import test_mix25j_physical as j
import test_mix25k_numeric as k
import test_mix25l_uv as l
j.main()
k.main()
l.main()
l.physical_main()
l.global_main()
l.paging_main()
l.anchor_guard_main()
print("MIX25l/MIX25k remote Python suite v5: PASS")
for name in sorted(p.name for p in Path(".").glob("*.py")):
    raw=Path(name).read_bytes()
    print("SHA256",name,hashlib.sha256(raw).hexdigest(),len(raw))
