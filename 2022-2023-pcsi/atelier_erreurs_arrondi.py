"""Comparer accumulation directe et somme compensée de Neumaier.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def somme_naive(valeurs):
    if not all(map(math.isfinite,valeurs)): raise ValueError("valeurs finies requises")
    total=0.0
    for x in valeurs: total+=x
    return total


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            print(f"{somme_naive(list(map(float,args))):.6f}")

        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
