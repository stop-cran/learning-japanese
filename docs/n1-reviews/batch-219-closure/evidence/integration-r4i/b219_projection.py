import json
import hashlib
import sys
from pathlib import Path

F=Path(__file__).parent
stage=sys.argv[1]
ss=json.loads((F/f"b219-review-snapshot-{stage}.json").read_bytes());C=ss["candidate"]
s=(F/"n1_projection_boundary_b213.py").read_text("utf-8")
recipe=F/("b219-"+C[:12]+"-kanji")/"compiler"/"command.json"
expected={"r3i":"e29aa2d7bc31e43c64549765bd0b777646ce9d10efd0ac6d1cd76017a6f78b8d","r4":"9b013136be633077b20024b4e851aa2f56be3f4353558e3d2fa7ddee0666b798","r4i":"3042b87f585bfd077ba26a9d0ef4c4e82a3171620f9649a57a9179fe4c4541fb"}
assert hashlib.sha256(recipe.read_bytes()).hexdigest()==expected[stage]
for a,b in [("n1-reading-projection-boundary-b213","b219-reading-projection-"+stage),("b213-e8ef61db9e5d-kanji",recipe.parent.parent.name),
            ("e6cb20c88e65f8cbd538fbaeb01b2650e186e90e",ss["base"]),("e8ef61db9e5d027599904ebd242a1c5fa5e79aa9",C)]:
    assert s.count(a)==1,a;s=s.replace(a,b)
exec(compile(s,"b219-native-projection","exec"))
