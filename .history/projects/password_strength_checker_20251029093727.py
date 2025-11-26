#!/usr/bin/env python3
"""
Audit simple de robustesse de mot de passe: longueur, diversité, entropie approximative.
Usage: echo "MonSuperMDP!2025" | python3 password_strength_checker.py
"""
import math
import sys
import string


def charset_size(pw: str) -> int:
    size = 0
    sets = [string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation]
    for s in sets:
        if any(c in s for c in pw):
            size += len(s)
    return size or len(set(pw)) or 1


def entropy_bits(pw: str) -> float:
    R = charset_size(pw)
    L = len(pw)
    return L * math.log2(R)


def score(pw: str) -> tuple[str, float]:
    e = entropy_bits(pw)
    if len(pw) < 8:
        return ("faible", e)
    if e < 50:
        return ("faible", e)
    if e < 70:
        return ("moyen", e)
    if e < 100:
        return ("bon", e)
    return ("excellent", e)


def main():
    data = sys.stdin.read().strip()
    if not data:
        print("Fournissez le mot de passe via stdin (ex: echo 'x' | python3 password_strength_checker.py)")
        sys.exit(1)
    s, e = score(data)
    print(f"Score: {s}  |  Entropie ~ {e:.1f} bits  |  Longueur: {len(data)}")


if __name__ == "__main__":
    main()


