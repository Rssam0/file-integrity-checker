#!/usr/bin/env python3
# integrity_checker.py
# saves sha256 hashes of a folder as a baseline, then later checks if anything
# changed, went missing or got added. tripwire-style, learning project.
# only tested on made-up demo files so far.

import hashlib
import json
import os
import sys

def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def scan(folder):
    # {relative path: sha256} for every file under the folder
    result = {}
    for root, dirs, files in os.walk(folder):
        for name in sorted(files):
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder)
            result[rel] = hash_file(full)
    return result

def baseline(folder):
    hashes = scan(folder)
    with open("baseline.json", "w") as f:
        json.dump({"folder": folder, "files": hashes}, f, indent=2)
    print(f"baseline saved to baseline.json ({len(hashes)} files hashed)")
    for rel in hashes:
        print(f"  {rel}")

def check(folder):
    with open("baseline.json") as f:
        old = json.load(f)["files"]
    now = scan(folder)
    problems = 0
    for rel in old:
        if rel not in now:
            print(f"MISSING: {rel} (was in the baseline, now gone)")
            problems += 1
        elif now[rel] != old[rel]:
            print(f"CHANGED: {rel}")
            problems += 1
    for rel in now:
        if rel not in old:
            print(f"ADDED: {rel} (not in the baseline)")
            problems += 1
    if problems == 0:
        print(f"all good - {len(now)} files match the baseline")
    else:
        print(f"\n{problems} problem(s) found")

if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("baseline", "check"):
        print("usage:")
        print("  python3 integrity_checker.py baseline <folder>")
        print("  python3 integrity_checker.py check <folder>")
        sys.exit(1)
    if sys.argv[1] == "baseline":
        baseline(sys.argv[2])
    else:
        check(sys.argv[2])
