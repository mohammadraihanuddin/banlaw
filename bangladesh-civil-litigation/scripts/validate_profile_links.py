#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def audit_links():
    profile_path = ROOT / "profile/social_links.json"
    with open(profile_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"[*] Auditing social links for: {data['name']}")
    for link in data.get("links", []):
        print(f" - {link['platform']}: {link['url']} [{link['verification_status']}]")

if __name__ == '__main__':
    audit_links()
