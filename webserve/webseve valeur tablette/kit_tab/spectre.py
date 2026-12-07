"""Spectre d'un passage d'un rush de ce projet (travail/audio/<rush>.wav) — l'outil est commun : kit/spectre.py.
   python3 kit_tab/spectre.py 0011 17.9 19.5"""
import os, runpy, sys
sys.argv = [sys.argv[0], f"travail/audio/{sys.argv[1]}.wav"] + sys.argv[2:]
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit", "spectre.py"), run_name="__main__")
