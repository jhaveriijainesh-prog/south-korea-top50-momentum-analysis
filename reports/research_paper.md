# Comeback Momentum, Chart Re-Entry, and Fandom Intensity Analysis of South Korea Top 50 Playlist

**Synthetic Data Science Research Project**

**Prepared for:** Atlantic Recording Corporation / Unified Mentor

**Initial working version:** 2026-12-31

---

# Abstract

This working research paper documents the design and progressive analysis of a synthetic South Korea Top 50 playlist dataset. The project investigates chart re-entries, comeback momentum, post-comeback sustainability, content attributes, and a transparent proxy for estimated fandom engagement intensity. Milestone 0 establishes the workspace, dataset inventory, validation baseline, project architecture, and research-document workflow. No substantive analytical findings are asserted until later milestones perform and verify the calculations.

**Keywords:** chart re-entry, K-pop, momentum analysis, playlist analytics, fandom proxy, synthetic data, exploratory data analysis

# 1. Introduction

The project examines repeated momentum bursts rather than chart longevity alone. It focuses on whether songs leave and subsequently re-enter the South Korea Top 50, how rankings move after re-entry, and whether content characteristics are associated with comeback behavior in the supplied synthetic dataset.

# 2. Background and Context

The project brief identifies comeback cycles, fan-driven engagement, repeated re-entry, and promotional events as relevant analytical concepts. These concepts cannot be causally attributed from the available data. The repository therefore separates direct observations from proxies and external interpretation.

# 3. Problem Statement

The project seeks to determine, using observable data:

1. Which songs experience chart re-entries.
2. How comeback momentum differs from first-entry behavior.
3. How long momentum persists after re-entry.
4. Whether singles or album tracks show different comeback behavior.
5. How explicit content relates to momentum measures.

# 4. Project Objectives

Milestone 0 establishes a reproducible baseline before analysis. Subsequent milestones will add cleaning, exploratory analysis, re-entry detection, momentum calculations, content analysis, the Streamlit dashboard, testing, and final reporting.

# 5. Scope and Synthetic Dataset Disclaimer

The supplied CSV is synthetic. It is not evidence of actual private customer activity or real-world K-pop behavior. All results must be described as observations within the synthetic dataset. The project does not claim direct fandom counts or causal fandom activity.

# 6. Initial Dataset Description

The source file is `data/raw/Atlantic_South_Korea.csv`. It contains 27,800 records and 10 fields:

- `date`
- `position`
- `song`
- `artist`
- `popularity`
- `duration_ms`
- `album_type`
- `total_tracks`
- `is_explicit`
- `album_cover_url`

# 7. Initial Data Validation

The initial profile found no missing values and no invalid rank positions. Dates parse as `DD-MM-YYYY`, span 2024-05-18 through 2025-11-27, and 555 unique snapshot dates are present.

## 7.1 Snapshot Completeness

Four calendar dates are absent from the 558-day span: 2025-03-14, 2025-03-25, 2025-07-11, and 2025-08-13. Of the 555 observed dates, 554 contain exactly 50 rows. One date, 2025-03-01, contains 100 rows.

## 7.2 Duplicate Records

The raw file contains 16 fully duplicate rows and 20 duplicate `date + position + song + artist` keys. These duplicates must be addressed explicitly in Milestone 1 so that re-entry detection is not inflated. Raw data remains unchanged.

# 8. Initial Dataset Characteristics

- 527 unique songs
- 194 unique artists
- Popularity range: 0 to 100
- 17,950 single rows
- 9,849 album rows
- 1 compilation row
- 2,655 explicit rows
- 25,145 clean rows
- Duration range: approximately 0.604 to 9.129 minutes

# 9. Project Architecture

The implementation will use separate directories for raw and processed data, reusable source modules, tests, dashboards, reports, notebooks, and generated outputs. Analytical calculations will be kept separate from presentation code. Configuration and relative paths will support execution outside the original Windows workspace.

# 10. Methodology Roadmap

Later milestones will define and implement:

1. Data loading, cleaning and quality reporting.
2. Exploratory data analysis.
3. Chart exit and re-entry detection.
4. Momentum spike and sustainability KPIs.
5. Content and fandom proxy analysis.
6. Streamlit dashboard modules.
7. Testing and reproducibility.
8. Consolidated final reporting.

No momentum, re-entry or fandom-intensity results are claimed in this initial version.

