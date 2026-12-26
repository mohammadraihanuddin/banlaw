#!/usr/bin/env python3
"""
Minimal demonstration of vector embedding and retrieval interface
for Bangladesh Civil Litigation Dataset.
"""
import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print("Vector search reference architecture initialized.")
