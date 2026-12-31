# Executive Summary

## South Korea Top 50 Comeback Momentum Analysis

**Prepared for:** Atlantic Recording Corporation / Unified Mentor

**Synthetic Data Science Project**

## Purpose

This project examines repeated chart re-entry, comeback momentum and content characteristics in a synthetic South Korea Top 50 playlist dataset. It provides a reproducible dashboard and research package for HR review and portfolio demonstration.

## Dataset Overview

The supplied CSV contains 27,800 raw records and 10 fields. After removing 16 exact duplicates and 34 date-position duplicate rows, 27,750 observations remain across 555 observed snapshot dates. Each observed date contains 50 entries. Four calendar dates are absent and were not backfilled.

## Analytical Approach

The project:

- Normalizes song and artist identifiers.
- Detects continuous chart runs and observed re-entries.
- Measures rank jumps, peak rank, recovery, retention and volatility.
- Compares initial entries with re-entry runs.
- Compares album, explicit-content and duration patterns.
- Calculates a transparent Fandom Intensity Proxy.

## Main Verified Results

- 1,415 chart runs were detected.
- 878 re-entry events occurred across 231 songs.
- The median re-entry gap is 3 calendar days.
- “Our Blues, Our Life” has the highest re-entry count: 28.
- Initial-entry runs have mean Momentum Spike Score 8.788.
- Re-entry runs have mean Momentum Spike Score 5.259.
- Album re-entry runs have mean momentum 5.853 versus 4.814 for singles.
- The descriptive Album Comeback Advantage Index is +21.592%.
- “Our Blues, Our Life” ranks first in the Fandom Intensity Proxy at 41.132.

## Strategic Recommendations

1. Track re-entry frequency and rank recovery together.
2. Report observed retention without assuming continuous daily presence.
3. Treat album, explicit and duration comparisons as exploratory signals.
4. Use richer real-world engagement data before interpreting the proxy as fandom measurement.
5. Maintain the synthetic-data disclaimer throughout the dashboard and reports.

## Limitations

The dataset is synthetic and does not contain direct fan counts or promotion-event data. Missing snapshot dates prevent exact exit and continuous-retention certainty. Popularity is static or unsupported in many runs. Content comparisons are unadjusted and are not causal.

**Conclusion:** The project provides verified synthetic-data observations and a professional reproducible dashboard. It does not verify real-world K-pop behavior or actual fandom activity.
