import os
from pathlib import Path

ENTRY = """Santal 33, kitchen version (10 g concentrate)
Top: cardamom oil 0.60 g, violet leaf absolute 0.10 g.
Heart: orris butter 0.60 g, violet absolute 0.30 g, labdanum absolute 0.40 g, rectified birch tar 0.05 g.
Base: sandalwood oil 3.80 g, Atlas cedarwood oil 1.20 g, Iso E Super 1.80 g, ambroxan 0.40 g, ethylene brassylate musk 0.75 g.
Total: 0.70 + 1.35 + 7.95 = 10.00 g. Sandalwood leads at 38%; birch tar and violet leaf stay low, both shout.
Dilute 1:4 by weight: 10.00 g concentrate + 40.00 g 95% ethanol = 50.00 g at 20% parfum.
Method: weigh base, heart, then top into glass (0.01 g scale). Warm in hand-hot water until orris and ambroxan melt clear, stir, add alcohol, bottle in amber glass. Macerate 3 weeks dark, shake daily week one; rest 2 days, decant off sediment.
Safety: patch-test 0.1 ml inside the elbow, wait 48 hours, skip if red or itchy. Keep off broken skin, away from eyes and flame; alcohol is flammable, and cardamom and birch tar can sensitise, hence their small doses.
"""

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
