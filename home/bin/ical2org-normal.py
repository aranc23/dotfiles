#! /bin/env python3

import re, sys

text = sys.stdin.read().strip()
if not text:
    sys.exit(0)

# Split before each top-level entry (* Headline\n  <YYYY-MM-DD...)
entries = re.split(r"\n(?=\* [^\n]+\n  <\d{4}-\d{2}-\d{2})", text)
entries = [e.strip() for e in entries if e.strip()]

def sort_key(entry):
    m = re.search(r"<(\d{4}-\d{2}-\d{2}[^>]*)>", entry)
    return (m.group(1) if m else "", entry)

entries.sort(key=sort_key)
sys.stdout.write("\n\n".join(entries) + "\n")
