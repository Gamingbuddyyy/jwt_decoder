#!/usr/bin/env python3
import base64, json, sys

AUTHOR = "Rupesh Singh Chauhan"

BANNER = f"""
===============================
    JWT Decoder Tool
    Author: {AUTHOR}
===============================
"""

def decode_jwt(token):
    parts = token.split(".")
    if len(parts) != 3:
        print("\nInvalid JWT: must have 3 parts\n")
        return

    for i, part in enumerate(parts):
        pad = part + "=" * (-len(part) % 4)
        try:
            data = base64.urlsafe_b64decode(pad)
            try:
                decoded = json.loads(data)
                print(f"\nPart {i} (JSON):\n{json.dumps(decoded, indent=4)}")
            except json.JSONDecodeError:
                print(f"\nPart {i} (raw bytes): {data.hex()}")
        except Exception as e:
            print(f"\nPart {i} could not be decoded: {e}")

if __name__ == "__main__":
    print(BANNER)
    if len(sys.argv) != 2:
        print("Usage: python jwt_decoder.py <JWT_TOKEN>\n")
    else:
        decode_jwt(sys.argv[1])
        print("\n===============================\n")
