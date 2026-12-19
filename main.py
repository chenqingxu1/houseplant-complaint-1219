#!/usr/bin/env python3
"""Houseplant's One-Line Complaint"""
import json, os
from pathlib import Path
ENTRY="Day 7 without water. I've started telling the cactus your secrets — it says even it would have remembered."
def main():
    dirs=[]
    env=os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env: dirs += [Path(env), Path(env)/"output"]
    dirs.append(Path("/output"))
    for d in dirs:
        try:
            d.mkdir(parents=True, exist_ok=True)
            (d/"entry.txt").write_text(ENTRY+"\n",encoding="utf-8")
            (d/"dossier.json").write_text(json.dumps({"title":"Houseplant's One-Line Complaint","entry":ENTRY}),encoding="utf-8")
        except OSError: pass
    print(ENTRY)
if __name__=="__main__": main()
