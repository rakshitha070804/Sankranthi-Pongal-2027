
import subprocess
import re
import hashlib
import getpass

commits = [
    "6b65e74fb04fbb5f2f831fb9fea6c1231d91ca61",
    "69eae53e3c6813c58b58ab5d8a656d067646c923"
]

found_keys = {}

for commit in commits:
    result = subprocess.run(
        ["git", "show", f"{commit}:simple_tut.py"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("Could not inspect commit:", commit[:8])
        continue

    matches = re.findall(
        r"AIza[0-9A-Za-z_-]{20,}",
        result.stdout
    )

    for key in matches:
        fingerprint = hashlib.sha256(
            key.encode()
        ).hexdigest()

        found_keys[fingerprint] = key

print("\nExposed credential fingerprints:")

for i, fingerprint in enumerate(found_keys, 1):
    print(f"Key {i}: {fingerprint[:12]}")

if not found_keys:
    print("No matching Google API keys found.")
    raise SystemExit

print("\nEnter API key 1 from Google Cloud.")
print("Your input will remain hidden.")

candidate = getpass.getpass("API key: ")

candidate_hash = hashlib.sha256(
    candidate.encode()
).hexdigest()

if candidate_hash in found_keys:
    print("\nMATCH FOUND: API key 1 is an exposed key.")
else:
    print("\nNO MATCH: API key 1 is not one of these exposed keys.")

print("\nActual API keys were not displayed.")
