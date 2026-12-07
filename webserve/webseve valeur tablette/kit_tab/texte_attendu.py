"""Contrôle final du texte de la voix montée — l'outil est commun à tous les clients : kit/texte_attendu.py (même usage).
   ../work/.venv/bin/python kit_tab/texte_attendu.py videos/v06_cout_inaction"""
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit", "texte_attendu.py"), run_name="__main__")