# 11. Limitations

The initial inventory cannot establish whether missing snapshots are complete chart exits or simply unavailable observations. The 2025-03-01 excess rows require duplicate validation before any chart count is used. Album-cover URLs are available but are not required for the analytical methodology.

# 12. References

No external references are cited in this initial baseline. External references may be added in later revisions only when they support a substantive methodological or contextual statement.

# 13. Appendix A: Milestone 0 Quality Inventory

The initial profile was generated from the supplied CSV using Pandas. Dates were validated using the documented `DD-MM-YYYY` format. Snapshot counts were grouped by the raw date value. Duplicate counts include exact-row duplicates and duplicate chart-key combinations. The raw dataset was not modified.

# 14. Milestone 1 — Data Validation and Preparation

The supplied CSV was loaded through a reusable ingestion function that verifies the required analytical columns. A cleaning pipeline parses dates as `DD-MM-YYYY`, converts text fields to normalized values, converts duration from milliseconds to minutes, validates rank ranges, and preserves the raw source file unchanged.

## 14.1 Cleaning Decisions

- Exact duplicate rows were removed: 16 rows.
- Duplicate `date + position` chart entries were collapsed: 34 rows, removing the 100-row 2025-03-01 snapshot's excess entries.
- For conflicting chart-key records, the median popularity was retained and static track attributes were taken from the first normalized record.
- Missing calendar dates were retained as missing observations and were not backfilled.
- Invalid dates and positions would be reported and excluded before downstream chart analysis.

## 14.2 Verified Results

- Raw rows: 27,800.
- Cleaned rows: 27,750.
- Rows removed: 50.
- Observed snapshot dates: 555.
- Dates below 50 entries after cleaning: 0.
- Dates above 50 entries after cleaning: 0.
- Missing calendar dates: 2025-03-14, 2025-03-25, 2025-07-11, and 2025-08-13.
- Invalid dates: 0.
- Invalid positions: 0.
- Unique normalized songs: 524.
- Unique normalized artists: 193.

## 14.3 Reproducibility and Limitations

The cleaned dataset is available at `data/processed/south_korea_top50_cleaned.csv`. Quality outputs are stored in `data/processed/quality/`, and a snapshot completeness chart is stored in `outputs/figures/daily_snapshot_completeness.png`.

The cleaning removes repeated records only at the `date + position` level. It does not infer missing chart entries for calendar gaps or invent values for missing observations. Popularity medians in conflicting records are descriptive aggregations, not evidence of a real audience response.

# 15. Milestone 2 — Exploratory Data Analysis

The exploratory analysis is based on 27,750 cleaned observations across 555 observed snapshot dates. It describes dataset coverage and variable distributions; it does not infer re-entry behavior or causal fandom activity.

## 15.1 Coverage and Central Values

- The observed date range is 2024-05-18 to 2025-11-27.
- The dataset contains 524 unique normalized songs and 193 unique normalized artists.
- Mean and median rank are both 25.5.
- Mean popularity is 76.923, while median popularity is 79.0.
- Mean track duration is 3.197 minutes.

## 15.2 Frequency Findings

The most frequent observed song in the synthetic chart records is "Like Crazy" with 554 chart appearances, a mean rank of 6.681, and a best rank of 1. "London Boy" appears 521 times, followed by "Grain of Sand" with 516 appearances.

Lim Young Woong has the largest observed chart appearance count among artists with 4,796 records. Jimin follows with 4,357 appearances and NewJeans with 2,905.

These frequencies describe presence in the supplied snapshots. They are not proof of commercial success, fandom size or sustained real-world popularity.

## 15.3 Content Attributes

Across rows, album-type records include 17,918 single, 9,831 album, and 1 compilation entry. Explicit-content records include 2,651 explicit and 25,099 clean entries.

In row-level descriptive summaries:

- Single records have a mean rank of 24.508.
- Album records have a mean rank of 27.309.
- Explicit records have a mean rank of 17.408.
- Clean records have a mean rank of 26.355.
- Explicit records have mean popularity 83.143 versus 76.267 for clean records.

These are unadjusted differences across observations and must not be interpreted as causal effects.

## 15.4 Distribution and Relationship Output

EDA charts and tables are available in `outputs/figures/` and `outputs/tables/`. A duration-rank scatterplot is included, but no re-entry or momentum adjustment has been applied. Correlations in the cleaned row-level dataset are descriptive and will be re-evaluated only if later milestones require event-level or song-level analysis.

