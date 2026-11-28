from pathlib import Path
import hashlib
import test_mix25j_physical as j
import test_mix25k_numeric as k
import test_mix25l_uv as l
# Independent scope controls use synthetic data only, not archived VTA texts.
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25h_radix import checked_codes
archive={"image_ids":[f"SYNTHETIC-SCOPE-{i:04d}.jpg" for i in range(19)],
         "metadata":[{"cipher":"777 888 999","texte_clair":"SYNTHETIC EXCLUDED TEXT"}]+[{} for _ in range(18)],
         "catalogue":[{} for _ in range(19)]}
scope=StrictScope(archive)
def numeric_row(image,cipher="11 22 33 44"):
    return {"image":image,"cipher":cipher,"tokens":cipher.split()}
checked_codes(scope,[numeric_row("SYNTHETIC-ALLOWED.jpg")],lambda:None)
for row in (numeric_row("SYNTHETIC-SCOPE-0001.jpg"),
            numeric_row("SYNTHETIC-V.T.A.jpg"),
            numeric_row("18781010-Valentin.jpg"),
            numeric_row("18790114-Valentin.jpg"),
            numeric_row("18781226-Valentin.jpg"),
            numeric_row("SYNTHETIC-COPY.jpg","777 888 999"),
            dict(numeric_row("SYNTHETIC-ALIAS.jpg"),texte_clair="synthetic excluded text")):
    try:checked_codes(scope,[row],lambda:None)
    except ValueError:pass
    else:raise AssertionError("production scope exclusion bypass: "+row["image"])
print("MIX25 production StrictScope: synthetic ID, aliases, signature, plaintext and ciphertext exclusions PASS")

j.main()
k.main()
l.main()
l.physical_main()
l.global_main()
l.paging_main()
l.anchor_guard_main()
print("MIX25l/MIX25k remote Python suite v6: PASS")
for name in sorted(p.name for p in Path(".").glob("*.py")):
    raw=Path(name).read_bytes()
    print("SHA256",name,hashlib.sha256(raw).hexdigest(),len(raw))
