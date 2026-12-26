# Table guide

Each of the 4,015 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `date` | Dubai calendar date |
| `zone` | Other city’s IANA zone |
| `weekday` | 1 Monday to Friday, 0 Saturday or Sunday |
| `local_0900_in_dubai` | Other city’s 09:00 in Dubai time |
| `shared_minutes` | Minutes of simultaneous office hours |
| `overlap_from` | Start in Dubai time or blank |
| `overlap_to` | End in Dubai time or blank |
| `sunset` | Sunset in Dubai time |
| `daylight_after_1800_min` | Minutes of daylight after 18:00 |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [hourly](analysis/hourly.csv) · 187 rows

`zone`, `start`, `end`, `weekdays`

### [shifts](analysis/shifts.csv) · 33 rows

`zone`, `dubai_start`, `dubai_end`, `min_shared_min`, `max_shared_min`, `shared_hours`, `days_with_hour`, `first_fixed_hour_start`, `last_fixed_hour_start`

### [starts](analysis/starts.csv) · 1,864 rows

`minutes`, `start`, `end`, `min_cities`, `max_cities`, `city_weekdays`, `days_at_daily_max`, `always_count`, `always_cities`

### [sunset](analysis/sunset.csv) · 5 rows

`minutes_after_1800`, `calendar_days`, `first_day`, `last_day`, `weekdays`, `ny_weekdays`, `first_ny_weekday`, `last_ny_weekday`

### [weekdays](analysis/weekdays.csv) · 261 rows

`date`, `at_1100`, `at_1200`, `at_1300`, `noon_cities`, `london_opens`, `new_york_opens`, `sydney_closes`, `ny_1700`, `sunset`, `daylight_after_1800_min`