## 15.5 Milestone 2 Limitations

EDA frequencies count observations rather than unique chart periods. A song appearing on 554 snapshots is not necessarily continuously present or continuously popular. Missing calendar dates are gaps in the snapshot series, not zero appearances. Album, explicit, duration and popularity comparisons are subject to unequal representation and repeated observations for the same songs.

# 16. Milestone 3 — Chart Re-Entry Detection

Chart runs were detected using normalized `song + artist` identifiers over the set of 555 observed snapshot dates.

## 16.1 Re-Entry Rules

- The first observed continuous presence is the initial chart entry.
- A run ends when the song-artist pair is absent on a later observed snapshot.
- A later observed presence after at least one absent observed snapshot is a re-entry.
- Missing calendar dates are excluded from the presence sequence and are not treated as exits.
- The first display title for a normalized song-artist pair is retained as presentation metadata.
- Songs present at the end of the observed period do not receive a confirmed exit date.

## 16.2 Verified Results

- Chart runs detected: 1,415.
- Re-entry events detected: 878.
- Songs with at least one re-entry: 231.
- Mean re-entry gap: 10.295 calendar days.
- Median re-entry gap: 3 calendar days.
- Minimum valid re-entry gap: 2 calendar days.
- Maximum re-entry gap: 508 calendar days.

The song with the highest detected re-entry count is "Our Blues, Our Life" with 28 re-entries. "Ditto" follows with 26 re-entries, and "A bientot" with 22.

At artist level, Lim Young Woong has 159 re-entry events across 23 songs, Jimin has 120 across 24 songs, and NewJeans has 113 across 21 songs.

## 16.3 Re-Entry Limitations

An absence on a later observed snapshot may reflect a genuine chart exit or missing non-snapshot data, but this analysis defines exit as absence on a known observed snapshot. The 558-day calendar includes four missing dates that are not used to create exits or re-entry intervals. Re-entry counts therefore describe observed sequence behavior in this synthetic dataset, not verified real-world fan activation or causal comeback behavior.

## 16.4 Reproducible Outputs

Milestone 3 exports `chart_runs.csv`, `chart_reentries.csv`, `song_reentry_summary.csv`, `artist_reentry_summary.csv`, and `reentry_gaps.csv` in `outputs/tables/`. Re-entry visualizations are stored in `outputs/figures/`.

# 17. Milestone 4 — Comeback Momentum and Sustainability

Run-level momentum calculations combine observed chart rank movement with popularity measurements available in the cleaned dataset.

## 17.1 KPI Definitions

### Rank Jump

`Rank Jump = Entry Rank - Peak Rank`

Because rank 1 is best, a positive value indicates the song reached a better rank after entry. It uses the entry rank and minimum position in the run.

### Peak Rank

Peak rank is the minimum numerical `position` observed during the chart run. A lower value is better.

### Rank Recovery Speed

`Rank Recovery Speed = Rank Jump / Days to Peak`

It is set to zero when no rank improvement occurs or the peak occurs on the entry date. It uses observed entry and peak dates.

### Post-Comeback Retention

Post-comeback retention is the number of observed Top 50 rows from the run entry through its observed exit or the end of the dataset. It is an observed-snapshot count, not a guarantee of continuous daily presence.

### Rank Decay Speed

Rank decay speed is the linear slope of rank position over observations after the first peak. Positive values indicate worsening ranks, while negative values indicate continued improvement. Runs with fewer than two post-peak observations receive zero.

### Post-Peak Rank Volatility

Volatility is the population standard deviation of rank positions after the first peak.

### Momentum Spike Score

The formula is:

`Momentum Spike Score = 0.70 × Rank-Jump Score + 0.30 × Popularity-Spike Score`

The rank-jump score is `100 × Rank Jump / 49`, clipped to 0-100. The popularity-spike score is `100 × positive(Peak Popularity - Entry Popularity) / 100` only when at least two popularity values vary within the run. If popularity is static or unavailable, the popularity component is zero.

This score is run-level and descriptive. It does not infer causality or direct fandom activity.

## 17.2 Verified Results

