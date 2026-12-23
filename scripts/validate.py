#!/usr/bin/env python3
"""Validate the Pashto dictionary dataset.

Checks the public API file, the manifest and the paged chunks: format,
required fields, allowed values, ID scheme, source references and duplicates.
Exits non-zero on any error.

Usage: python3 scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = ROOT / "api" / "pashto-dictionary"
MANIFEST = ROOT / "api" / "manifest.json"

POS = {"noun", "adj", "verb", "name", "character", "adv", "pron", "num", "suffix", "intj",
       "postp", "prep", "particle", "conj", "circumpos", "prefix", "det", "phrase"}
GENDERS = {"", "masculine", "feminine"}
STATUSES = {"sourced", "needs-review"}
ID_RE = re.compile(r"^psd-\d{4,}$")
ARABIC = re.compile(r"[\u0600-\u06FF]")
REQUIRED = ["id", "word", "roman", "pos", "posFa", "gender", "meaning", "status", "sources", "url"]

errors = []


def err(msg):
    errors.append(msg)


def main():
    data = json.loads(API.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    source_ids = {s["id"] for s in data.get("sources", [])}

    if data.get("count") != len(entries):
        err(f"count {data.get('count')} != {len(entries)} entries")
    ids, keys = set(), set()
    for e in entries:
        eid = e.get("id", "?")
        for k in REQUIRED:
            if k not in e:
                err(f"{eid}: missing {k}")
        if not ID_RE.match(eid):
            err(f"{eid}: bad id")
        if eid in ids:
            err(f"{eid}: duplicate id")
        ids.add(eid)
        if not ARABIC.search(e.get("word", "")):
            err(f"{eid}: word is not in Pashto script")
        if e.get("pos") not in POS:
            err(f"{eid}: unknown pos {e.get('pos')}")
        if e.get("gender") not in GENDERS:
            err(f"{eid}: unknown gender {e.get('gender')}")
        if e.get("status") not in STATUSES:
            err(f"{eid}: unknown status {e.get('status')}")
        for lang in ("fa", "en"):
            if not (e.get("meaning") or {}).get(lang):
                err(f"{eid}: empty meaning.{lang}")
        srcs = e.get("sources") or []
        if not srcs:
            err(f"{eid}: no sources")
        for s in srcs:
            if s not in source_ids:
                err(f"{eid}: unknown source {s}")
        key = (e.get("word"), e.get("pos"))
        if key in keys:
            err(f"{eid}: duplicate word and pos {key}")
        keys.add(key)

    chunked = []
    for page in manifest.get("pages", []):
        chunk = json.loads((ROOT / page["url"]).read_text(encoding="utf-8"))
        if len(chunk) != page["count"]:
            err(f"{page['url']}: count mismatch")
        chunked.extend(chunk)
    if manifest.get("count") != len(entries):
        err("manifest count does not match the API file")
    if chunked != entries:
        err("paged chunks do not match the API file")

    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} error(s)")
        sys.exit(1)
    print(f"OK: {len(entries)} entries, {len(manifest.get('pages', []))} pages")


if __name__ == "__main__":
    main()
