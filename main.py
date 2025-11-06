"""
Programme qui affiche tous les nombres premiers inférieurs à 100.

Ce module contient :
- une fonction `isprime(p)` qui détermine si un entier est premier,
- une fonction `main()` qui affiche tous les nombres premiers de 0 à 99.
"""

from math import sqrt

#### Fonction secondaire


def isprime(p):
    """Retourne True si p est premier, False sinon."""
    d=int(sqrt(p))
    if p<2:
        return False
    for i in range(2,d+1):
        if p%i==0:
            return False
    return True

#### Fonction principale


def main():
    """Affiche les nombres premiers de 0 à 99."""
    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
