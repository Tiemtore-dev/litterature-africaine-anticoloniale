#!/usr/bin/env python3
"""
Analyseur d'URL par heuristiques locales (sans appels réseau).
Usage:
  python3 url_analyzer.py "https://login-example.com.verify-secure-update.net/account?token=abc"
"""
from urllib.parse import urlparse
import idna
import sys
import re


SUSPICIOUS_KEYWORDS = {
    "login", "verify", "update", "secure", "account", "wallet", "bank",
    "support", "password", "invoice", "urgent", "bonus", "gift"
}

SUSPICIOUS_TLDS = {
    # liste non exhaustive de TLDs souvent observés en phishing/spam
    "zip", "mov", "ru", "tk", "ml", "ga", "cf", "gq"
}


def is_ip(host: str) -> bool:
    return bool(re.fullmatch(r"\d+\.\d+\.\d+\.\d+", host))


def has_at_symbol(url: str) -> bool:
    return "@" in urlparse(url).netloc or "@" in url


def decode_punycode(label: str) -> str:
    try:
        if label.startswith("xn--"):
            return idna.decode(label)
        return label
    except Exception:
        return label


def count_subdomains(host: str) -> int:
    return max(0, host.count("."))


def path_depth(path: str) -> int:
    return len([p for p in path.split("/") if p])


def keyword_hits(text: str) -> int:
    lower = text.lower()
    return sum(1 for kw in SUSPICIOUS_KEYWORDS if kw in lower)


def tld_of(host: str) -> str:
    parts = host.split(".")
    return parts[-1].lower() if len(parts) >= 2 else ""


def analyze(url: str) -> dict:
    parsed = urlparse(url)
    result = {
        "url": url,
        "valid": bool(parsed.scheme and parsed.netloc),
        "scheme": parsed.scheme or "",
        "host": parsed.hostname or "",
        "path": parsed.path or "/",
        "query": parsed.query or "",
        "flags": [],
        "score": 0,  # plus haut => plus risqué
    }

    if not result["valid"]:
        result["flags"].append("URL invalide")
        result["score"] += 20
        return result

    host = result["host"]
    decoded_labels = [decode_punycode(l) for l in host.split(".")]
    decoded_host = ".".join(decoded_labels)
    result["host_decoded"] = decoded_host

    # Heuristiques
    if result["scheme"] not in {"https", "http"}:
        result["flags"].append(f"Schéma inhabituel: {result['scheme']}")
        result["score"] += 5

    if result["scheme"] == "http":
        result["flags"].append("Non chiffré (HTTP)")
        result["score"] += 10

    if is_ip(host):
        result["flags"].append("Hôte est une adresse IP")
        result["score"] += 8

    if has_at_symbol(url):
        result["flags"].append("Symbole @ présent")
        result["score"] += 8

    sub_count = count_subdomains(host)
    if sub_count >= 3:
        result["flags"].append(f"Beaucoup de sous‑domaines ({sub_count})")
        result["score"] += 6

    tld = tld_of(host)
    if tld in SUSPICIOUS_TLDS:
        result["flags"].append(f"TLD suspect: .{tld}")
        result["score"] += 6

    pdepth = path_depth(result["path"])
    if pdepth >= 4:
        result["flags"].append(f"Chemin très profond (/{pdepth} niveaux)")
        result["score"] += 4

    total_len = len(url)
    if total_len >= 120:
        result["flags"].append("URL très longue")
        result["score"] += 5

    kw = keyword_hits(url)
    if kw:
        result["flags"].append(f"Mots‑clés sensibles détectés ({kw})")
        result["score"] += 4 + min(6, kw * 2)

    # Expose a simple risk level
    if result["score"] >= 25:
        result["risk"] = "élevé"
    elif result["score"] >= 12:
        result["risk"] = "moyen"
    else:
        result["risk"] = "faible"

    return result


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 url_analyzer.py <url>")
        sys.exit(1)
    url = sys.argv[1]
    res = analyze(url)
    print(f"URL: {res['url']}")
    print(f"Valide: {res['valid']}")
    print(f"Hôte: {res.get('host_decoded', res['host'])}")
    print(f"Score: {res['score']} | Risque: {res['risk']}")
    if res["flags"]:
        print("Drapeaux:")
        for f in res["flags"]:
            print(" -", f)


if __name__ == "__main__":
    main()


