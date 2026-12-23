#!/usr/bin/env python3
"""Fail if key-like strings are in the folder or in git history."""
import os, re, subprocess, sys
PAT = re.compile(r"(mesa-s\d-[A-Za-z0-9]{8,}|\bbn-[A-Za-z0-9]{16,}|\bsa-[A-Za-z0-9]{16,}|sk-[A-Za-z0-9_-]{20,})")
root = sys.argv[1] if len(sys.argv) > 1 else "."
hits = []
for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x != ".git"]
    for f in files:
        if f == ".env": continue
        p = os.path.join(d, f)
        if PAT.search(open(p, errors="ignore").read()): hits.append(p)
if os.path.isdir(os.path.join(root, ".git")):
    log = subprocess.run(["git", "-C", root, "log", "-p", "--all"], capture_output=True, text=True, errors="ignore").stdout
    if PAT.search(log): hits.append("git history")
    if subprocess.run(["git", "-C", root, "ls-files", ".env"], capture_output=True, text=True).stdout.strip():
        hits.append(".env is tracked by git")
print("FAIL: " + ", ".join(hits) if hits else "OK: no keys found")
sys.exit(1 if hits else 0)
