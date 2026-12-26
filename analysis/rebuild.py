"""Rebuild the supplementary tables and graphic from the local release files."""
import argparse
import csv
import io
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data", type=Path, default=HERE.parent / "data.csv")
parser.add_argument("--check", action="store_true", help="Compare files without writing")
args = parser.parse_args()
with args.data.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))


def save(filename, content):
    path = HERE / filename
    if args.check:
        if path.read_bytes() != content.encode():
            raise ValueError(f"Mismatch in {filename}")
    else:
        path.write_bytes(content.encode())


def table(filename, data):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(data[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    save(filename, buf.getvalue())


def require(condition, message):
    if not condition:
        raise ValueError(message)


ink, muted, line, teal, clay = "#132f3a", "#465e68", "#d7dede", "#006d68", "#bb461e"
art = []


def start(title, description, height=640):
    art.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title description">')
    art.append(f'<title id="title">{escape(title)}</title><desc id="description">{escape(description)}</desc>')
    art.append('<rect width="100%" height="100%" fill="#fcfaf5"/>')
    art.append('<g font-family="Arial, Helvetica, sans-serif">')


def label(x, y, text, size=18, color=ink, weight=400, anchor="start"):
    art.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def rect(x, y, width, height, color):
    art.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}" fill="{color}"/>')


def finish(filename):
    art.append('</g></svg>')
    save(filename, "\n".join(art) + "\n")
    print("Checked" if args.check else "Built", filename, "and supporting tables")


from collections import Counter, defaultdict
from datetime import date

zones = ["Australia/Sydney", "Asia/Tokyo", "Asia/Singapore", "Asia/Hong_Kong", "Asia/Kolkata",
         "Asia/Karachi", "Asia/Riyadh", "Africa/Cairo", "Europe/Paris", "Europe/London", "America/New_York"]
city = [z.split("/")[1].replace("_", " ") for z in zones]


def clock(n):
    return f"{n//60:02}:{n%60:02}"


def minutes(s):
    h, m = map(int, s.split(":"))
    return h * 60 + m


starts = defaultdict(dict)
sunset = {}
for r in rows:
    d, z = r["date"], r["zone"]
    require(d[:4] == "2027" and int(r["weekday"]) == (date.fromisoformat(d).weekday() < 5), "Date mismatch")
    require(z in zones and z not in starts[d], "Unexpected city or duplicate day")
    o = starts[d][z] = minutes(r["local_0900_in_dubai"])
    lo, hi = max(540, o), min(1080, o+540)
    require(max(hi-lo, 0) == int(r["shared_minutes"]) and r["overlap_from"] == (clock(lo) if hi > lo else "")
            and r["overlap_to"] == (clock(hi) if hi > lo else ""), "Overlap mismatch")
    s = minutes(r["sunset"])
    require(sunset.setdefault(d, s) == s and max(0, s-1080) == int(r["daylight_after_1800_min"]), "Sunset mismatch")

days = sorted(d for d in starts if date.fromisoformat(d).weekday() < 5)
require(len(starts) == 365 and len(days) == 261 and len(rows) == 4015, "Incomplete calendar")
patterns = {d: tuple(starts[d][z] for z in zones) for d in days}
weights = Counter(patterns.values())


def fits(pattern, t, duration):
    return tuple(int(o <= t and t + duration <= o + 540) for o in pattern)


def scores(t, duration):
    return {p: sum(fits(p, t, duration)) for p in weights}


def names(indexes):
    return " | ".join(city[i] for i in indexes)


slots, roster, selected = [], [], {}
for n in (30, 60, 90, 120):
    starts_at = range(540, 1080-n+1)
    scores_by_time = {t: scores(t, n) for t in starts_at}
    best = {p: max(score[p] for score in scores_by_time.values()) for p in weights}
    for t, score in scores_by_time.items():
        available = {p: fits(p, t, n) for p in weights}
        counts = [sum(weights[p] * available[p][i] for p in weights) for i in range(len(city))]
        members = [i for i, c in enumerate(counts) if c == len(days)]
        hits = sum(weights[p] for p in weights if score[p] == best[p])
        require(sum(counts) == sum(score[p] * weights[p] for p in weights), "Day and city totals disagree")
        slots.append(dict(minutes=n, start=clock(t), end=clock(t+n), min_cities=min(score.values()),
                          max_cities=max(score.values()), city_weekdays=sum(counts), days_at_daily_max=hits,
                          always_count=len(members), always_cities=names(members)))
        if n == 60 and t % 30 == 0:
            selected[t] = counts
            for i, z in enumerate(zones):
                roster.append(dict(zone=z, start=clock(t), end=clock(t+60), weekdays=counts[i]))
require([x["start"] for x in slots if x["minutes"] == 60 and x["days_at_daily_max"] == 261] == ["12:00"],
        "Check optimum start")
require(selected[720] == [0, 261, 261, 261, 261, 261, 261, 261, 261, 155, 0], "Noon roster changed")

daily, sensitivity, light = [], [], []
for d in days:
    p = patterns[d]
    noon = fits(p, 720, 60)
    daily.append(dict(date=d, at_1100=sum(fits(p, 660, 60)), at_1200=sum(noon), at_1300=sum(fits(p, 780, 60)),
                      noon_cities=names(i for i, yes in enumerate(noon) if yes),
                      london_opens=clock(p[-2]), new_york_opens=clock(p[-1]), sydney_closes=clock(p[0]+540),
                      ny_1700=fits(p, 1020, 60)[-1], sunset=clock(sunset[d]),
                      daylight_after_1800_min=max(0, sunset[d]-1080)))
for h in (480, 540, 600):
    for i, z in enumerate(zones):
        lengths = [max(0, min(h + 540, p[i]+540) - max(h, p[i])) for p in patterns.values()]
        lower = max(h, max(p[i] for p in weights))
        upper = min(h+540, min(p[i] + 540 for p in weights))
        sensitivity.append(dict(zone=z, dubai_start=clock(h), dubai_end=clock(h+540),
                                min_shared_min=min(lengths), max_shared_min=max(lengths),
                                shared_hours=sum(lengths)/60, days_with_hour=sum(v>=60 for v in lengths),
                                first_fixed_hour_start=clock(lower) if upper-lower >= 60 else "",
                                last_fixed_hour_start=clock(upper-60) if upper-lower >= 60 else ""))
for n in (0, 15, 30, 45, 60):
    valid = sorted(d for d, v in sunset.items() if v >= 1080+n)
    weekdays = [d for d in days if d in valid]
    ny = [d for d in weekdays if fits(patterns[d], 1020, 60)[-1]]
    light.append(dict(minutes_after_1800=n, calendar_days=len(valid), first_day=valid[0], last_day=valid[-1],
                      weekdays=len(weekdays), ny_weekdays=len(ny), first_ny_weekday=ny[0], last_ny_weekday=ny[-1]))
require(len(slots) == 1864 and sum(r["ny_1700"] for r in daily) == 170 and light[-1]["ny_weekdays"] == 55,
        "Check calendar conclusions")
for filename, data in [("starts", slots), ("hourly", roster), ("weekdays", daily),
                       ("shifts", sensitivity), ("sunset", light)]:
    table(filename+".csv", data)

start("A one-hour meeting in Dubai",
      "Number of 2027 weekdays that fit a full hour at each Dubai start time. Noon includes eight cities year-round and London on 155 additional weekdays.", 825)
label(46, 45, "DUBAI     /     2027 MEETING CALENDAR", 17, teal, 700)
label(46, 94, "Who can join a full hour?", 38, ink, 700)
label(46, 132, "Weekdays that fit the call, by start time in Dubai. Each office keeps 09:00–18:00.", 21, muted)
for h in range(9, 18):
    x = 227 + (h-9)*85
    label(x+40, 191, clock(h*60), 18, teal if h == 12 else ink, 700, "middle")
    for i, n in enumerate(selected[h*60]):
        y = 207 + i*41
        color = teal if n == 261 else "#f2c48f" if n else "#e9ece9"
        rect(x, y, 81, 37, color)
        label(x+40, y+25, n or "–", 19, "#ffffff" if n == 261 else ink if n else muted, 700, "middle")
    label(x+40, 693, selected[h*60].count(261), 21, ink, 700, "middle")
for i, name in enumerate(city):
    label(46, 232+i*41, name, 20, ink, 700 if i in (1, 9) else 400)
label(46, 693, "All year", 20, ink, 700)
rect(46, 716, 948, 1, line)
for x, color, key in [(46, teal, "All 261 weekdays"), (318, "#f2c48f", "Part of the year"), (588, "#e9ece9", "No weekdays")]:
    rect(x, 742, 23, 23, color)
    label(x+35, 760, key, 18, ink)
label(46, 798, "Taza  /  IANA time zones  /  Monday to Friday, without holidays or breaks. Dubai is excluded from counts.", 17, muted)
finish("meeting-grid.svg")
