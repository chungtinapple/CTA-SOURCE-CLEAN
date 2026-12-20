#!/usr/bin/env python3
"""2.0 runner. The unmodified historical script is under reference/, not claimed to pass on a new protocol."""
from pathlib import Path
import subprocess,sys
raise SystemExit(subprocess.call([sys.executable,str(Path(__file__).with_name('browser.py')),*sys.argv[1:]]))
