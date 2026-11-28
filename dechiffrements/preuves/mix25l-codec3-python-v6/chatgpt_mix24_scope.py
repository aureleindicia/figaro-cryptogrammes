"""MIX24 prospective generalist scope. VTA is never a tuning/evaluation input.
Historical artifacts are immutable; the specialized archive is not a training set.
"""
import re

def is_vta(value):
    return bool(re.search(r"(?<![A-Z])V[. _-]*T[. _-]*A(?![A-Z])",str(value).upper()))

def specialized(row):
    fields=[row.get("image",""),row.get("cle",""),row.get("family","")]
    fields.extend(row.get("systemes_source",[]) or [])
    fields.extend(row.get("identifiants_source",[]) or [])
    return any(map(is_vta,fields))

def split_scope(rows):
    general,special=[],[]
    for row in rows:
        (special if specialized(row) else general).append(row)
    return general,special

def general_cases(cases):
    return {name:case for name,case in cases.items() if not is_vta(name)}

def selftest():
    rows=[{"image":"1877/18770101-VTA.jpg"},{"cle":"VTA-1877"},
          {"identifiants_source":[{"valeur":"V. T. A."}]},{"image":"LC15.jpg"}]
    general,special=split_scope(rows)
    assert len(general)==1 and len(special)==3
    assert list(general_cases({"42bis":1,"VTA-1877":2,"LC15":3}))==["42bis","LC15"]
    print("MIX24 scope: VTA isolation synthetic checks OK")

if __name__=="__main__":
    selftest()
