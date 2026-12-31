# Final HR Handover

## Project

**Title:** Comeback Momentum, Chart Re-Entry, and Fandom Intensity Analysis of South Korea Top 50 Playlist

**Organization:** Atlantic Recording Corporation / Unified Mentor

**Status:** Project implementation, analysis, dashboard, testing and publication deliverables completed.

**Synthetic-data notice:** The supplied dataset is synthetic. Dashboard findings and the research paper describe simulated chart records, not verified real-world K-pop market behavior or direct fandom activity.

## Verified Repository

- Public GitHub repository: https://github.com/jhaveriijainesh-prog/south-korea-top50-momentum-analysis
- Default branch: `main`
- Repository visibility: public
- Final repository: public `main` branch
- Latest repository commit: `f371e1f`

## Verified Deliverables

### Source and Documentation

- [README](../README.md)
- [Project progress](../PROJECT_PROGRESS.md)
- [Quality checks](../QUALITY_CHECKS.md)
- [Changelog](../CHANGELOG.md)

### Dataset

- [Synthetic raw dataset](../data/raw/Atlantic_South_Korea.csv)
- [Cleaned processed dataset](../data/processed/south_korea_top50_cleaned.csv)
- [Data-quality report](../data/processed/quality/data_quality.md)

### Dashboard

- [Streamlit entry point](../app/Home.py)
- [Dashboard run batch file](../run_dashboard.bat)
- [Dashboard requirements](../requirements.txt)

Run locally:

```powershell
py -m streamlit run app/Home.py
```

### Research and Executive Reporting

- [Research paper Markdown](./research_paper.md)
- [Research paper Word](./research_paper.docx)
- [Research paper PDF](./research_paper.pdf)
- [Executive summary Markdown](./executive_summary.md)
- [Executive summary PDF](./executive_summary.pdf)
- [Executive summary Word](./executive_summary.docx)

## Verified Analytical Results

- 27,750 cleaned observations across 555 observed snapshot dates.
- 1,415 detected chart runs.
- 878 detected re-entry events across 231 normalized songs.
- Median re-entry gap: 3 calendar days.
- Highest re-entry count: “Our Blues, Our Life,” 28 re-entries.
- Initial-entry mean Momentum Spike Score: 8.788.
- Re-entry mean Momentum Spike Score: 5.259.
- Album re-entry mean momentum: 5.853.
- Single re-entry mean momentum: 4.814.
- Album Comeback Advantage Index: +21.592%.
- Fandom proxy leader: “Our Blues, Our Life,” score 41.132.

## Verification

- 25 automated tests pass.
- Source-result reconciliation passes.
- Local Streamlit health returned `ok`.
- Research PDF: 12 pages.
- Executive summary PDF: 3 pages.
- Both PDFs contain readable text and valid `%PDF` signatures.
- Git working tree is clean and synchronized with public `main`.

## Deployment Status

No public Streamlit Community Cloud URL is claimed. Deployment requires the project owner's Streamlit account authorization and repository deployment setup.

To deploy:

1. Open Streamlit Community Cloud.
2. Sign in with the GitHub account that owns the repository.
3. Select **New app**.
4. Use repository `jhaveriijainesh-prog/south-korea-top50-momentum-analysis`.
5. Use branch `main`.
6. Use entry point `app/Home.py`.
7. Deploy and verify the public health and page rendering.

Only add the dashboard URL here after deployment is successful and verified.

## HR Sharing Recommendations

Share:

1. GitHub repository link.
2. Research paper PDF.
3. Research paper DOCX.
4. Executive summary PDF.
5. Synthetic dataset and README.
6. Streamlit dashboard URL, only after deployment is verified.
