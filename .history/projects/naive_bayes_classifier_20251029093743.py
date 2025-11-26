#!/usr/bin/env python3
"""
Classifieur de texte Naïf Bayes (multinomial) sans dépendances externes.
Exemple: python3 naive_bayes_classifier.py
"""
from collections import defaultdict, Counter
import math


class NaiveBayes:
    def __init__(self):
        self.class_counts = Counter()
        self.token_counts = defaultdict(Counter)
        self.vocab = set()
        self.total_docs = 0

    @staticmethod
    def tokenize(text: str):
        return [t.lower() for t in ''.join(c if c.isalnum() else ' ' for c in text).split() if t]

    def fit(self, texts, labels):
        for text, label in zip(texts, labels):
            self.total_docs += 1
            self.class_counts[label] += 1
            tokens = self.tokenize(text)
            self.vocab.update(tokens)
            for tok in tokens:
                self.token_counts[label][tok] += 1

    def predict(self, text: str):
        tokens = self.tokenize(text)
        best_label = None
        best_logp = -1e18
        vocab_size = len(self.vocab) or 1
        for label in self.class_counts:
            logp = math.log(self.class_counts[label] / self.total_docs)
            total_tokens_in_class = sum(self.token_counts[label].values())
            for tok in tokens:
                count = self.token_counts[label][tok]
                # Lissage add-one
                logp += math.log((count + 1) / (total_tokens_in_class + vocab_size))
            if logp > best_logp:
                best_logp = logp
                best_label = label
        return best_label


def demo():
    texts = [
        "offre limitée gagnez de l'argent maintenant",
        "réunion projet sécurité détection d'anomalies",
        "promotion exceptionnelle cliquez ici",
        "modèle bayésien classification de texte ia",
    ]
    labels = ["spam", "ham", "spam", "ham"]

    nb = NaiveBayes()
    nb.fit(texts, labels)

    tests = [
        "gagnez argent ici",
        "détection bayésienne ia",
    ]
    for t in tests:
        print(t, "=>", nb.predict(t))


if __name__ == "__main__":
    demo()