- Momentum calculations covered 1,415 chart runs.
- 537 runs are initial entries and 878 are re-entry runs.
- 610 runs have supported popularity variation; 805 runs use the rank-only component.
- Mean momentum spike score: 8.788 for initial entries and 5.259 for re-entry runs.
- Median momentum spike score: 0 for both entry types.
- Mean rank jump: 4.823 for initial entries and 3.637 for re-entries.
- Mean post-peak retention: 30.020 observed days for initial entries and 5.753 observed days for re-entries.
- Mean rank decay slope: 1.096 for initial entries and 0.308 for re-entries.

The highest Momentum Spike Score observed was 81.071 for "Love Lee" by AKMU in run 1.

## 17.3 Interpretation and Limitations

Initial-entry and re-entry means describe different chart-run structures and are not adjusted for entry timing, song count or exposure window. The rank-only peak position may already equal the entry position, producing a zero rank jump. Popularity is static for many runs or may vary independently of chart recovery. Missing snapshot dates prevent exact continuous-retention claims. Censored runs remain in the chart at the end of the observed period and do not receive a confirmed exit date.

## 17.4 Reproducible Outputs

Milestone 4 exports `run_momentum_kpis.csv` and `initial_vs_reentry_momentum.csv` in `outputs/tables/`, plus run-level momentum and initial-versus-re-entry charts in `outputs/figures/`.

# 18. Milestone 5 — Content Attributes and Fandom Proxy

## 18.1 Fandom Intensity Proxy Score

The Fandom Intensity Proxy Score is a transparent rank-based index for normalized songs:

`40 × Re-entry-Frequency Score + 30 × Popularity-Sharpness Score + 30 × Rank-Recovery Score`

Each component is min-max normalized from 0 to 100 across 537 normalized songs in the re-entry summary. Re-entry frequency is the verified run count minus the initial run. Popularity sharpness is the mean positive popularity change across supported run observations. Rank recovery is the mean positive rank-recovery speed across runs.

Missing or unsupported popularity values are zero. Missing or no-improvement recovery values are zero. The proxy is not a direct count or measurement of fans and does not establish causation.

## 18.2 Verified Proxy Findings

The top proxy score is 41.132 for "Our Blues, Our Life" by Lim Young Woong. The next values are 38.778 for "Ditto" and 35.479 for "Somebody."

This leaderboard is influenced strongly by re-entry frequency, but songs with sparse re-entries can receive component scores from popularity or rank recovery. Re-entry and proxy ranks should therefore be read separately.

## 18.3 Album Comeback Advantage Index

The Album Comeback Advantage Index is:

`100 × (Mean Album Re-entry Momentum - Mean Single Re-entry Momentum) / abs(Mean Single Re-entry Momentum)`

For verified re-entry runs:

- Album mean momentum: 5.853.
- Single mean momentum: 4.814.
- Album comeback advantage index: +21.592%.

This is a descriptive ratio for the synthetic dataset. It is not adjusted for sample size, song identity, album size, timing or popularity.

## 18.4 Content Attribute Findings

Re-entry-run content summaries show:

- Album clean runs: 371, mean momentum 5.928.
- Album explicit runs: 5, mean momentum 0.346.
- Single clean runs: 464, mean momentum 4.896.
- Single explicit runs: 38, mean momentum 3.817.

The explicit album subgroup has only five re-entry runs, so it is not statistically robust and is not used for broad conclusions.

Across explicit-content summary rows, clean records have mean momentum 4.527 and explicit records have mean momentum 4.695. Across row-level duration bands, mean rank is 27.239 below 2.5 minutes, 25.354 for 2.5-3.5 minutes, 25.268 for 3.5-5.0 minutes, and 39.848 at five minutes or longer. The last band is small and should not be generalized.

## 18.5 Album Size, Duration and Explicit-Content Limitations

Album size and duration are available for song-level analysis, but mixed song attributes occur in 55 tracks for `total_tracks` and 36 tracks for duration. The project uses median or consistent first-song metadata during aggregate proxy construction. No inferential significance test is claimed in this milestone.

The synthetic dataset does not measure actual fans. Explicit, album and duration comparisons are associations across unbalanced and repeated observations. They cannot establish why a song returns or succeeds.

## 18.6 Reproducible Outputs

Milestone 5 exports `fandom_intensity_leaderboard.csv`, `album_comeback_advantage.csv`, `content_attribute_momentum.csv`, `reentry_content_attribute_momentum.csv`, `duration_rank_summary.csv`, and `explicit_momentum_summary.csv` in `outputs/tables/`. Leaderboard and album comparison charts are stored in `outputs/figures/`.

