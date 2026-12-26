"""Run with Python 3.9+ to draw chart.svg, or with --check to verify it."""
import argparse
import csv
from html import escape
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
parser.add_argument("--input", type=Path, default=here.parent / "weekdays.csv")
args = parser.parse_args()
with args.input.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="#fcfaf5"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, credit):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    result = ("\n".join(svg) + "\n").encode()
    chart = here / "chart.svg"
    if args.check:
        if result != chart.read_bytes():
            raise ValueError("Chart differs")
    else:
        chart.write_bytes(result)

assert len(rows) == 261 and len({r["date"] for r in rows}) == 261
slots = [r for r in rows if int(r["ny_1700"])]
assert len(slots) == 170
begin(695, "DUBAI AND NEW YORK     /     2027 WEEKDAYS", "How much daylight is left after the call?",
      "Dubai weekdays when 17:00–18:00 fits both offices’ local 09:00–18:00 schedules.")
colors = [teal, "#77b5ae", "#e4a170"]
for x, name, color in zip([44, 346, 643], ["60+ minutes", "30–59 minutes", "Under 30 minutes or dark"], colors):
    rect(x, 172, 20, 20, color)
    text(x+30, 189, name, 20, ink, weight=700)
for n in (0, 5, 10, 15, 20):
    rect(86, 551-n*14, 910, 1, pale)
    text(70, 557-n*14, n, 18, muted, "end")
for i, label in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()):
    values = [int(r["daylight_after_1800_min"]) for r in slots if int(r["date"][5:7]) == i+1]
    x, y = 124 + i*75.5, 551
    for color, (lo, hi) in zip(colors, [(60, 1440), (30, 60), (0, 30)]):
        count = sum(lo <= v < hi for v in values)
        y -= 14*count
        rect(x-25, y, 50, count*14, color)
    assert y == 551-len(values)*14
    text(x, y-10, len(values), 21, ink, "middle", 700)
    text(x, 581, label, 19, ink, "middle")
text(44, 618, "Of 170 possible calls, 124 leave at least half an hour before sunset in Dubai.", 20, muted)
assert sum(int(r["daylight_after_1800_min"]) >= 30 for r in slots) == 124
finish(695, "Taza  /  Dubai sunset and local clock rules · Monday to Friday, including holidays.")
