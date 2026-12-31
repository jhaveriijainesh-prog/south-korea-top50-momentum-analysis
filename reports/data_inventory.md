# Initial Data Inventory

## Source File

- Path: `data/raw/Atlantic_South_Korea.csv`
- Format: CSV
- Size: 3,635,211 bytes
- Records: 27,800
- Columns: 10

## Observed Schema

| Column | Observed type | Description |
|---|---|---|
| date | string | Snapshot date in `DD-MM-YYYY` format |
| position | integer | Playlist rank from 1 to 50 |
| song | string | Song title |
| artist | string | Artist name |
| popularity | integer | Popularity score from 0 to 100 |
| duration_ms | integer | Track duration in milliseconds |
| album_type | string | Album classification |
| total_tracks | integer | Number of tracks |
| is_explicit | boolean | Explicit-content flag |
| album_cover_url | string | Album-cover URL |

## Coverage

- Minimum date: 2024-05-18
- Maximum date: 2025-11-27
- Calendar span: 558 days
- Unique observed snapshot dates: 555
- Missing calendar dates: 2025-03-14, 2025-03-25, 2025-07-11, 2025-08-13
- Unique songs: 527
- Unique artists: 194
- 554 observed dates contain 50 rows
- 2025-03-01 contains 100 rows

## Quality Profile

- Missing values: 0 across all columns
- Fully duplicate rows: 16
- Duplicate keys at `date + position + song + artist`: 20
- Invalid positions: 0
- Invalid dates: 0
- Popularity range: 0 to 100
- Duration range: 36.2 seconds to 9.13 minutes

## Category Profile

- `single`: 17,950 rows
- `album`: 9,849 rows
- `compilation`: 1 row

## Initial Interpretation

The data is suitable for a first validation and later chart-re-entry analysis, but exact 50-entry-per-date completeness is not universal. Duplicate resolution and the treatment of incomplete or anomalous snapshots must remain explicit. No finding below should be interpreted as actual K-pop market behavior because the supplied dataset is synthetic.

