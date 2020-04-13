"""Exécuter l’exemple documenté de atelier_echantillons_stratifies."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demonstrations import run_example

if __name__ == "__main__":
    run_example(Path(__file__).with_name("exemple_atelier_echantillons_stratifies.json"))
