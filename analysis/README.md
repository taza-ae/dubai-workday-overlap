# Checking the meeting calendar

From the repository root, run `python3 analysis/rebuild.py --check` in Python 3.9 or later. It works offline from the packaged [data.csv](../data.csv) and compares five CSVs and [the graphic](meeting-grid.svg) byte for byte. Omit `--check` to regenerate them. Rebuilding the root data separately needs the IANA time zone database. Different revisions can change future dates.

All times below are Dubai local time. The day is Monday to Friday for every office. We allow meetings to finish exactly at closing time. Daily patterns are grouped by the full set of 11 opening times and weighted by the number of weekdays with that pattern. This gives the same result as checking the individual dates. Dubai is excluded from city counts.

## Using the tables

- [starts.csv](starts.csv) tests every whole-minute start within Dubai’s 09:00–18:00 day. There are 511, 481, 451 and 421 candidates for meetings of 30, 60, 90 and 120 minutes respectively. For a given length, filter `days_at_daily_max` to 261 to find all starts that tie or beat every other start on every weekday. `city_weekdays` adds one for each city that can join on a given day. `always_cities` gives the intersection of all 261 daily lists. A daily minimum alone could hide roster changes.
- [hourly.csv](hourly.csv) counts weekdays by office for a full hour starting every 30 minutes. The graphic uses only the starts on the hour. A dash in the graphic means zero.
- [weekdays.csv](weekdays.csv) carries selected one-hour counts and the noon roster for each weekday. `ny_1700` equals 1 when the full New York hour fits. Daylight after 18:00 has a floor of zero, including dates with earlier sunsets.
- [shifts.csv](shifts.csv) compares three Dubai shifts with fixed 09:00–18:00 hours elsewhere. `shared_hours` is a sum across weekdays for one city. The earliest fixed start is the latest opening across dates and both offices. The latest fixed start is the earliest closing less 60 minutes. Empty bounds indicate no year-round hour.
- [sunset.csv](sunset.csv) counts each distinct date once using the published sunset minute. Zero means sunset at or after 18:00. The New York columns also require a weekday and the entire 17:00–18:00 call.

Source times use [IANA rules](https://www.iana.org/time-zones) and [Taza’s solar reference point](https://github.com/taza-ae/dubai-sunlight/blob/1b41e0f670399c838119c6545bac723ccdbea11b/METHOD.md). A fixed clock time has no allowance for late starts or meetings that overrun.
