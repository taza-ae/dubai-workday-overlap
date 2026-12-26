"""Rebuild Taza tables from public, revision-pinned source files. Python 3.9+."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from itertools import accumulate
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))

def read(index):
    spec = sources[index]
    if args.inputs:
        data = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("Source checksum mismatch for " + spec["path"])
    if spec["path"].endswith(".gz"):
        data = gzip.decompress(data)
    return csv.DictReader(io.StringIO(data.decode("utf-8-sig")))

def compute():
    cities = ["Europe/London","Europe/Paris","America/New_York","Asia/Kolkata","Asia/Singapore",
              "Asia/Tokyo","Australia/Sydney","Asia/Riyadh","Asia/Hong_Kong","Asia/Karachi","Africa/Cairo"]
    dubai = ZoneInfo("Asia/Dubai")
    for row in read(0):
        d = date.fromisoformat(row["date"])
        start = datetime.combine(d,time(9),dubai)
        end = start+timedelta(hours=9)
        sunset = datetime.combine(d,time.fromisoformat(row["sunset"]),dubai)
        for zone in cities:
            other = datetime.combine(d,time(9),ZoneInfo(zone)).astimezone(dubai)
            left, right = max(start,other), min(end,other+timedelta(hours=9))
            minutes = max(0,int((right-left).total_seconds()/60))
            yield dict(date=d.isoformat(), zone=zone, weekday=int(d.weekday()<5),
                       local_0900_in_dubai=other.strftime("%H:%M"), shared_minutes=minutes,
                       overlap_from=left.strftime("%H:%M") if minutes else None,
                       overlap_to=right.strftime("%H:%M") if minutes else None, sunset=row["sunset"],
                       daylight_after_1800_min=max(0,int((sunset-end).total_seconds()/60)))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,help="Optional folder of local source repositories")
    parser.add_argument("--check",action="store_true",help="Compare output without writing")
    args = parser.parse_args()
    rows = list(compute())
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    outputs = {"data.csv":buf.getvalue(), "records.json":json.dumps(rows,ensure_ascii=False,allow_nan=False,indent=2)+"\n"}
    for name, content in outputs.items():
        if args.check:
            if (ROOT/name).read_bytes() != content.encode():
                raise ValueError("Difference in " + name)
        else:
            (ROOT/name).write_bytes(content.encode())
    if args.check:
        print(len(rows), "rows verified")
