#!/usr/bin/env python3
"""
Lisans üretme aracı — çabukz
Kullanım: python generate_license.py <hash>
"""

import sys
import hmac
import hashlib
import textwrap

SECRET_KEY = b"cabukz-license-secret-2024"
PRODUCT = "CABUKZ"


def generate_license(input_hash: str) -> str:
    raw = hmac.new(SECRET_KEY, input_hash.encode(), hashlib.sha256).hexdigest()
    # İlk 16 hex karakteri al → 4'lü gruplara böl
    key_body = raw[:16].upper()
    parts = textwrap.wrap(key_body, 4)
    return f"{PRODUCT}-" + "-".join(parts)


def verify_license(input_hash: str, license_key: str) -> bool:
    expected = generate_license(input_hash)
    return hmac.compare_digest(expected, license_key)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python generate_license.py <hash>")
        sys.exit(1)

    input_hash = sys.argv[1]
    license_key = generate_license(input_hash)
    print(f"Lisans Anahtarı: {license_key}")

    # Doğrulama testi
    if verify_license(input_hash, license_key):
        print("✓ Lisans doğrulandı")
