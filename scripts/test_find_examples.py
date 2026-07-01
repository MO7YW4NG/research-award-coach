import os
import subprocess
import sys
from pathlib import Path


script = Path(__file__).with_name("find_examples.py")
result = subprocess.run(
    [sys.executable, script, "--discipline", "工程技術", "--limit", "1"],
    check=True,
    capture_output=True,
    text=True,
    encoding="utf-8",
    env={**os.environ, "PYTHONUTF8": "1"},
)
assert "工程技術" in result.stdout and "2813" in result.stdout
print("find_examples smoke test passed")
