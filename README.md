[![When can Dubai meet 11 cities during office hours?](cover.jpg)](https://taza.ae/)

# Dubai workday overlap with 11 cities

**With a 09:00–18:00 schedule in both cities, Dubai and New York share one hour on 170 weekdays in 2027. On the remaining 91 weekdays their office hours do not overlap.**

Dubai and London share five hours in the UK winter and six in British Summer Time. For an evening walk, Dubai has at least 60 minutes between 18:00 and sunset on 79 calendar dates. Check the daily table before booking a recurring call.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-workday-overlap/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-workday-overlap/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![Office hours shared with Dubai. Hours on 1 July 2027 · 09:00 to 18:00 in each city. Selected cities. Local holidays and breaks are excluded.](chart.png)

> This is a scheduling scenario for identical local hours. Holidays, breaks, local weekends and special schedules are excluded from the assumptions. Time-zone rules may change. Sunset uses Dubai’s reference location and a clear horizon.

## بالعربية

<p dir="rtl" lang="ar">عند افتراض دوام من التاسعة صباحاً حتى السادسة مساءً في المدينتين، تشترك دبي ولندن في خمس ساعات شتاءً وست ساعات في التوقيت الصيفي البريطاني.</p>

## Method

**2027 calendar · 4,015 rows**

Intersect two same-date half-open windows [09:00,18:00) after converting the other city to Dubai time with the IANA time zone database. Touching endpoints count as zero. Mark Monday to Friday with 1 and retain all dates so users can apply a different week. Subtract 18:00 from Dubai sunset and floor at zero. Count daylight dates once per date, as each is repeated for 11 cities. Future changes to time zone rules may change the result when rebuilding.

Source: Taza (https://taza.ae), [dubai-sunlight](https://github.com/taza-ae/dubai-sunlight), and the [IANA time zone database](https://www.iana.org/time-zones). [UK clock changes](https://www.gov.uk/when-do-the-clocks-change).

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder. The calendar requires an IANA time zone database. Install tzdata if the system has none.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-workday-overlap/embed.html) · [Standalone HTML](embed.html)

Taza’s derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza and the upstream data sources and indicate changes. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [Dubai workday overlap with 11 cities](https://github.com/taza-ae/dubai-workday-overlap) · Taza solar calendar · IANA time zones

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-workday-overlap/embed.html" title="Dubai workday overlap with 11 cities" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-workday-overlap/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-workday-overlap/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
