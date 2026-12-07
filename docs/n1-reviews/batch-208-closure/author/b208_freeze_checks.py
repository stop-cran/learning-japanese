from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_freeze_checks.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208").replace('"207"', '"208"')
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8", "fa197b9370bb546a22e550997e9005304c63e038")
source = source.replace("b9228b49c381aa1ddbd9478e49e4d9996cbe5420", "b92566a40be1f223926e4826bd22bdc2ac0b3c2a")
exec(compile(source, str(F / "b208-freeze-effective.py"), "exec"))
