# When Dubai can call eleven cities

2027 calendar · Taza

## Main sample

Intersect two same-date half-open windows [09:00,18:00) after converting the other city to Dubai time with the IANA time zone database. Touching endpoints count as zero. Mark Monday to Friday with 1 and retain all dates so users can apply a different week. Subtract 18:00 from Dubai sunset and floor at zero. Count daylight dates once per date, as each is repeated for 11 cities. Future changes to time zone rules may change the result when rebuilding.

Source: Taza (https://taza.ae), [dubai-sunlight](https://github.com/taza-ae/dubai-sunlight), and the [IANA time zone database](https://www.iana.org/time-zones). [UK clock changes](https://www.gov.uk/when-do-the-clocks-change).

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/rebuild.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

This is a scheduling scenario for identical local hours. Holidays, breaks, local weekends and special schedules are excluded from the assumptions. Time-zone rules may change. Sunset uses Dubai’s reference location and a clear horizon.

Why can New York disappear from the table of possible calls?

Their 09:00 start sometimes falls exactly at Dubai’s 18:00 finish. Two intervals that only touch leave zero time for a meeting.

## Detailed checks

Checking the meeting calendar · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