# 19. Milestone 6 — Streamlit Dashboard

A professional interactive Streamlit dashboard was implemented as a multi-page analytics product. The application uses the cleaned dataset and generated analytical tables as read-only inputs.

## 19.1 Dashboard Modules

The dashboard includes:

1. Executive overview with KPI cards and coverage charts.
2. Chart re-entry analysis with timelines, frequency and gap distributions.
3. Comeback momentum with leaderboards and initial-versus-re-entry comparisons.
4. Content attributes for album type, explicit content and duration.
5. Fandom intensity proxy leaderboard and ranked table.
6. Data quality and methodology documentation.

## 19.2 Interactive Filters

The sidebar supports date range, artist, song, re-entry count and album-type filters. Filters update chart observations and relevant proxy and run summaries. Empty filter selections display explicit no-data states rather than unsupported values.

## 19.3 Synthetic-Data UX

The executive overview and methodology page prominently identify the dataset as synthetic. Fandom scores are labeled as estimated engagement proxies and are not presented as actual fan counts or causal findings.

## 19.4 Verification

The dashboard home page passed Streamlit AppTest execution. Local launch was verified through the Streamlit health endpoint at `127.0.0.1:8501`. Four Milestone 6 dashboard tests passed, including date, artist, song, album-type and empty-data behavior.

## 19.5 Run Instructions

The dashboard can be launched with:

`py -m streamlit run app/Home.py`

Windows users can run `run_dashboard.bat`. Streamlit Community Cloud deployment is not claimed unless a public deployed URL is later created and verified.

# 20. Milestone 7 — Testing, Quality Assurance and Reproducibility

The project QA milestone verifies source reconstruction, analytical exports and automated test coverage.

## 20.1 Automated Tests

The complete suite contains 23 tests covering data loading and cleaning, EDA summaries, re-entry detection, momentum KPIs, proxy calculations, dashboard filters and Streamlit AppTest rendering.

## 20.2 Reconciliation Results

Source reconstruction returned 27,800 raw rows and 27,750 cleaned rows. The cleaned data has 555 observed dates, 50 entries on every observed date, no missing values and valid rank positions.

Recomputed chart runs match the persisted 1,415-run export, recomputed re-entry events match the persisted 878-row export, and recomputed song summaries match the persisted 537-song leaderboard scope.

The persisted fandom leaderboard contains 537 rows. Its top record is "Our Blues, Our Life" with a score of 41.132. The album comeback advantage is +21.592%.

## 20.3 Reproducibility Checks

Required analytical exports were checked for presence. Required Python dependencies are available in the project environment. The `QUALITY_CHECKS.md` file documents test, dashboard and source-result validation commands.

No virtual environment or credentials are committed. The existing Windows `.venv` limitation does not affect the documented `py -m venv` setup instructions.

## 20.4 Dashboard Verification

The Streamlit Home page passed AppTest execution and local server health returned `ok`. Local launch remains verified through `127.0.0.1:8501`.

# 21. Consolidated Results and Findings

## 21.1 Dataset Quality

The raw dataset contains 27,800 observations and 10 fields. Cleaning removed 16 exact duplicate rows and 34 date-position duplicate rows, leaving 27,750 cleaned observations across 555 observed snapshot dates. Every observed date contains exactly 50 entries after cleaning. Four calendar dates are absent and were not backfilled.

## 21.2 Re-Entry Behavior

The analysis detected 1,415 chart runs and 878 re-entry events. A total of 231 normalized songs have at least one detected re-entry. The median re-entry gap is 3 calendar days, with a mean gap of 10.295 calendar days. "Our Blues, Our Life" has the highest verified re-entry count with 28 re-entries.

Lim Young Woong leads the artist re-entry summary with 159 re-entry events across 23 songs, followed by Jimin with 120 across 24 songs and NewJeans with 113 across 21 songs.

## 21.3 Momentum and Sustainability

Momentum measures cover 1,415 chart runs: 537 initial entries and 878 re-entry runs. The mean Momentum Spike Score is 8.788 for initial entries and 5.259 for re-entry runs. The highest observed score is 81.071 for "Love Lee" by AKMU.

Popularity variation is supported in 610 runs. Static or unsupported runs receive no popularity component. Initial entries have a mean post-peak observed retention of 30.020 snapshots, versus 5.753 snapshots for re-entry runs. These averages are influenced by run structure and censoring at the end of the dataset.

