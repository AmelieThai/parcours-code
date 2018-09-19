"""Convertir des températures entre Celsius et Fahrenheit.

Consigne : appliquer les transformations affines inverses et refuser NaN/inf.
Exemple : celsius_vers_fahrenheit(100) == 212.0.
"""
import math


def _temperature(valeur):
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)) or not math.isfinite(valeur):
        raise ValueError("La température doit être un nombre fini.")
    return valeur


def celsius_vers_fahrenheit(celsius):
    return _temperature(celsius) * 9 / 5 + 32


def fahrenheit_vers_celsius(fahrenheit):
    return (_temperature(fahrenheit) - 32) * 5 / 9


if __name__ == "__main__":
    print(celsius_vers_fahrenheit(100), fahrenheit_vers_celsius(32))
