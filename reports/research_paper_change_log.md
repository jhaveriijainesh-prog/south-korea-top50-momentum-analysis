# Research Paper Change Log

## 2026-12-31 - Milestone 0

- Created the initial research-paper source.
- Added project title, synthetic-data disclaimer, initial objectives, dataset description and methodology roadmap.
- Recorded the observed 27,800-row, 10-column schema.
- Documented 555 observed snapshot dates, 558-day calendar span and four missing calendar dates.
- Documented duplicate, popularity, album-type and explicit-content profiles.
- Added no analytical findings not supported by the observed raw data.

## 2026-12-31 - Milestone 1

- Added reusable raw CSV ingestion and data-cleaning modules.
- Documented exact-duplicate and chart-position duplicate removal.
- Recorded 16 exact duplicate rows and 34 date-position duplicate rows removed.
- Verified 27,750 cleaned records across 555 observed snapshot dates.
- Verified no cleaned date has fewer or more than 50 entries.
- Retained four missing calendar dates without backfilling.
- Added processed data, quality reports and a daily snapshot completeness figure.
- Added and passed six focused ingestion and cleaning tests.

## 2026-12-31 - Milestone 2

- Added reusable exploratory dataset summaries, entity rankings and content summaries.
- Documented 27,750-record, 555-date and 524-song coverage.
- Recorded observed top-song and top-artist frequencies.
- Added rank, popularity, album-type, explicit-content, duration and correlation visualizations.
- Added and passed three focused EDA tests.
- Explicitly retained limitations that frequencies are observation counts and comparisons are unadjusted.

## 2026-12-31 - Milestone 3

- Added normalized song-artist chart run and re-entry detection.
- Documented observed-snapshot exit and re-entry rules.
- Verified 1,415 chart runs and 878 re-entry events across 231 songs.
- Added song, artist and re-entry-gap summaries.
- Recorded median re-entry gap of 3 days and mean gap of 10.295 days.
- Corrected normalized identifier grouping to merge display-title variants.
- Added and passed 12 total project tests.

## 2026-12-31 - Milestone 4

- Added run-level rank jump, peak rank, rank recovery and rank decay calculations.
- Added post-peak retention and rank-volatility metrics.
- Added a transparent Momentum Spike Score with rank and supported popularity components.
- Calculated metrics for 1,415 chart runs.
- Compared 537 initial-entry runs with 878 re-entry runs.
- Documented the 610-run popularity-supported subset.
- Added and passed 15 total project tests.

## 2026-12-31 - Milestone 5

- Added a transparent three-component Fandom Intensity Proxy Score.
- Documented re-entry, popularity and rank-recovery normalization.
- Added the fandom intensity leaderboard for 537 normalized songs.
- Added Album Comeback Advantage Index with a verified +21.592% result.
- Added single/album and explicit/clean momentum summaries.
- Added duration-band rank observations.
- Added and passed 18 total project tests.

## 2026-12-31 - Milestone 6

- Added a six-page Streamlit dashboard.
- Added global date, artist, song, re-entry and album-type filters.
- Added executive, re-entry, momentum, content, fandom and methodology views.
- Added synthetic-data disclaimers and proxy limitations.
- Added dashboard empty-state handling and AppTest coverage.
- Verified local Streamlit startup and dashboard health.
- Added and passed 22 total project tests.

## 2026-12-31 - Milestone 7

- Added source cleaning and analytical export reconciliation validation.
- Verified 27,750 cleaned rows and 555 observed dates with 50 entries per date.
- Verified recomputed chart runs, re-entries and song summaries against exports.
- Confirmed 537 fandom leaderboard records and the +21.592% album advantage.
- Verified required dependencies and dashboard health.
- Added and passed 23 total project tests.

## 2026-12-31 - Milestone 8

- Consolidated all verified dataset, re-entry, momentum, content and proxy results.
- Added results, interpretation, business implications, recommendations, limitations and conclusion sections.
- Added an executive summary Markdown deliverable.
- Finalized the Word and PDF research and executive-summary exports.

