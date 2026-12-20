#!/usr/bin/env python3
"""Build the inherited static site, then apply RC.2 public script hardening."""
from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'tools/dong-goi.py')],cwd=root,check=True)
# Script hardening is performed transactionally inside dong-goi.py before the manifest.
