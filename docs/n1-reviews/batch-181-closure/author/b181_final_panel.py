"""Resume the same reviewers against the separate narrow final packet."""
import sys
from pathlib import Path
import b181_panel as panel

panel.STATE = Path(__file__).parent / "b181-final-state.json"
panel.review(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "final")
