"""Run from anywhere. Each stage writes only into build/."""

import os
from pathlib import Path
import runpy

os.chdir(Path(__file__).resolve().parent)
Path("build").mkdir(exist_ok=True)
for stage in ("06", "01", "02", "03", "04", "05", "07"):
    path = next(Path(".").glob(stage + "-*/main.py"))
    print("\n", path)
    runpy.run_path(str(path), run_name="__main__")
