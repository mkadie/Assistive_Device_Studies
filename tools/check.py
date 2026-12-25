# SPDX-License-Identifier: MPL-2.0
"""Refuses data files, unlisted studies and broken links. Run: python tools/check.py"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = {".csv", ".tsv", ".json", ".jsonl", ".xlsx", ".xls", ".ods", ".npz", ".npy", ".parquet", ".db",
        ".sqlite", ".wav", ".mp3", ".mp4", ".mov", ".zip", ".gz", ".7z", ".pkl", ".mat", ".txt"}
problems = []
files = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
for name in files.stdout.decode().split("\0"):
    if pathlib.PurePath(name).suffix.lower() in DATA:
        problems.append(name + ": looks like data. Data does not go in this public repository (RULES.md)")
table = (ROOT / "README.md").read_text(encoding="utf8")
for study in sorted((ROOT / "studies").iterdir()):
    if "studies/{}/README.md".format(study.name) not in table:
        problems.append(study.name + ": not in the table in README.md")
for page in ROOT.rglob("*.md"):
    for link in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf8")):
        if "://" not in link and not link.startswith("mailto:") and not (page.parent / link).exists():
            problems.append("{}: broken link {}".format(page.name, link))
print("\n".join(problems) or "all good")
sys.exit(bool(problems))
