<p align="center"><a href="https://taza.ae/research/studies/dubai-workday-overlap/?utm_source=github&utm_medium=referral&utm_campaign=dubai-workday-overlap&utm_content=cover"><img src="cover.jpg" alt="At noon in Dubai, a one-hour call fits the working day of at least eight of eleven other cities on every Monday to Friday in 2027." width="100%"></a></p>

# When Dubai can call eleven cities

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669084.svg)](https://doi.org/10.5281/zenodo.25669084) &nbsp; **2027 calendar** · [Read the study on Taza](https://taza.ae/research/studies/dubai-workday-overlap/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-workday-overlap/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-workday-overlap) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Noon in Dubai is the only start time for a one-hour call that fits the largest possible number of these 11 cities every weekday of 2027.** Start one minute earlier and one European office has yet to open. Start a minute later and Tokyo misses the end.

At noon, eight other cities can join for the full hour on all 261 Mondays to Fridays. London makes nine on 155 of those days. If London is essential and Tokyo can sit out, **13:00 Dubai time** gives you a different group of eight that works throughout the year.

We tested all **481 possible whole-minute starts** for an hour between 09:00 and 18:00. Every office follows those hours locally. Each city counts once, Dubai is always present and the model ignores holidays, breaks and differences in working weeks. The results describe calendar availability. Your team may have a very different lunch hour.

[Find a start time](analysis/starts.csv) · [Check a date](analysis/weekdays.csv) · [Compare office shifts](analysis/shifts.csv) · [Download all 4,015 city dates](data.csv)

![Number of 2027 weekdays that fit each full hour in Dubai, by city. Tokyo can join at noon all year, London can join at noon on 155 weekdays, and New York can join at 17:00 on 170.](analysis/meeting-grid.svg)

## The three minutes that matter

Picture a recurring call with Paris, London and Tokyo. In part of the year, Paris opens at exactly noon in Dubai. In the rest of the year, Paris is already at work and London opens at noon. Tokyo closes at 13:00 Dubai time throughout the year.

| Start in Dubai | What changes | Fewest cities | Most cities | Weekdays reaching that day’s maximum |
|---|---|---:|---:|---:|
| 11:00 | Sydney can join for part of the year | 7 | 9 | 130 |
| 11:59 | Too early for Paris or London, depending on the date | 7 | 8 | 0 |
| **12:00** | **Tokyo stays to the end** | **8** | **9** | **261** |
| 12:01 | The call ends after Tokyo closes | 7 | 8 | 0 |
| 13:00 | London fits all year | 8 | 8 | 106 |
| 13:01 | Singapore and Hong Kong also miss the end | 6 | 6 | 0 |

The eight cities that fit noon every weekday are **Tokyo, Singapore, Hong Kong, Kolkata, Karachi, Riyadh, Cairo and Paris**. The ninth seat belongs to London from Monday 29 March through Friday 29 October. A 13:00 start trades Tokyo for London on the other 106 weekdays and gives up Tokyo on all 155 days when both cities could have joined.

The 11:00 slot has its own appeal. From 5 April through 1 October, it can bring **Sydney, Tokyo and Paris** into the same full hour. It reaches nine cities on those 130 weekdays. London misses every one of those calls.

## A shorter meeting buys half an hour of flexibility

For each meeting length we searched the entire Dubai workday again. A start qualifies below only if it matches the best attendance available on **every single weekday**. A tie counts. Both endpoints of each start range are included.

| Length | Start times in Dubai that qualify | Cities every day | Additional city on 155 days |
|---|---|---:|---|
| 30 minutes | 12:00–12:30 | 8 | London |
| 60 minutes | 12:00 | 8 | London |
| 90 minutes | 11:00–11:30 | 7 | Paris |
| 90 minutes | 12:00–12:30 | 7 | London |
| 120 minutes | 11:00 | 7 | Paris |
| 120 minutes | 12:00 | 7 | London |

For a two-hour workshop, 11:00 keeps Tokyo while noon keeps Paris all year. At 11:30 the workshop ends too late for Tokyo and starts too early for one of the two European offices. Splitting the difference costs a seat.

## A recurring hour for each city

The final column gives the earliest and latest Dubai start times that work for a full hour **on every weekday**, including through clock changes. For a one-to-one with Kolkata the last start is 15:30. Rounding it to 16:00 would leave only half an hour.

| Other office | Shared hours per weekday | Total hours over 261 weekdays | Year-round starts, Dubai time |
|---|---:|---:|---|
| Sydney | 2–3 | 652 | 09:00–10:00 |
| Tokyo | 4 | 1,044 | 09:00–12:00 |
| Singapore | 5 | 1,305 | 09:00–13:00 |
| Hong Kong | 5 | 1,305 | 09:00–13:00 |
| Kolkata | 7½ | 1,957½ | 09:00–15:30 |
| Karachi | 8 | 2,088 | 09:00–16:00 |
| Riyadh | 8 | 2,088 | 10:00–17:00 |
| Cairo | 7–8 | 1,957 | 11:00–17:00 |
| Paris | 6–7 | 1,721 | 12:00–17:00 |
| London | 5–6 | 1,460 | 13:00–17:00 |
| New York | 0–1 | 170 | None |

Cairo and Kolkata end the year just **30 minutes apart** in total shared time. The calendars look quite different. Kolkata offers the same seven and a half hours every day. Cairo offers seven hours on 131 weekdays and eight on 130.

## New York gets an hour before London changes its clocks

Dubai and New York share **17:00–18:00 on 170 weekdays**, from Monday 15 March through Friday 5 November. For the other 91 weekdays, New York opens at the instant Dubai closes. Even a 15-minute call would spill beyond one office’s hours.

London and New York change clocks on different dates. That leaves **15 weekdays** when New York can take the 17:00 call but London still cannot take the noon call. Those are easy dates to miss when moving a whole team’s calendar at once.

| 2027 weekdays | Days | London opens in Dubai time | New York opens in Dubai time |
|---|---:|---:|---:|
| 1 Jan–12 Mar | 51 | 13:00 | 18:00 |
| 15–26 Mar | 10 | 13:00 | 17:00 |
| 29 Mar–29 Oct | 155 | 12:00 | 17:00 |
| 1–5 Nov | 5 | 13:00 | 17:00 |
| 8 Nov–31 Dec | 40 | 13:00 | 18:00 |

## What if Dubai moves its workday by an hour?

We shifted only Dubai and kept the other offices on 09:00–18:00 local time. A later shift guarantees a full hour with New York all year. It also cuts the number of annual hours shared with Sydney by 261.

| Dubai hours | Sydney, hours/year | Tokyo | London | New York | Weekdays with a full New York hour |
|---|---:|---:|---:|---:|---:|
| 08:00–17:00 | 913 | 1,305 | 1,199 | 0 | 0 |
| 09:00–18:00 | 652 | 1,044 | 1,460 | 170 | 170 |
| 10:00–19:00 | 391 | 783 | 1,721 | 431 | 261 |

For a team willing to run the same briefing twice, the later Dubai shift offers a simple schedule. **10:00 and 18:00** together reach all 11 cities every weekday. Sydney through Karachi can attend the first call. Riyadh can attend either. Cairo, Paris, London and New York can attend the second. Both sessions sit at the edges of Dubai’s shifted day.

## Is there still daylight after the call?

Return to the 09:00–18:00 schedule. Of the 170 days when Dubai can finish a full New York call at 18:00, **124 leave at least half an hour before sunset** and **55 leave a full hour**. That last figure is smaller than the 79 calendar dates on which Dubai has an hour of daylight after work. Twenty-four are weekends in this model.

| Time until Dubai sunset at 18:00 | All calendar dates | Weekdays with the New York call | First and last such weekdays |
|---|---:|---:|---|
| At least 15 minutes | 217 | 139 | 15 Mar–23 Sep |
| At least 30 minutes | 174 | 124 | 22 Mar–9 Sep |
| At least 45 minutes | 126 | 90 | 22 Apr–25 Aug |
| At least 60 minutes | 79 | 55 | 24 May–6 Aug |

These are minutes to the modelled sunset at a reference point in central Dubai. A street can fall into shadow much earlier. The [daily calendar](analysis/weekdays.csv) keeps the sunset time alongside the call schedule so a reader can check a particular Friday or apply a travel-time allowance.

## Method

We used the [IANA time zone database](https://www.iana.org/time-zones) to express each city’s local 09:00 on the same date in Dubai time. The [UK clock calendar](https://www.gov.uk/when-do-the-clocks-change) provides a check on the London dates. An office stays open for nine hours in the model. A call may start when the office opens or end when it closes. Merely touching one endpoint gives zero shared minutes.

The supplementary analysis tests 1,864 combinations of meeting length and whole-minute start time against 261 weekdays. For each date it counts how many other offices can accommodate the entire meeting, then compares that count with the best possible for that date and duration. City counts weight each office equally. A city with ten colleagues has the same weight as one with a single colleague. Holidays, local weekends, lunch, reduced hours and personal availability can all change real attendance. Time-zone rules can change before 2027.

Sunset comes from [Taza’s solar calendar](https://github.com/taza-ae/dubai-sunlight/blob/1b41e0f670399c838119c6545bac723ccdbea11b/METHOD.md) at 25.2048° N, 55.2708° E with an unobstructed horizon. We use the published minute once per date. [Calculation details, fields and verification](analysis/README.md).

## بالعربية

<p dir="rtl" lang="ar">إذا كان الدوام من التاسعة صباحاً حتى السادسة مساءً بالتوقيت المحلي في كل مدينة، فإن الساعة الثانية عشرة ظهراً بتوقيت دبي هي الموعد الوحيد لبدء اجتماع مدّته ساعة يتيح مشاركة أكبر عدد ممكن من المدن في كل يوم عمل من عام ٢٠٢٧. تستطيع ثماني مدن من أصل ١١ المشاركة طوال العام، وتنضم إليها لندن في ١٥٥ يوماً. وعند بدء الاجتماع في الواحدة ظهراً تستطيع لندن المشاركة طوال العام، لكن دوام طوكيو يكون قد انتهى.</p>

<p dir="rtl" lang="ar">تتداخل ساعات العمل في دبي ونيويورك من الخامسة إلى السادسة مساءً بتوقيت دبي في ١٧٠ يوماً. وفي ٥٥ يوماً منها تبقى ساعة على الأقل قبل غروب الشمس في دبي. تفترض الحسابات أن أيام العمل من الاثنين إلى الجمعة، ولا تراعي العطلات الرسمية أو فترات الاستراحة أو اختلاف مواعيد الدوام الفعلية.</p>

## The figures in brief

With a 09:00–18:00 schedule in both cities, Dubai and New York share one hour on 170 weekdays in 2027. On the remaining 91 weekdays their office hours do not overlap.

Dubai and London share five hours in the UK winter and six in British Summer Time. For an evening walk, Dubai has at least 60 minutes between 18:00 and sunset on 79 calendar dates. Check the daily table before booking a recurring call.

![Office hours shared with Dubai. Hours on 1 July 2027 · 09:00 to 18:00 in each city](chart.png)


### Meeting New York before the sun sets

A 17:00 call from Dubai fits a full hour with New York on 170 weekdays in 2027. On 124 of them there are at least 30 minutes before sunset when the call ends. June and July each offer 22 weekdays with an entire hour of daylight left. The calculation includes public holidays.

![Meeting New York before the sun sets](analysis/extra/chart.svg)

## Try it with your own selection

**[Plan a call from Dubai](https://taza-ae-dubai-data-desk.static.hf.space/dubai-workday-overlap/explore.html)**. Pick a date in 2027. All windows are shown on Dubai’s clock for a nine-hour day in each office. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**Why can New York disappear from the table of possible calls?**

Their 09:00 start sometimes falls exactly at Dubai’s 18:00 finish. Two intervals that only touch leave zero time for a meeting.

**Will the same schedule work for a local holiday or reduced hours?**

The calendar assumes the same 09:00 to 18:00 hours throughout. Apply the actual office calendars before sending invitations. The solar times are separate from clock changes abroad.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [hourly](analysis/hourly.csv) · 187 rows
- [shifts](analysis/shifts.csv) · 33 rows
- [starts](analysis/starts.csv) · 1,864 rows
- [sunset](analysis/sunset.csv) · 5 rows
- [weekdays](analysis/weekdays.csv) · 261 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

Intersect two same-date half-open windows [09:00,18:00) after converting the other city to Dubai time with the IANA time zone database. Touching endpoints count as zero. Mark Monday to Friday with 1 and retain all dates so users can apply a different week. Subtract 18:00 from Dubai sunset and floor at zero. Count daylight dates once per date, as each is repeated for 11 cities. Future changes to time zone rules may change the result when rebuilding.

Source: Taza (https://taza.ae), [dubai-sunlight](https://github.com/taza-ae/dubai-sunlight), and the [IANA time zone database](https://www.iana.org/time-zones). [UK clock changes](https://www.gov.uk/when-do-the-clocks-change).

This is a scheduling scenario for identical local hours. Holidays, breaks, local weekends and special schedules are excluded from the assumptions. Time-zone rules may change. Sunset uses Dubai’s reference location and a clear horizon.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/rebuild.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**At noon in Dubai, a one-hour call fits the working day of at least eight of eleven other cities on every Monday to Friday in 2027.** This finding covers 2027 calendar. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Chart](analysis/extra/chart.svg) · [Meeting grid](analysis/meeting-grid.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-workday-overlap/dubai-workday-overlap.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **CC BY 4.0**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-workday-overlap/), [When Dubai can call eleven cities](https://doi.org/10.5281/zenodo.25669084), 2027 calendar. Data from Taza solar calendar · IANA time zones.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/dubai-workday-overlap/embed.html" title="Dubai workday overlap with 11 cities" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-workday-overlap/">Taza Research (taza.ae)</a> · When Dubai can call eleven cities<br>Data from Taza solar calendar · IANA time zones.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-workday-overlap/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/dubai-workday-overlap/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[Did Dubai’s rain fall in one spell?](https://github.com/taza-ae/dubai-rain-in-a-day) · [When dust and low visibility overlap at Dubai International](https://github.com/taza-ae/dubai-airport-visibility)
