#!/usr/bin/env python3
"""
Chiffrement/déchiffrement minimaliste (Vigenère simplifié).
Usage:
  python3 simple_cipher.py encrypt "Hello World" KEY123
  python3 simple_cipher.py decrypt "Rijvs Gkcvh" KEY123
"""
import sys


def vigenere(text: str, key: str, decrypt: bool = False) -> str:
    key = key.upper()
    key_idx = 0
    result = []
    
    for char in text:
        if not char.isalpha():
            result.append(char)
            continue
        
        is_upper = char.isupper()
        char = char.upper()
        k = ord(key[key_idx % len(key)]) - ord('A')
        if decrypt:
            k = -k
        
        shifted = (ord(char) - ord('A') + k) % 26
        result.append(chr(ord('A' if is_upper else 'a') + shifted))
        key_idx += 1
    
    return ''.join(result)


def main():
    if len(sys.argv) != 4:
        print("Usage: python3 simple_cipher.py <encrypt|decrypt> <message> <key>")
        sys.exit(1)
    
    mode = sys.argv[1].lower()
    message = sys.argv[2]
    key = sys.argv[3]
    
    if not all(c.isalpha() or c.isspace() or c in ".,!?-':;") for c in message):
        print("Message doit contenir uniquement des lettres et ponctuation.")
        sys.exit(1)
    
    if not all(c.isalpha() for c in key):
        print("Clé doit contenir uniquement des lettres.")
        sys.exit(1)
    
    if mode == "encrypt":
        print(vigenere(message, key, decrypt=False))
    elif mode == "decrypt":
        print(vigenere(message, key, decrypt=True))
    else:
        print("Mode doit être 'encrypt' ou 'decrypt'")
        sys.exit(1)


if __name__ == "__main__":
    main()