## 21.4 Content Attributes

For re-entry runs, album tracks have mean momentum 5.853 and singles have mean momentum 4.814. The descriptive Album Comeback Advantage Index is +21.592%. Clean and explicit re-entry content show small differences, but the album-explicit subgroup contains only five runs.

Duration bands show mean row-level ranks from 25.268 to 27.239 for records between 2.5 and 5.0 minutes, while records of at least five minutes have a mean rank of 39.848. The five-minute subgroup is limited and not statistically generalizable.

## 21.5 Fandom Intensity Proxy

The Fandom Intensity Proxy is a weighted min-max index based on re-entry frequency, supported popularity sharpness and rank recovery speed. "Our Blues, Our Life" ranks first with a score of 41.132, followed by "Ditto" with 38.778 and "Somebody" with 35.479.

This ordering is a chart-behavior ranking, not a ranking of actual fandom size or fan activity.

# 22. Interpretation and Discussion

The repeated-run structure demonstrates that some normalized songs return to the Top 50 many times within the synthetic dataset. Re-entry frequency is a clear descriptive indicator of repeated chart reactivation, but it does not establish causation or identify the source of renewed demand.

Momentum and retention differ across initial-entry and re-entry runs. Initial entries tend to have longer post-peak observed retention, while re-entry runs show more frequent short comeback sequences. These differences are not adjusted for chart timing or run length and should not be interpreted as causal comeback effects.

Album tracks have a higher mean re-entry momentum in this descriptive dataset. The finding may reflect synthetic content distributions, unequal run counts or repeated song representations rather than a release-strategy advantage.

# 23. Business and Strategic Implications

For a chart analytics use case, the project supports three practical applications:

1. Use re-entry sequences to identify repeat chart-reactivation candidates.
2. Use rank recovery and retention as secondary indicators of comeback durability.
3. Use content comparisons only as exploratory signals requiring richer real-world evidence.

The proxy should remain an internal analytical signal until it is validated against direct engagement, ticket, social or fan-account data.

# 24. Recommendations

1. Preserve normalized song-artist identifiers and observed snapshot status.
2. Keep missing snapshot dates visible instead of backfilled.
3. Report rank recovery and popularity support separately.
4. Use repeated observations and unequal group sizes when interpreting content findings.
5. Add direct fandom engagement data before labeling a proxy as audience measurement.
6. Maintain the dashboard synthetic-data disclaimer in every view.

# 25. Limitations

- The dataset is synthetic and is not representative evidence of the real K-pop market.
- Missing calendar dates prevent exact continuous-retention claims.
- The data does not measure fans, social activity or promotion events.
- Popularity support is unavailable or static in many runs.
- Content comparisons are unadjusted and have unequal subgroup sizes.
- Rank and popularity can move for reasons not represented in the dataset.
- Re-entry absence is defined from observed snapshots and may not reflect a true chart exit.

# 26. Conclusion

This project demonstrates a reproducible analytical workflow for synthetic chart re-entry and momentum analysis. It implements cleaning, run detection, momentum calculations, content comparisons, proxy scoring and an interactive dashboard. The verified outputs identify repeated chart returns and descriptive momentum differences without claiming real-world fandom measurement or causal behavior.

# 27. References

No external sources were required for the implementation because the analytical findings are derived directly from the supplied synthetic CSV and project-defined formulas. Future external research should be cited in APA 7th edition when a contextual or methodological claim depends on it.

# 28. Appendices

## Appendix A — Reproducible Deliverables

- Cleaned data: `data/processed/south_korea_top50_cleaned.csv`
- Chart runs: `outputs/tables/chart_runs.csv`
- Re-entry summaries: `outputs/tables/song_reentry_summary.csv`
- Momentum KPIs: `outputs/tables/run_momentum_kpis.csv`
- Fandom leaderboard: `outputs/tables/fandom_intensity_leaderboard.csv`
- Dashboard: `app/Home.py`
- Quality validation: `scripts/validate_milestone7.py`

## Appendix B — Final QA Summary

- 23 automated tests pass.
- 27,750 cleaned records remain after documented duplicate removal.
- 555 observed snapshot dates remain complete at 50 entries each.
- Recomputed chart runs and re-entry events match persisted exports.
- Research and executive PDFs were generated as working publication copies.


