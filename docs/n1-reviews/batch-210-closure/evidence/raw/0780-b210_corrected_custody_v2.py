"""Extend the earlier checked custody recipe to accepted final-copy evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b210_corrected_custody.py").read_text("utf-8")
source = source.replace('head == "8e681945b0c762b3504be9428eb998f1834bc587"',
                        'head == "6069b8c188750c489b7bec8af4f23fe496ca6add"')
old = '("expanded-mechanical", "b210-mechanical-8e681945b0c7")):'
assert source.count(old) == 1
source = source.replace(old, '("expanded-mechanical", "b210-mechanical-8e681945b0c7"),\n'
                       '                      ("final-common", "b210-final-confirmation-6069b8c18875")):')
source = source.replace('plan["packetFiles"] == 623', 'plan["packetFiles"] == 631')
old = '"b210-packet-8e681945b0c7", "b210-mechanical-8e681945b0c7"}'
assert source.count(old) == 1
source = source.replace(old, '"b210-packet-8e681945b0c7", "b210-mechanical-8e681945b0c7",\n'
                       '                    "b210-final-confirmation-6069b8c18875"}')
source = source.replace('("b188_ci_run.py", "b171_manifest_evidence.py")',
                        '("b188_ci_run.py", "b171_manifest_evidence.py", "b207_review_receipt.py")')
exec(compile(source, str(F / "b210-custody-v2-effective.py"), "exec"))
