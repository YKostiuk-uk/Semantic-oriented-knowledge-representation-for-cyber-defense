#!/usr/bin/env python3
import os, json, hashlib, argparse

EXCLUDE_DIRS = {".git", ".venv", "__pycache__"}

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main(root):
    items = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        for fn in filenames:
            if fn in {"MANIFEST.json"}:
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root).replace("\\", "/")
            if rel.startswith(".git/"):
                continue
            if os.path.islink(p):
                continue
            items.append({
                "path": rel,
                "sha256": sha256_file(p),
                "bytes": os.path.getsize(p),
            })
    items.sort(key=lambda x: x["path"])
    out = os.path.join(root, "MANIFEST.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"items": items}, f, ensure_ascii=False, indent=2)
    print("Wrote", out, "with", len(items), "files")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="repo root")
    args = ap.parse_args()
    main(args.root)
