#!/usr/bin/env python3
import re
import unicodedata

def normalize_bengali_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    # Normalize typical Bengali variations
    text = text.replace("য়", "য়").replace("ড়", "ড়").replace("ঢ়", "ঢ়")
    return text.strip()

def normalize_english_text(text: str) -> str:
    return re.sub(r'\s+', ' ', text.strip().lower())
