# 📄 Download the full article — PDF

[![Download PDF](https://img.shields.io/badge/Download-PDF-red?style=for-the-badge)](https://github.com/rtmalikian/one-hundred-merges-in-oss-outcomes/raw/main/week10-longitudinal-oss-outcomes.pdf)

**[Click here to download the PDF](https://github.com/rtmalikian/one-hundred-merges-in-oss-outcomes/raw/main/week10-longitudinal-oss-outcomes.pdf)**

One click, no sign-up, no paywall.

# Longitudinal outcomes of sustained open-source contributions: a single-contributor census of 285 pull requests in clinical AI and adjacent software (May to December 2026)

Raphael T. Malikian, MBBS, BSc, family medicine residency, Independent Researcher, Palmdale, California, USA. Email: rtmalikian@gmail.com. ORCID: [0009-0008-4326-4205](https://orcid.org/0009-0008-4326-4205). GitHub: github.com/rtmalikian.

Article page: https://rtmalikian.github.io/one-hundred-merges-in-oss-outcomes/

Zenodo preprint, version 2 published 30 December 2026. Version DOI: [10.5281/zenodo.25814656](https://doi.org/10.5281/zenodo.25814656). All-versions DOI: [10.5281/zenodo.25578070](https://doi.org/10.5281/zenodo.25578070). Record: https://zenodo.org/records/25814656. First Contact. 2026;1(3):522–544. Licence: CC BY 4.0.

## Summary

**Context:** Pull request outcomes are usually studied across many contributors at once. Complete single-contributor records, failures included, are rarely reported.

**Objective:** To describe one contributor's 285 pull requests over 214 days, comparing high-volume and steadier phases at common horizons.

**Method:** Census of all pull requests from a GitHub Search API query (author:rtmalikian, type:pr), 16 December 2026; dataset accompanies the paper for deposit. Outcomes: merged, closed without merge, open. Phase contrasts use cumulative incidence at fixed horizons and repository-clustered bootstrap intervals.

**Results:** Of 285 pull requests in 110 repositories, 102 merged (100 external, 2 own), 73 closed without merge, 110 were open; 58.3% of decided cases merged. The crude decided-case rate rose from 47.5% in Phase 1 (May to July 2026) to 72.5% in Phase 3 (October to December 2026), difference 25.0 points (clustered 95% CI 4.8 to 45.6). At a common 30-day horizon the gap was 11.9 points (60.3% versus 72.2%; CI −22.7 to 37.5); eligible-set day-30 merge incidence was 23.2% versus 47.3%. Repeats merged at 59.5% (72/121) against 55.6% (30/54) for first submissions; after a prior merge in the repository, 73.1% (49/67); after a prior closure, 15.8% (3/19). Seventy-eight of 110 open cases exceeded 90 days, 64 from June 2026.

**Conclusions:** A burst phase was followed by a steadier phase with faster decisions and higher early merge incidence. The gap depends on the horizon, the phases touched almost disjoint repository sets, and one record cannot estimate another contributor's outcomes.

## Key numbers

- Condensed two-column journal version 2: 23 pages, First Contact 2026;1(3):522–544.
- Manuscript source: 15,252 words including references and appendices.
- Version DOI 10.5281/zenodo.25814656; licence CC BY 4.0, open access.

## Files in this repo

- CITATION.cff
- LICENSE
- README.md
- analysis_pipeline.py
- analysis_revision.py
- domain-codebook.md
- domain_classification.csv
- extraction-summary.md
- figures
- index.html
- strobe-checklist.md
- week10-longitudinal-oss-outcomes.md
- week10-longitudinal-oss-outcomes.pdf
- week10_pr_dataset.csv
- figures/figure1-monthly-cohorts.png
- figures/figure2-phase-merge-share.png
- figures/figure3-cumulative-incidence.png
- figures/figure4-cumulative.png

## Citation

Malikian RT. Longitudinal outcomes of sustained open-source contributions: a single-contributor census of 285 pull requests in clinical AI and adjacent software (May to December 2026). First Contact. 2026;1(3):522–544. Preprint. Zenodo. Version DOI: 10.5281/zenodo.25814656. All-versions DOI: 10.5281/zenodo.25578070.

## Version history

- Version 2 (30 December 2026): condensed corrected version; redundant and personal material removed, main text shortened to journal length, two-column journal format. Scientific findings and conclusions unchanged. Version DOI: 10.5281/zenodo.25814656.
- Earlier version DOI: 10.5281/zenodo.25578071.

## Licence

CC BY 4.0. See LICENSE.

---

# Full article text

# Longitudinal outcomes of sustained open-source contributions: a single-contributor census of 285 pull requests in clinical AI and adjacent software (May to December 2026)

**Running head:** Single-contributor pull request census

**Raphael T. Malikian, MBBS, BSc, family medicine residency**

Independent researcher, Palmdale, CA, USA

**Corresponding author:** Raphael T. Malikian, rtmalikian@gmail.com

**ORCID:** 0009-0008-4326-4205

**Article type:** Research Paper (longitudinal observational census of a single contributor's public record)

**Keywords:** open-source software; pull requests; clinical AI; code review; contributor outcomes; competing risks

**Version 2 amendment (30 December 2026):** This version condenses the main text for length. Methods logs, full sensitivity and per-repository tables, and exploratory detail moved verbatim to Appendices B and C after the References, with summaries and pointers retained in the main text and original table numbering retained. No findings, headline numbers, abstract, or conclusions were changed. A blind relevance-and-length pass then removed exploratory main-text material and duplicated framing; findings are unchanged.

## Abstract

**Context:** Pull request outcomes are usually studied across many contributors at once. Complete single-contributor records, failures included, are rarely reported.

**Objective:** To describe one contributor's 285 pull requests over 214 days, comparing high-volume and steadier phases at common horizons.

**Method:** Census of all pull requests from a GitHub Search API query (author:rtmalikian, type:pr), 16 December 2026; dataset accompanies the paper for deposit. Outcomes: merged, closed without merge, open. Phase contrasts use cumulative incidence at fixed horizons and repository-clustered bootstrap intervals.

**Results:** Of 285 pull requests in 110 repositories, 102 merged (100 external, 2 own), 73 closed without merge, 110 were open; 58.3% of decided cases merged. The crude decided-case rate rose from 47.5% in Phase 1 (May to July 2026) to 72.5% in Phase 3 (October to December 2026), difference 25.0 points (clustered 95% CI 4.8 to 45.6). At a common 30-day horizon the gap was 11.9 points (60.3% versus 72.2%; CI −22.7 to 37.5); eligible-set day-30 merge incidence was 23.2% versus 47.3%. Repeats merged at 59.5% (72/121) against 55.6% (30/54) for first submissions; after a prior merge in the repository, 73.1% (49/67); after a prior closure, 15.8% (3/19). Seventy-eight of 110 open cases exceeded 90 days, 64 from June 2026.

**Conclusions:** A burst phase was followed by a steadier phase with faster decisions and higher early merge incidence. The gap depends on the horizon, the phases touched almost disjoint repository sets, and one record cannot estimate another contributor's outcomes.

## 1. Introduction

Clinical AI software is built in the open. The imaging libraries, de-identification tools, vector databases, data standards, and evaluation tools that health AI teams assemble come from public repositories maintained by small teams and reviewed by whoever shows up. Shared data standards make the same point from the data side: the Medical Event Data Standard (MEDS) ecosystem exists so that health AI studies can run on common, inspectable foundations rather than private one-off extracts [1]. A 2026 preprint analysis by Wu and colleagues of AI for healthcare publications reported that 74% of papers still relied on private datasets or shared no code, and that papers using public data with shared code drew about twice the citations of papers doing neither [2]. Shared infrastructure is where reproducibility lives, and pull requests are how outsiders change that infrastructure.

The pull request literature describes the receiving end well. Gousios and colleagues showed that pull-based development gives fast turnaround and that a small set of factors drives both the merge decision and the time to reach it; in their sampled projects, technical reasons accounted for a small minority of rejections [3]. Tsay and colleagues found that maintainers weigh social signals, including the submitter's prior interaction with the project, alongside technical ones, and that heavily commented pull requests are less likely to merge [4]. Casalnuovo and colleagues found that developers preferentially join projects where they have prior social contacts, and that prior social links combined with experience in the project's dominant languages raise initial and cumulative productivity [5].

The setting has also changed since those studies. AI coding agents now author pull requests at scale. Li and colleagues' AIDev preprint captured hundreds of thousands of agent-authored pull requests, with human pull requests in popular repositories merging at 76.8% of all human pull requests (including still-open cases) and agent rates varying widely by agent [14]. A study of 567 Claude Code pull requests found 83.8% of decided cases accepted, below the 91.0% decided-case rate for matched human pull requests by the same authors in the same repositories [15]. Maintainers have responded with varying policies on AI-assisted contributions during the period this record covers. The contributions in this census were produced with AI assistance under the author's direction (Section 2.6), so that norm shift is part of the record's context, not background noise.

What the literature rarely provides is a single contributor followed over time, with every submission counted, including the failures and the ones still waiting. Searches of the pull request outcome literature for this paper (Google Scholar and Crossref queries on single-contributor longitudinal pull request records) returned multi-contributor mining studies and contributor-experience studies, but no complete single-contributor census with a recomputable dataset. That claim is limited to the searches run; it is a statement about what was found, not proof that nothing exists.

That gap matters for clinical AI. The field asks clinicians, founders, and independent builders to contribute to shared tools, then gives them almost no honest base rates. How often does a decided pull request merge? How long does a decision take? Does returning to the same project help? Does a high-volume month pay off, or does it bury the contributor in stale work? This paper answers those questions for one record, in full, with the dataset accompanying the paper so anyone can recompute every number.

The contributions studied here were made as an independent contributor, mostly to medical AI, imaging, retrieval, and agent-infrastructure projects. This paper steps back and studies the whole record as a longitudinal cohort. The overlap is quantified in Section 2.7.

### 1.1 Purpose of the paper

The paper asks four questions:

1. What were the overall outcomes of 285 pull requests over 214 days, counted with explicit denominators?
2. How did outcomes in the early high-volume phase compare with the later steadier phase when both are measured at the same follow-up horizons?
3. How quickly did decisions arrive, for merges and for closures without merge, treating the two as competing outcomes?
4. How did repeat submissions to the same repository compare with first submissions, within phases and by what had happened in that repository before each submission?

The answers are descriptive. One contributor cannot estimate what another contributor would achieve. The value sits in the completeness of the count, in a phase contrast measured on a comparable footing, and in a protocol other contributors can rerun on their own records.

## 2. Methods

### 2.1 Data source and extraction

All data were extracted on 16 December 2026 from the GitHub REST API Search endpoint (`GET /search/issues`), through a throttled client that spaces calls to respect rate limits. The query was `author:rtmalikian type:pr`, sorted by creation date ascending (`sort=created&order=asc`), fetched in three pages of 100, 100, and 85 records (`per_page=100`). A count check returned 285; all three pages agreed on that total; `incomplete_results` was false on every response; and the combined records carried 285 unique identifiers. The extraction instant used for every age and follow-up calculation is 2026-12-16T18:00:00Z.

Population, record fields, and repository-name detail are in Appendix B.

### 2.2 Eligibility and outcome definitions

Eligibility was author-defined, not topic-defined: every pull request authored by the account in the window is included. All 285 records had `draft=false` at extraction, so no draft pull requests are in the cohort; a rerun of this protocol should state a draft rule in advance, and the accompanying code records draft status so future censuses can. Bot-authored pull requests cannot occur under an author query for a human account. Pull requests to archived repositories, if any were archived after submission, remain in the cohort under their extraction-time state. Reopenings were checked in the closure-attribution pass (Section 2.5): none of the 73 closed-unmerged pull requests had a reopen event; 72 of the 73 have exactly one recorded final close, and the remaining case has no close event in its extracted timeline.

A pull request counted as merged when its record carried a merge timestamp. It counted as closed without merge when its state was closed with no merge timestamp. Otherwise it was open at extraction. Decided means merged plus closed without merge. Open pull requests are censored observations: they have not failed, and the paper never counts them as failures. Because decided-case rates condition on a maintainer having engaged at all, they describe only the engaged part of the record: 82 of 285 pull requests sat in 53 repositories that never decided any of the author's pull requests, and those 82 are invisible to every decided-case rate in this paper. Merged-of-all-submissions rates are reported alongside decided-case rates wherever the distinction matters.

External means the repository owner is not the author. Own-repository pull requests (10 of 285, all created in May 2026) are included in cohort totals and reported separately; external-only rates are co-headline results. A first submission is the author's first pull request to that repository in chronological order; every later submission to the same repository is a repeat. For the exposure analysis in Section 3.4, each repeat is further classified by what had happened in that repository before the submission was created: a prior merge already recorded, a prior closure without merge and no prior merge, or all prior submissions still pending.

Why `author_association` was not used as a familiarity measure is explained in Appendix B.

### 2.3 Phases and their provenance

Monthly creation counts show three regimes (Figure 1, Appendix C). Phase 1 runs May to July 2026: 177 pull requests, including 153 in June alone, of which 105 were created on 18 and 19 June. No pull requests were created in August 2026. Phase 2 is September 2026: 12 pull requests, a restart. Phase 3 runs October to December 2026: 96 pull requests at a steadier cadence. December figures cover 1 to 16 December only.

These phases are a post hoc descriptive segmentation: the author had seen outcome summaries at nine earlier weekly censuses in this series before this segmentation was written down, so it is justified as description, not as a pre-registered design (Appendix B).

### 2.4 Analysis

The unit of analysis is the pull request, nested in repositories and in calendar time. Counts and rates about this record are exact census facts and need no interval. Intervals are reported under a superpopulation reading: they describe uncertainty about the process that generated records like these, as if new pull requests could be drawn from the same contributor, projects, and period conditions. That reading is an approximation, and the paper says so where intervals appear.

Proportions carry 95% Wilson score intervals as a familiar reference display. Because pull requests cluster within repositories (the intraclass correlation of the merged indicator across repositories with decided cases is about 0.38), Wilson intervals understate uncertainty for contrasts. Headline contrasts are therefore estimated as differences with repository-cluster bootstrap intervals (4,000 resamples, seed 20261216; the resampling frame is all 110 repositories pooled across phases, resampled with replacement; a phase-stratified frame gives near-identical intervals). Intervals are unadjusted for multiplicity; the paper reports many nested rates, and the contrasts the conclusions rest on are the ones estimated as differences.

Phase comparisons are made at common follow-up horizons. For a horizon of h days, the eligible set is pull requests with at least h days of potential follow-up at extraction. Cumulative incidence of merge by day h and of closure without merge by day h are computed on that eligible set, treating the two outcomes as competing and still-open cases as undecided at h. The merged share among cases decided by day h is reported beside the cumulative incidences. Horizons of 7, 30, and 60 days are reported; Phase 3 has no pull request with 90 days of follow-up (its maximum is 75.1 days), so no 90-day Phase 3 figure exists. Core fields (timestamps, state, comment count) were complete for all 285 records; no values were missing, so no missing-data method was required. Conditional time-to-decision medians and the first/repeat contrasts carry repository-cluster bootstrap intervals computed the same way. Complete-resolution bounds (every open case eventually merges; every open case eventually closes without merge) bracket each phase's final decided-case rate.

Time to decision is calendar time from creation to the final recorded state. It includes author revision time, continuous-integration waits, and any reopen cycles; it is not a pure measure of maintainer responsiveness. Medians computed within outcome groups are conditional on that outcome having occurred by extraction, and are labelled conditional wherever they appear. Open pull request age is extraction time minus creation time; inactivity age (extraction time minus last update) is reported beside it in Section 3.6.

Quartile and small-cell rules are stated in Appendix B.

No regression modelling was attempted: with one contributor and strong phase confounding, a model would dress up description as inference. The reporting follows the STROBE guidance for observational studies where it applies to a record census [16], adapted for software-repository data; a completed checklist accompanies the paper as supplementary material. Section 5 sets out threats to validity in construct, internal, external, and conclusion terms.

### 2.5 Closure attribution and merge-floor validation

Two measurement passes were run on 16 December 2026. First, the issue timeline of each of the 73 closed-unmerged pull requests was extracted (`GET /repos/{owner}/{repo}/issues/{number}/timeline`), and the actor of the final close event was classified as the author, a bot account, or another user. Bot means a GitHub bot-type account; the other-user class includes any project automation accounts registered as users (the three fastest maintainer-side closures landed 2.1, 11.0, and 37.2 minutes after creation, a pattern consistent with automation), so maintainer-side in Section 3.3 means a non-author, non-bot-type actor rather than a verified human maintainer. This separates maintainer-side closures from author self-closures and bot sweeps, which the search record alone cannot do. Second, the same timelines were checked for merge events and for cross-references to merged successor pull requests, as a bound on hidden merges.

Squash merges and rebase merges performed through GitHub do set the merge timestamp, so they are counted here; Section 3.3 bounds the remaining floor error from this record's own timeline evidence (Appendix B).

### 2.6 How the contributions were produced

The pull requests in this census were prepared with AI assistance under the author's direction: AI tools were used to draft code changes, tests, and pull request text, and to implement reviewer requests, with the author reviewing each submission before it was sent and remaining accountable for it. Maintainer policies on AI-assisted contributions varied across the 110 repositories and changed during the record; some repositories welcomed disclosed AI assistance, others restricted it, and the census does not code policy per repository. This production mode is part of what the record measures. A human-only contributor's record could differ, and Section 5 treats the point under external validity.

### 2.7 Relation to earlier papers in this series

Earlier papers in this series analysed domain subsets of this record at earlier census dates; the overlap is detailed in Appendix B.

### 2.8 Deposit and reproducibility

The deposit prepared with this paper contains the 285-row dataset, field-stripped search API responses, the extraction summary, the analysis scripts, the domain codebook and classification, the reporting checklist, and minimised evidence summaries (Appendix B). Availability wording in the declarations is finalised only when the deposit is live.

## 3. Results

### 3.1 The cohort

The census holds 285 pull requests created between 16 May and 16 December 2026, a span of 214 days with no pull requests created in August, across 110 repositories and 96 owners (Table 1). At extraction, 102 (35.8%) had merged, 73 (25.6%) had closed without merge, and 110 (38.6%) were open. Among the 175 decided pull requests, 58.3% merged (Wilson 95% CI 50.9 to 65.3; repository-cluster bootstrap 95% CI 47.0 to 69.3). The clustered intervals for the phase rates are 34.7 to 61.0 for Phase 1 and 55.2 to 87.5 for Phase 3, against the narrower Wilson intervals in Table 1. Restricting to external repositories gives the co-headline rate: 100 of 173 decided external pull requests merged (57.8%; 50.4 to 64.9). The author's own repositories account for 10 pull requests, 2 merged and 8 open; both merges were in May 2026, one of them 29 seconds after creation, so the own-repository decided count is 2 and no percentage is printed for it under the small-cell rule (exact 95% CI for 2 of 2: 15.8 to 100.0).

Table 1. Cohort summary at extraction, 16 December 2026 (extraction instant 2026-12-16T18:00:00Z). Rates are merged share among decided cases (merged plus closed without merge), with 95% Wilson intervals. Decided fraction is decided cases as a share of all pull requests in the row. Percentages are suppressed where the decided denominator is under 10.

| Group | Pull requests | Merged | Closed without merge | Open | Decided fraction, % | Merged of decided, % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| All | 285 | 102 | 73 | 110 | 61.4 | 58.3 (50.9 to 65.3) |
| External repositories | 275 | 100 | 73 | 102 | 62.9 | 57.8 (50.4 to 64.9) |
| Own repositories | 10 | 2 | 0 | 8 | 20.0 | counts only (2 of 2 decided) |
| Phase 1, May to Jul 2026 | 177 | 47 | 52 | 78 | 55.9 | 47.5 (37.9 to 57.2) |
| Phase 2, Sep 2026 | 12 | 5 | 2 | 5 | 58.3 | counts only (5 of 7 decided) |
| Phase 3, Oct to Dec 2026 | 96 | 50 | 19 | 27 | 71.9 | 72.5 (61.0 to 81.6) |
| First submission to a repository | 110 | 30 | 24 | 56 | 49.1 | 55.6 (42.4 to 68.0) |
| Repeat submission | 175 | 72 | 49 | 54 | 69.1 | 59.5 (50.6 to 67.8) |

The record is therefore a clinical-AI-and-adjacent record, not a pure clinical AI record, and the title says so; the domain split is in Appendix C.

June 2026 dominates the record: 153 pull requests, 53.7% of the 214-day total, in a single month, with 105 of them created on 18 and 19 June. October, November, and December together produced 96. The monthly cohorts, Table 2, and Figure 1 are in Appendix C.

### 3.2 The phase contrast on a common footing

The crude decided-case rates are 47.5% in Phase 1 (47 of 99 decided; decided fraction 55.9%; potential follow-up 167.0 to 214.4 days, median 180.5) and 72.5% in Phase 3 (50 of 69; decided fraction 71.9%; follow-up 0.1 to 75.1 days, median 38.2). The crude difference is 25.0 points. Estimated as a difference with repository-clustered uncertainty, it is 25.0 points (cluster bootstrap 95% CI 4.8 to 45.6; 0.9% of resamples at or below zero). Phase 2 (September) merged 5 of 7 decided cases; with seven decided cases its rate cannot be placed, and it is reported as counts only.

The crude contrast compares unequal follow-up windows, and two censoring mechanisms act in opposite directions. First, Phase 1's 78 open cases, if they eventually close without merge, would pull its final rate down; that mechanism works against the headline. Second, merges decide faster than closures (Section 3.3), so a decided pool observed after short follow-up is enriched for merges; Phase 3's decided pool, observed at a median of 38.2 days, is enriched in exactly that way, and that mechanism works for the headline. The net direction cannot be asserted; it has to be measured at common horizons.

Table 3 does that. By day 30, among pull requests with at least 30 days of potential follow-up, cumulative merge incidence was 23.2% in Phase 1 (41 of 177) and 47.3% in Phase 3 (26 of 55); cumulative closure incidence was 15.3% and 18.2%; the still-undecided shares were 61.6% and 34.5%. Among cases decided by day 30, the merged share was 60.3% in Phase 1 (41 of 68; Wilson 95% CI 48.4 to 71.1) and 72.2% in Phase 3 (26 of 36; Wilson 95% CI 56.0 to 84.2), a difference of 11.9 points with a clustered 95% CI of −22.7 to 37.5. By day 60, only 20 Phase 3 pull requests are eligible, and the shares were 53.9% (Phase 1) and 53.3% (Phase 3) on 15 decided Phase 3 cases; that cell is too small to read as convergence, and it is reported so readers can see the eligibility shrink. The honest summary is that Phase 3 decided cases faster and merged a larger share early, and that the early-window gap (about 12 points at 30 days) is smaller and much less precise than the crude 25-point gap.

Table 3. Common-horizon comparison of Phase 1 (May to July 2026) and Phase 3 (October to December 2026). For each horizon, the eligible set is pull requests with at least that much potential follow-up at extraction (16 December 2026). Cumulative incidence is the share of the eligible set reaching each outcome by the horizon. The final column is the merged share among cases decided by the horizon.

| Horizon | Phase | Eligible n | Merged by horizon | Closed without merge by horizon | Cumulative merge incidence, % | Cumulative closure incidence, % | Undecided at horizon, % | Merged share of decided by horizon, % |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7 days | Phase 1 | 177 | 25 | 19 | 14.1 | 10.7 | 75.1 | 56.8 |
| 7 days | Phase 3 | 86 | 37 | 16 | 43.0 | 18.6 | 38.4 | 69.8 |
| 30 days | Phase 1 | 177 | 41 | 27 | 23.2 | 15.3 | 61.6 | 60.3 |
| 30 days | Phase 3 | 55 | 26 | 10 | 47.3 | 18.2 | 34.5 | 72.2 |
| 60 days | Phase 1 | 177 | 41 | 35 | 23.2 | 19.8 | 57.1 | 53.9 |
| 60 days | Phase 3 | 20 | 8 | 7 | 40.0 | 35.0 | 25.0 | 53.3 |

Figure 2. Merged share among decided pull requests by phase: cases decided by extraction (left) and cases decided within 30 days among eligible pull requests (right), with 95% Wilson intervals. The Phase 3 minus Phase 1 differences with repository-cluster bootstrap intervals are +25.0 points (95% CI 4.8 to 45.6) and +11.9 points (−22.7 to 37.5). Phase 2 has seven decided cases; no bar is drawn for it.

![](figures/figure2-phase-merge-share.png)

Complete-resolution bounds show what censoring could still do. Phase 1's final decided-case rate must lie between 26.6% (all 78 open cases close without merge) and 70.6% (all merge). Phase 3's must lie between 52.1% and 80.2%. The bounds overlap, so even the ordering of the final rates is not yet fixed by the data. Two calibrations keep the bounds honest. First, only 4 of Phase 3's 27 open cases closing without merge would make the two crude Wilson intervals touch, so the crude contrast is fragile to a handful of resolutions. Second, a pessimistic late-decider scenario points the other way: Phase 1 cases decided after day 60 split 6 merged to 17 closed. Applying that split to every open case in both phases, Phase 3's final rate would be about 59.4% and Phase 1's final rate about 38.0%, a final-versus-final gap of about 21 points; the scenario is pessimistic for Phase 3 because it applies a late-decider split to all 27 of its open cases, including December cases only days old that may yet decide early. The merged share of all submissions, which needs no decided denominator, was 26.6% in Phase 1 and 52.1% in Phase 3, a difference of 25.5 points (Newcombe 95% CI 13.4 to 36.9; clustered 6.6 to 42.2).

Regrouping sensitivities (Table 4, Appendix C) show the direction does not depend on one boundary choice. June alone against Phase 3: 47.2% against 72.5%. Phase 1 against October to November only: 47.5% against 69.6% (39 of 56). External repositories only: 46.4% (45 of 97) against 72.5%. Phase 3 excluding December: 69.6%. September pooled with Phase 3: 72.4% (55 of 76); pooled with Phase 1: 49.1% (52 of 106). Every regrouping keeps a gap of 20 points or more on the crude decided-case estimand, and every Newcombe difference interval in Table 4 excludes zero; the common-horizon estimand in Table 3 remains the comparable one, and its gap is smaller.

The repository sets barely overlap, and that fact belongs beside every version of the contrast. Phase 1 touched 74 repositories; Phase 3 touched 35; only 4 repositories appear in both phases, and only 2 of those (Project-MONAI/MONAI and sunlabuiuc/PyHealth) have decided cases in both. Ten of Phase 3's 96 pull requests went to Phase 1 repositories; 69 of the 74 Phase 1 repositories were never revisited after Phase 1, and the other 5 were revisited in September or Phase 3. Phase 3 pull requests to repositories absent from Phase 1 merged 44 of 63 decided cases (69.8%), so the gain is not explained by a return to friendly repositories. A within-repository phase comparison is essentially impossible in this record; the contrast measures a whole practice change, repository selection included, across near-disjoint repository sets.

Censoring is also informative. Of Phase 1's 78 open cases, 65 sit in repositories that never decided any of the author's pull requests. Those repositories may never decide them, so Phase 1's final rate may stay close to its current value for reasons that have nothing to do with pull request quality. The bounds and scenarios above should be read with that in mind.

### 3.3 Time to decision, and who closed what

Cumulative incidence by phase is shown in Figure 3. Phase 3 reached decisions much faster: by day 7, on the Table 3 eligible-set definition, 43.0% of eligible Phase 3 pull requests had merged and 18.6% had closed without merge, against 14.1% and 10.7% in Phase 1; the Aalen-Johansen curves in Figure 3 read 45.3% and 17.2% for Phase 3 at day 7, for the reason given in Section 2.4. By day 30 the undecided share was 34.5% in Phase 3 against 61.6% in Phase 1. Speed of decision, in both directions, is the clearest phase difference in the record.

Figure 3. Cumulative incidence of merge and of closure without merge by days since creation, Phase 1 (n = 177) and Phase 3 (n = 96), Aalen-Johansen estimates with still-open pull requests censored at extraction. At 30 days the estimates are 23.2% merged and 15.3% closed in Phase 1, and 51.8% merged and 19.5% closed in Phase 3; Table 3 gives the eligible-set proportions. Phase 1 curves run to its last event at 159.2 days; Phase 3 follow-up ends at 75.1 days and its last event is at 65.0 days, with numbers at risk in Phase 3 of 96 at day 0, 19 at day 30, and 5 at day 60, and the segment beyond day 60 is dashed.

![](figures/figure3-cumulative-incidence.png)

Conditional medians describe the cases that reached each outcome by extraction, and they are labelled conditional because they exclude every still-open case. Among the 102 merged pull requests, median calendar time to merge was 2.6 days (interquartile range 0.5 to 10.2; mean 12.4; repository-cluster bootstrap 95% CI for the median 1.2 to 6.3 days). Thirty-five merges (34.3%) landed within one day (strictly under 1.0 days; no case sits exactly on the boundary), 72 (70.6%) within seven days, and 93 (91.2%) within 30 days; the slowest took 159.2 days. Among the 73 closures without merge, the conditional median was 7.0 days (interquartile range 0.6 to 55.4; mean 31.5; clustered 95% CI 0.9 to 32.4 days); 27 (37.0%) closed within one day, 36 (49.3%) within seven days, 47 (64.4%) within 30 days, 17 took longer than 60 days, and the slowest took 130.8 days.

Stratified by phase, the pooled picture changes. In Phase 1, conditional medians were 6.6 days to merge (clustered 95% CI 1.5 to 10.4) and 19.6 days to closure without merge (4.8 to 55.9). In Phase 3 they were 1.5 days to merge (0.4 to 3.0) and 0.9 days to closure (0.5 to 6.6): the Phase 3 point medians put closures faster than merges, but the intervals overlap widely and the closure median rests on 19 cases, so the ordering within Phase 3 is imprecise even though both Phase 3 medians sit far below their Phase 1 counterparts. The pooled "closures take longer" pattern is a Phase 1 phenomenon, carried by slow Phase 1 closures (25 of 52 took over 30 days) that Phase 3, with at most 75.1 days of follow-up, has had little time to produce. Any statement about closure speed in this record is phase-specific.

Closure attribution (Section 2.5) splits the 73 closures without merge by who closed them: 58 by another user (maintainer-side), 9 by the author, 5 by bot accounts, and 1 with no actor recorded. "Closed without merge" in this paper therefore means mostly a maintainer-side decision, with a small author-withdrawal component concentrated in Phase 1 (detail in Appendix C). The timeline check found no merge events on any of the 73 closed-unmerged pull requests and no reopen events; at most 3 of 73 closures are known supersessions by the author's own merged successor (Appendix C).

### 3.4 First submissions, repeat submissions, and prior outcomes

Pooled across the record, first submissions merged 30 of 54 decided cases (55.6%) and repeat submissions 72 of 121 (59.5%), a difference of 3.9 points (repository-cluster bootstrap 95% CI −10.9 to 18.7; Newcombe −11.4 to 19.5). The pooled comparison mixes two phases with different compositions, so Table 5 stratifies it. In Phase 1, first submissions merged 50.0% (17 of 34) and repeats 46.2% (30 of 65), a repeat-minus-first difference of −3.8 points (clustered 95% CI −24.1 to 17.6). In Phase 3, first submissions merged 60.0% (9 of 15) and repeats 75.9% (41 of 54), a difference of +15.9 points (−9.7 to 45.5). Open shares differ sharply: 50.9% of first submissions (56 of 110) were still open at extraction, against 30.9% of repeats (54 of 175), so decided-case rates compare differently censored groups; on a merged-of-all-submissions denominator the pooled rates are 27.3% for first submissions and 41.1% for repeats.

The exposure split is more informative than submission order alone. Classifying each repeat by what had happened in that repository before it was created: repeats submitted after a prior merge in the same repository merged 73.1% of decided cases (49 of 67; decided fraction 85.9%); repeats whose prior submissions were all still pending merged 57.1% (20 of 35); repeats submitted after a prior closure without merge and no prior merge merged 15.8% (3 of 19). The after-merge minus after-closure difference is +57.3 points (clustered 95% CI 36.9 to 78.5); the after-merge minus prior-pending difference is +16.0 points (−6.9 to 45.6). Seventy-one repeats were submitted while every prior pull request to that repository was still undecided, a direct consequence of the June burst submitting in parallel, so for those cases no familiarity mechanism based on feedback could have operated yet.

Repeat status is partly post-outcome selection: a contributor returns to repositories that merged his work and stops returning to repositories that closed it, so the repeat group is enriched for receptive repositories by construction. The exposure gradient (73.1% after a merge, 15.8% after a closure) is consistent with that selection, with a familiarity effect, and with repository-level receptiveness persisting over time; this record cannot separate the three. What the record does not show is a pooled repeat advantage: the pooled difference is small, and in Phase 1 repeats merged slightly less often than first submissions. First submissions in Phase 3 merged 60.0% of decided cases, so Phase 3's improvement was present in first submissions to new repositories as well as in repeats.

Table 5. First and repeat submissions by phase and by prior outcome in the same repository, at extraction, 16 December 2026. Rates are merged share among decided cases with 95% Wilson intervals; difference intervals for the pooled, phase-stratified, and exposure contrasts are given in the text. Exposure classifies each repeat by the state of the author's prior pull requests in that repository at the moment the repeat was created.

| Group | Pull requests | Merged | Closed without merge | Open | Decided fraction, % | Merged of decided, % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| First submission, pooled | 110 | 30 | 24 | 56 | 49.1 | 55.6 (42.4 to 68.0) |
| Repeat submission, pooled | 175 | 72 | 49 | 54 | 69.1 | 59.5 (50.6 to 67.8) |
| Phase 1 first | 74 | 17 | 17 | 40 | 45.9 | 50.0 (34.1 to 65.9) |
| Phase 1 repeat | 103 | 30 | 35 | 38 | 63.1 | 46.2 (34.6 to 58.1) |
| Phase 3 first | 28 | 9 | 6 | 13 | 53.6 | 60.0 (35.7 to 80.2) |
| Phase 3 repeat | 68 | 41 | 13 | 14 | 79.4 | 75.9 (63.1 to 85.4) |
| Repeat after prior merge | 78 | 49 | 18 | 11 | 85.9 | 73.1 (61.5 to 82.3) |
| Repeat, prior submissions pending | 71 | 20 | 15 | 36 | 49.3 | 57.1 (40.9 to 72.0) |
| Repeat after prior closure, no prior merge | 26 | 3 | 16 | 7 | 73.1 | 15.8 (5.5 to 37.6) |

### 3.5 Concentration, repository tiers, and repository base rates

Concentration is stark. Twenty-four of 110 repositories (22%) received five or more pull requests; they hold 168 of 285 submissions (58.9%) and produced 74 of 102 merges (73%). Sixty-eight repositories received exactly one pull request each; 13 of those merged. Only 38 of 110 repositories (34.5%) ever merged one of the author's pull requests. The 72 repositories with no merge split into two different groups: 53 never decided any of the author's pull requests (82 pull requests, all still open), and 19 decided at least one case and merged none. The most-merged repositories by count were PyHealth and claude-mem (8 merges each), then MONAI, Synthea, medsci-skills, and lumose (6 each); these are volume counts, not rates, and the repositories with the most merges are largely the repositories with the most submissions.

Tier rates are reported as description: the 1-pull-request tier merged 59.1% of decided cases (13 of 22), the 2-to-4 tier 53.6% (15 of 28), and the 5-or-more tier 59.2% (74 of 125); depth in this record bought volume of merges and decisions, not a demonstrably higher decided-case rate (Table 6, Appendix C). Repository base rates and change size are also in Appendix C: the author's merged share of all his submissions to the 24 high-volume repositories was 44.0% (74 of 168), against 65.6% merged among all pull requests created in those repositories in the window, and the comparison is crude. Phase 3 decided cases were larger than Phase 1 decided cases (median additions 102 lines against 13), so size does not explain Phase 3's faster decisions.

### 3.6 The open backlog

At extraction, 110 pull requests were open. Median age since creation was 180.2 days pooled, but the pooled figure mixes two cohorts: Phase 1 opens had a median age of 181.0 days and Phase 3 opens 32.7 days. Seventy-eight of 110 open pull requests were older than 90 days and 64 older than 180 days; all 78 are Phase 1 cases, 64 of them created in June 2026, 10 in May, and 4 in July. An age over 90 days is attainable only by Phase 1 cases at this extraction date (Phase 3's maximum possible age is 75.1 days), so the stale-backlog comparison across phases is partly true by construction. By last activity rather than creation, 74 open pull requests had been inactive for over 90 days and 50 for over 180 days (median inactivity age 173.2 days), so most of the old backlog is also untouched, not actively reviewed. Figure 4 shows the cumulative record: 285 opened, 102 merged, 73 closed without merge, leaving 110 open; the gap between the opened and merged curves at extraction is 183 pull requests, of which 110 are open and 73 are decided closures.

Figure 4. Cumulative pull requests opened, merged, and closed without merge, by calendar date. Openings spike in June; merges flatten across August, when no pull requests were created.

![](figures/figure4-cumulative.png)

Attribution for the backlog, on both the contributor and maintainer sides, is in Appendix C; 65 of the 78 open Phase 1 cases sit in repositories that never decided any of the author's pull requests, including 10 in a single repository.

Exploratory conversation-comment analysis is in Appendix C.

## 4. Discussion

Three findings carry the paper, each stated at the strength the data support. First, the phase contrast: the crude decided-case gap was 25.0 points, and at a common 30-day horizon it was 11.9 points, with eligible-set cumulative merge incidence by day 30 of 23.2% against 47.3%. Second, the time structure: Phase 3 decided cases in both directions far faster than Phase 1, and the pooled impression that closures drift is a Phase 1 pattern, not a general property of closures in this record. Third, the backlog: one burst month left 78 pull requests open past 90 days, 64 of them from June 2026, most sitting in repositories that never decided any of the author's work.

What changed between the phases cannot be decomposed by this record. The observable differences are volume (153 pull requests in June against 23 to 39 per month in Phase 3), repository mix (near-disjoint sets; 28 of Phase 3's 35 repositories were new to the record, and 3 more had first appeared in September), repeat share (78.3% of Phase 3 decided cases were repeats, against 65.7% in Phase 1), and decision speed. The improvement was already present in September's small restart cohort and in Phase 3 first submissions to new repositories (60.0% of decided cases), which fits changed targeting and allocation at least as well as accumulated skill. The step change in September, the near-disjoint repository sets, and the absence of a pooled repeat advantage together mean the record supports a descriptive claim (outcomes differed between the phases, by an amount that depends on the horizon) and a set of labelled hypotheses (better targeting, learning, allocation to responsive repositories, changing maintainer norms around AI-assisted contributions), not a mechanism. Readers who want the mechanism need a design with measured practice variables; Section 6.1 lists what to collect.

The repeat-submission results need the same care. Tsay and colleagues found social connection to maintainers was associated with contribution acceptance [4], and Casalnuovo and colleagues found that prior social links combined with dominant-language experience raised productivity [5]. This census measures submission order, not social connection: prior interaction through issues and discussion comments is unmeasured, and 71 repeats were submitted before any prior feedback existed. The exposure gradient found here (73.1% merged after a prior merge in the repository, 15.8% after a prior closure) is what persistent repository receptiveness plus contributor allocation would produce even with no familiarity effect at all, because the author kept submitting where merges happened. The Phase 1 pattern (repeats 46.2%, first submissions 50.0%) shows repeat submission by itself bought nothing during the burst. The defensible reading is narrow: in this record, the informative variable was what had already happened in the repository, not the mere fact of returning.

Time to decision deserves more weight than it usually gets, and this record shows why phase matters to it. Zhang and colleagues found first response time the dominant latency factor when comments exist [12], and Yu and colleagues found comment count the best single latency predictor [11]. Here, Phase 3's fast decisions in both directions (conditional medians 1.5 days to merge and 0.9 days to closure, with wide and overlapping clustered intervals; Section 3.3) look like engagement: projects that responded, responded quickly. Phase 1's slow closures (conditional median 19.6 days; 25 of 52 over 30 days) look like queues that never engaged, and 65 of its 78 open cases sit in repositories that never decided anything. Quasi-contributor research shows that non-acceptance demotivates contributors and that duplicated or superseded work is a leading reason for non-acceptance [18]. Every month a June pull request sat open, its chance of colliding with someone else's fix grew; the timeline check found 12 closures cross-referencing someone else's merged successor, consistent with that collision pattern without proving it case by case.

Practice implications for contributors and maintainers, with their costs, are set out in Appendix C.

Merge counts measure acceptance decisions. They do not measure code quality, clinical value, or downstream use, and nothing in this paper should be read as ranking the 110 projects or their maintainers. A repository that merged none of the author's pull requests may have been protecting its users from changes it had no capacity to review; a repository that merged all of them may merge most things. The base-rate comparison in Section 3.5 makes the same point numerically: the author's merged share runs below most of these repositories' overall norms, because external contributors sit in a different part of the queue than maintainers' own work.

Who is missing from this record (maintainers, fellow contributors, and first-time contributors) is discussed in Appendix C; Section 5.3 states the external-validity consequence.

## 5. Threats to validity

### 5.1 Construct validity

The merged indicator is a merge timestamp, which captures merges performed through GitHub, including squash and rebase merges. It misses changes landed outside the pull request flow and counts maintainer re-implementations as closures without merge. The timeline validation bounds the first error as small in this record (no merge events on closed cases; 3 known supersessions by the author's own merged successor) and treats re-implementation as a different construct, reported rather than hidden. "Closed without merge" mixes maintainer-side closures (58), author self-closures (9), bot closures (5), and one unattributed closure; the paper reports the split and does not use rejection language without it. Conversation comment counts exclude review comments and include author and bot comments; Appendix C draws no directional conclusion from them. Domain classification is single-coder and author-coded; it is used only to scope the title's claim, with the codebook accompanying the paper. Post-merge reverts were not measured, so the merged indicator records acceptance at extraction, not survival in the codebase. Time to decision is calendar time to final state, including author revision time; it is not maintainer responsiveness, and the paper does not present it as such.

### 5.2 Internal validity

The phase contrast is confounded by everything that changed with time: volume, repository selection, repeat share, the author's circumstances, and maintainer norms around AI-assisted contributions during 2026. Follow-up differs by phase, and censoring is informative (65 of 78 open Phase 1 cases in never-deciding repositories). The common-horizon analysis, bounds, tipping point, and regrouping sensitivities in Section 3.2 address the follow-up component; they cannot address selection, because the repository sets are near-disjoint and no within-repository comparison is possible. Phase boundaries are post hoc, set by an author who had seen nine earlier outcome summaries; the August structural break and the regrouping sensitivities limit, but do not remove, the risk that boundaries flatter the contrast. Four same-repository duplicate-title pairs in the dataset (two in one repository, one each in two others) are correlated resubmissions rather than independent cases; they are retained as submitted, and the repository-clustered intervals partly absorb their correlation. Repeat status is partly post-outcome selection, addressed by the exposure split in Section 3.4 and by refusing a familiarity interpretation. Repository tiers condition on realised volume and are labelled exploratory. Clustering by repository (ICC about 0.38) and by time (105 pull requests on two June days) is addressed with clustered bootstrap intervals for headline contrasts; period-level variation in a single series cannot be interval-estimated at pull request level, and the paper's intervals should be read with that limit.

### 5.3 External validity

This is one contributor, self-selected into projects he judged promising, contributing with AI assistance to clinical AI and adjacent software during a specific 214-day window (16 May to 16 December 2026, August empty) when AI-contribution norms were shifting. Rates here do not transfer to other contributors, to human-only contribution, to other domains, or to other periods without argument. The repository base-rate comparison (Section 3.5) shows the author's outcomes differ from the same repositories' overall norms, which is itself evidence against treating these rates as project properties. The transferable product is the protocol: explicit denominators, common-horizon contrasts, closure attribution, and a recomputable dataset, which any contributor can rerun.

### 5.4 Conclusion validity

The conclusions rest on two estimated differences (crude and 30-day landmark), each with clustered intervals, and on cumulative incidences that need no interval to be exact about this record. The crude difference survives clustered uncertainty; the landmark difference does not exclude zero, and the paper says so in the abstract. Small cells are suppressed under the stated rule. Multiplicity is unadjusted; with many nested rates reported, some interval will exclude a value by chance, and the paper's claims are tied to the pre-stated research questions rather than to whichever cell looks strongest. The backlog counts are exact census facts.

### 5.5 Author position

The author is the subject, the analyst, and a beneficiary of favourable readings of this record: a strong contribution record supports his professional applications. That position creates specific bias pathways. Prior looks: nine earlier weekly censuses in this series reported outcome summaries before this analysis, so hypotheses and phase boundaries were formed with outcome knowledge. Analytic choice: denominators, horizons, and regroupings were chosen by the author; the mitigations are that the dataset accompanies the paper in full, the monthly table permits regrouping, sensitivities are reported for the choices that matter, and this manuscript passed structured pre-submission review by reviewers tasked with attacking exactly these choices (declarations). Unlogged process changes: steady-phase practices were not measured variables, and no finding rests on them. Career-timeline confounding: the observable facts are an August pause with no submissions and a September restart, and cadence changes in the record partly reflect life circumstances alongside strategy. Milestone selection: the 100-merge milestone that prompted this paper's timing is a round number in the author's own record; the census date was set by the series schedule, and the milestone is reported as an event in the record, not as evidence.

## 6. Conclusions

Over 214 days and 285 pull requests, this contributor's decided-case merge rate was 58.3% (102 of 175; 100 merges in external repositories, 2 in his own). A high-volume burst phase (177 pull requests, May to July 2026) merged 47.5% of decided cases; a steadier phase (96 pull requests, October to December 2026) merged 72.5% on the crude estimand, a difference of 25.0 points (clustered 95% CI 4.8 to 45.6). At a common 30-day horizon the gap was 11.9 points (60.3% against 72.2%; clustered CI −22.7 to 37.5), and eligible-set cumulative merge incidence by day 30 was 23.2% against 47.3%. Decisions arrived far faster in the steady phase in both directions. Repeat submissions showed no pooled advantage over first submissions (59.5% against 55.6%); what tracked outcomes was the prior history in the repository (73.1% merged after a prior merge, 15.8% after a prior closure). Twenty-four of 110 repositories (22%) produced 74 of 102 merges (73%), and 78 of 110 open pull requests were older than 90 days, 64 of them created in June 2026.

The record supports three statements and no stronger ones. First, in this record, a burst strategy produced breadth and a durable backlog, and a steadier, narrower practice was accompanied by faster decisions and higher early merge incidence. Second, the size of the improvement depends on the horizon and on repository selection, and any single-number summary of it misleads. Third, a contributor who counts decided cases, decision speed, and backlog age on a common footing can see these patterns in their own record while there is still time to act on them. The dataset and protocol accompany this paper so the next contributor can do better than this record, and prove it.

### 6.1 Future work

Four extensions follow directly (change-level variables, backlog follow-up, quarterly repetition, and a multi-contributor panel); they are set out in Appendix C.

## Statements and Declarations

**Funding:** None. This work received no external funding.

**Competing interests:** The author is the subject of this study, its analyst, and a beneficiary of favourable readings of the record (Section 5.5). He has no industry affiliations; that absence of industry interest does not remove the self-study interest stated there.

**Ethics and governance:** This study analyses the author's own public contribution record. Data were obtained through GitHub's official API under its terms of service, limited to public pull request metadata. The author is the sole human subject; no patient data, private communications, or non-public information were used. No individual maintainer or reviewer is named or profiled in the paper or the deposit; maintainer actions enter only as aggregate outcome and closer-class counts. Repositories are named only as the public venues of the author's own submissions, with the qualifiers in Appendix A. The author, as sole subject, consented to the analysis of his own public record. Formal ethics approval was not sought because the study involves no intervention, no private data, and no subjects other than the author analysing his own public record; the governance basis is stated here so readers can judge it. Mining GitHub data carries known governance and validity cautions [17]; the minimised deposit (Section 2.8) and the correction route in Appendix A are this paper's response.

**Author position and framing:** The author is a healthcare founder and operator who bootstrapped and ran a direct primary care clinic as chief executive, and now builds clinical AI. He is not currently licensed or practising medicine, and nothing in this paper is medical advice.

**Data availability:** The dataset (285 rows), field-stripped API responses, extraction summary, analysis scripts, figure code, domain codebook and classification, minimised evidence summaries (closure attribution without closer logins, repository base rates, pull request size), and reporting checklist accompany this paper. Repository DOIs and URLs are inserted at deposit and verified live before submission; no availability claim in the submitted version rests on a deposit that does not yet exist. The GitHub API query, extraction instant, and outcome definitions in Section 2 are sufficient to reproduce the census, subject to later changes in the live record. The author's manuscript, dataset compilation, and analysis are licensed CC BY 4.0; underlying pull request metadata remains subject to GitHub's terms and the rights of the projects and people who produced it.

**Pre-submission peer review:** The draft received structured multi-agent pre-submission peer review. The human author reviewed every comment and is accountable for the final text. This was pre-submission review arranged by the author. It was not journal peer review and not external peer review.

**Author contributions:** Raphael T. Malikian conceived the study, extracted and analysed the data, and wrote the manuscript. AI assistance is declared below.

## Acknowledgements

The author thanks the maintainers and reviewers of the 110 repositories in this census for the review labour behind every decision recorded here, including the closures without merge and the pull requests still awaiting a decision. Their work made this record, and this paper, possible. Errors in counting or interpretation are the author's.

## Declaration of generative AI and AI-assisted technologies in the writing process

An AI assistant (Muse, Meta) was used for literature searching, drafting support, and editing. Data extraction and analysis were scripted in Python (Section 2.1); the AI assistant supported writing and checking the extraction and analysis code, and the author verified the extracted counts against the API responses. The author reviewed the full text, checked the numbers against the accompanying dataset, and takes full responsibility for the content.

## References

1. McDermott MBA, Steinberg E, Fries JA, et al. MEDS: an emerging data standard and ecosystem for health AI research. NEJM AI. 2026;3(6). doi:10.1056/AIra2501253
2. Wu J, Wu Z, Sun J. Bridging the reproducibility divide: open source software's role in standardizing healthcare AI. arXiv:2603.03367 [preprint]. 2026.
3. Gousios G, Pinzger M, van Deursen A. An exploratory study of the pull-based software development model. In: Proceedings of the 36th International Conference on Software Engineering (ICSE 2014). New York: ACM; 2014. p. 345-355. doi:10.1145/2568225.2568260
4. Tsay J, Dabbish L, Herbsleb J. Influence of social and technical factors for evaluating contribution in GitHub. In: Proceedings of the 36th International Conference on Software Engineering (ICSE 2014). New York: ACM; 2014. p. 356-366. doi:10.1145/2568225.2568315
5. Casalnuovo C, Vasilescu B, Devanbu P, Filkov V. Developer onboarding in GitHub: the role of prior social links and language experience. In: Proceedings of the 2015 10th Joint Meeting on Foundations of Software Engineering (ESEC/FSE 2015). New York: ACM; 2015. p. 817-828. doi:10.1145/2786805.2786854
6. Steinmacher I, Silva MAG, Gerosa MA, Redmiles DF. A systematic literature review on the barriers faced by newcomers to open source software projects. Inf Softw Technol. 2015;59:67-85. doi:10.1016/j.infsof.2014.11.001
7. Pinto G, Steinmacher I, Gerosa MA. More common than you think: an in-depth study of casual contributors. In: Proceedings of the 23rd International Conference on Software Analysis, Evolution, and Reengineering (SANER 2016). Piscataway: IEEE; 2016. p. 112-123. doi:10.1109/SANER.2016.68
8. Bacchelli A, Bird C. Expectations, outcomes, and challenges of modern code review. In: Proceedings of the 35th International Conference on Software Engineering (ICSE 2013). Piscataway: IEEE; 2013. p. 712-721. doi:10.1109/ICSE.2013.6606617
9. Dabbish L, Stuart C, Tsay J, Herbsleb J. Social coding in GitHub: transparency and collaboration in an open software repository. In: Proceedings of the ACM 2012 Conference on Computer Supported Cooperative Work (CSCW 2012). New York: ACM; 2012. p. 1277-1286. doi:10.1145/2145204.2145396
10. Gousios G, Storey MA, Bacchelli A. Work practices and challenges in pull-based development: the contributor's perspective. In: Proceedings of the 38th International Conference on Software Engineering (ICSE 2016). New York: ACM; 2016. p. 285-296. doi:10.1145/2884781.2884826
11. Yu Y, Wang H, Filkov V, Devanbu P, Vasilescu B. Wait for it: determinants of pull request evaluation latency on GitHub. In: Proceedings of the 12th Working Conference on Mining Software Repositories (MSR 2015). Piscataway: IEEE; 2015. p. 367-371. doi:10.1109/MSR.2015.42
12. Zhang X, Yu Y, Wang T, Rastogi A, Wang H. Pull request latency explained: an empirical overview. Empir Softw Eng. 2022;27(6):126. doi:10.1007/s10664-022-10143-4
13. Rigby PC, Bird C. Convergent contemporary software peer review practices. In: Proceedings of the 2013 9th Joint Meeting on Foundations of Software Engineering (ESEC/FSE 2013). New York: ACM; 2013. p. 202-212. doi:10.1145/2491411.2491444
14. Li H, Zhang H, Hassan AE. The rise of AI teammates in software engineering (SE) 3.0: how autonomous coding agents are reshaping software engineering. arXiv:2507.15003 [preprint]. 2025.
15. Watanabe M, Li H, Kashiwa Y, Reid B, Iida H, Hassan AE. On the use of agentic coding: an empirical study of pull requests on GitHub. ACM Trans Softw Eng Methodol. 2026;35(10):314. doi:10.1145/3798166
16. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP; STROBE Initiative. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
17. Kalliamvakou E, Gousios G, Blincoe K, Singer L, German DM, Damian D. The promises and perils of mining GitHub. In: Proceedings of the 11th Working Conference on Mining Software Repositories (MSR 2014). New York: ACM; 2014. p. 92-101. doi:10.1145/2597073.2597074
18. Steinmacher I, Pinto G, Wiese IS, Gerosa MA. Almost there: a study on quasi-contributors in open source software projects. In: Proceedings of the 40th International Conference on Software Engineering (ICSE 2018). New York: ACM; 2018. p. 256-266. doi:10.1145/3180155.3180208
19. Mockus A, Fielding RT, Herbsleb JD. Two case studies of open source software development: Apache and Mozilla. ACM Trans Softw Eng Methodol. 2002;11(3):309-346. doi:10.1145/567793.567795
20. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi:10.1080/01621459.1927.10502953

## Appendix A. Repository detail

Table A1 lists every repository with five or more of the author's pull requests in the census, with outcomes at extraction. Read it with the following qualifiers, which apply to every row. The counts are one contributor's outcomes at one instant (16 December 2026); states will have changed since. Open does not mean ignored: an open pull request may be under active review, awaiting the author's revision, queued behind other work, blocked on continuous-integration checks or an unsigned contributor licence agreement, duplicated by other work, or submitted without the prior issue discussion a project requires, and review states are not in this dataset. Merge counts are a floor (Section 3.3). Rows with many June 2026 submissions reflect the author's burst strategy, submitting before fit was established; that context belongs to the contributor, not to the project. Nothing in the table ranks projects or maintainers. Corrections are welcome: contact the corresponding author (rtmalikian@gmail.com) and the accompanying dataset will be amended with a dated note.

Table A1. Repositories with five or more of the author's pull requests, outcomes at extraction, 16 December 2026. Inclusion rule: five or more pull requests in the census. Sorted by pull request count descending, then alphabetically. Full 285-row dataset accompanies the paper.

| Repository | Pull requests | Merged | Closed without merge | Open |
| --- | ---: | ---: | ---: | ---: |
| chroma-core/chroma | 11 | 0 | 0 | 11 |
| sunlabuiuc/PyHealth | 10 | 8 | 1 | 1 |
| Mintplex-Labs/anything-llm | 9 | 5 | 4 | 0 |
| Project-MONAI/MONAI | 9 | 6 | 2 | 1 |
| fedbiomed/fedbiomed | 8 | 3 | 5 | 0 |
| huggingface/sentence-transformers | 8 | 3 | 4 | 1 |
| qdrant/qdrant | 8 | 1 | 6 | 1 |
| thedotmack/claude-mem | 8 | 8 | 0 | 0 |
| beda-software/fhir-py | 7 | 0 | 0 | 7 |
| future-agi/future-agi | 7 | 1 | 6 | 0 |
| maziyarpanahi/openmed | 7 | 3 | 4 | 0 |
| medplum/medplum | 7 | 3 | 4 | 0 |
| neuml/txtai | 7 | 5 | 1 | 1 |
| synthetichealth/synthea | 7 | 6 | 0 | 1 |
| allenai/scispacy | 6 | 0 | 0 | 6 |
| Aperivue/medsci-skills | 6 | 6 | 0 | 0 |
| deepchem/deepchem | 6 | 0 | 0 | 6 |
| lancedb/lancedb | 6 | 4 | 1 | 1 |
| lumose-health/lumose | 6 | 6 | 0 | 0 |
| Graphify-Labs/graphify | 5 | 0 | 4 | 1 |
| HKUDS/LightRAG | 5 | 3 | 2 | 0 |
| milvus-io/pymilvus | 5 | 3 | 0 | 2 |
| OHDSI/CommonDataModel | 5 | 0 | 4 | 1 |
| qdrant/qdrant-client | 5 | 0 | 3 | 2 |

Table A2 gives the same-window repository base rates discussed in Section 3.5. Repository totals count every pull request created in the repository between 16 May and 16 December 2026, including maintainers' and bots' pull requests and including the author's; the merged share uses all created pull requests as the denominator, so still-open cases lower it. The author's columns use the same merged-of-all denominator for comparability. These figures describe each project's overall flow, not a quality ranking, and the same qualifiers as Table A1 apply. Author shares rest on 5 to 11 submissions; the counts beside each percentage are the form to quote.

Table A2. Repository base rates, 16 May to 16 December 2026, extracted 16 December 2026. Repository merged share is merged pull requests as a share of all pull requests created in the window. Author merged share uses the author's submissions to that repository on the same denominator.

| Repository | Repository pull requests created | Repository merged | Repository merged share, % | Author pull requests | Author merged | Author merged share, % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Aperivue/medsci-skills | 755 | 749 | 99.2 | 6 | 6 | 100.0 |
| Graphify-Labs/graphify | 3031 | 94 | 3.1 | 5 | 0 | 0.0 |
| HKUDS/LightRAG | 1675 | 1405 | 83.9 | 5 | 3 | 60.0 |
| Mintplex-Labs/anything-llm | 991 | 714 | 72.0 | 9 | 5 | 55.6 |
| OHDSI/CommonDataModel | 38 | 15 | 39.5 | 5 | 0 | 0.0 |
| Project-MONAI/MONAI | 400 | 203 | 50.8 | 9 | 6 | 66.7 |
| allenai/scispacy | 37 | 0 | 0.0 | 6 | 0 | 0.0 |
| beda-software/fhir-py | 35 | 19 | 54.3 | 7 | 0 | 0.0 |
| chroma-core/chroma | 850 | 336 | 39.5 | 11 | 0 | 0.0 |
| deepchem/deepchem | 252 | 15 | 6.0 | 6 | 0 | 0.0 |
| fedbiomed/fedbiomed | 155 | 111 | 71.6 | 8 | 3 | 37.5 |
| future-agi/future-agi | 7873 | 5099 | 64.8 | 7 | 1 | 14.3 |
| huggingface/sentence-transformers | 710 | 488 | 68.7 | 8 | 3 | 37.5 |
| lancedb/lancedb | 2172 | 1807 | 83.2 | 6 | 4 | 66.7 |
| lumose-health/lumose | 352 | 322 | 91.5 | 6 | 6 | 100.0 |
| maziyarpanahi/openmed | 2802 | 2318 | 82.7 | 7 | 3 | 42.9 |
| medplum/medplum | 2109 | 1588 | 75.3 | 7 | 3 | 42.9 |
| milvus-io/pymilvus | 404 | 260 | 64.4 | 5 | 3 | 60.0 |
| neuml/txtai | 478 | 391 | 81.8 | 7 | 5 | 71.4 |
| qdrant/qdrant | 2530 | 1796 | 71.0 | 8 | 1 | 12.5 |
| qdrant/qdrant-client | 476 | 222 | 46.6 | 5 | 0 | 0.0 |
| sunlabuiuc/PyHealth | 676 | 464 | 68.6 | 10 | 8 | 80.0 |
| synthetichealth/synthea | 112 | 35 | 31.2 | 7 | 6 | 85.7 |
| thedotmack/claude-mem | 3380 | 2744 | 81.2 | 8 | 8 | 100.0 |

## Appendix B. Supplementary methods detail

Detail moved from the main text in the Version 2 condensation, verbatim. Section and table numbering from the main text is retained so cross-references resolve.

### Background literature detail

Newcomer studies map the barriers on the sending end: finding a way to start, getting a response, and learning project norms dominate [6], and about half of contributors make a single casual contribution rather than becoming core developers [7]. Code review research in an industrial setting adds that reviewers and authors often want different things from review, and that outcomes depend on more than the code itself [8]. Contributors themselves describe the work as social as much as technical, shaped by visible traces of each other's activity [9,10].

Latency research gives the time dimension a firm footing. Yu and colleagues found that the number of comments was the best single predictor of pull request latency, with pull request size a strong predictor and continuous-integration use associated with longer latency in their Travis-CI sample [11]. Zhang and colleagues, across 3.3 million pull requests, found that when comments exist, the first response time of a reviewer is the most important latency factor [12]. Rigby and Bird found that contemporary review practices converged across very different projects [13], although that convergence was shown for review process measures in the projects they studied, and it should not be read as a guarantee that any single project's queue behaves the same way.

### Relation to earlier papers in this series

Earlier papers in this series analysed domain subsets of this record at earlier census dates, reporting counts for their subsets only. No earlier paper reported the full-record longitudinal analysis, the common-horizon phase contrast, closure attribution, or repository base-rate comparisons presented here. Counts in this paper supersede earlier subset counts where they overlap, because the record has moved since those censuses.

### Extraction detail

The population is therefore precise and narrow: all 285 records returned by that query, with the author's authenticated credential, at that instant. An authenticated Search query returns records visible to the credential, including private repositories the account can see; that this census contains only public repositories is a property of the credential's scope and of the account's activity, verified by inspection of the returned repository list, not a property of the endpoint. Pull requests in repositories deleted or made private before extraction, or in repositories the credential cannot see, cannot appear. The author's account history begins with the first record on 16 May 2026, so there is no left truncation: the census covers the account's full pull request history to extraction.

Each record holds the repository, pull request number, title, creation timestamp, close timestamp, merge timestamp where present, last-update timestamp, conversation comment count, and URL. The files accompanying the paper are a 285-row dataset (`week10_pr_dataset.csv`, SHA-256 fd15d4c1c409b976bcc2f1eb903f4a37991b392c5e465840910486ea1307fab0), field-stripped API responses (Section 2.8), an extraction summary, the analysis scripts, and figure code. Software versions: Python 3.12, matplotlib for figures; the analysis scripts regenerate the dataset-derived table values from the accompanying dataset. As a complete census of the credential-visible record, no sample-size calculation applies. Every count in Section 3 can be recomputed from the dataset.

Repository names are the current names returned by the API at extraction (`repository_url`). If a repository was renamed or transferred during the record, its pull requests appear under the current name; no attempt was made to reconstruct historical names.

### Eligibility detail

The API field `author_association` was not used as a familiarity measure. It is computed from the author's current relationship to the repository, so it leaks post-outcome information: a merged first contribution makes later records read as contributor records. Prior interaction in the sense of Tsay and colleagues [4] includes issues and discussion comments, none of which this census measures; Section 3.4 is therefore a description of submission order, not a test of their social-connection finding.

### Phase provenance detail

These phases are a post hoc descriptive segmentation, and the paper states their provenance plainly. The boundaries were set from monthly creation counts, with the empty August as a structural break. The author, who is also the subject and analyst, had seen outcome summaries at nine earlier weekly censuses in this series before this segmentation was written down, so the segmentation cannot claim independence from outcome knowledge. It is justified as description, not as a pre-registered design: the volume regimes are visible in creation counts alone, and the monthly table is published in full so readers can regroup. Section 3.2 reports regrouping sensitivities (June only against Phase 3; Phase 1 against October to November; September pooled with either neighbour; external repositories only; Phase 3 excluding December) so the contrast does not rest on one boundary choice.

### Analysis detail

Per-rate clustered intervals are reported beside the headline rates in Section 3.1, because Wilson intervals for single rates understate uncertainty in the same way. No conclusion in this paper rests on two intervals failing to overlap. Wilson intervals follow Wilson [20].

Figure 3 plots the same competing outcomes as Aalen-Johansen cumulative incidence curves, with still-open cases censored at extraction, rather than eligible-set proportions. The two estimators differ because 41 Phase 3 pull requests with under 30 days of follow-up are excluded from the 30-day eligible set but contribute partial follow-up to the Aalen-Johansen estimator; by day 60 the eligible set is 20 early-October cases while the Aalen-Johansen risk set is 5, which is why the day-60 values differ most. Table 3 eligible-set values are the paper's headline horizon figures and are labelled as such; Figure 3 shows the trajectory.

Quartiles use the index definition (the sorted value at position int(f*n) for fraction f), as implemented in the accompanying scripts; at the printed precision this coincides with linear-interpolation quartiles except in the smallest cells. Small-cell rule: decided-case percentages are suppressed (counts only) where the decided denominator is under 10, because a percentage on two decided cases misleads however wide its interval. Where a suppressed cell is discussed, the exact Clopper-Pearson interval is given in a footnote.

### Merge-floor validation detail

The merge floor needs care. Squash merges and rebase merges performed through GitHub do set the merge timestamp, so they are counted here. A merge is hidden from this census only when the change landed outside the pull request flow, for example by a maintainer cherry-picking commits onto a branch directly, or when a maintainer re-implemented the change in their own pull request. Re-implementation is a different construct from a hidden merge: the contribution influenced the project, but the author's pull request did not merge, and this paper counts it as closed without merge. Kalliamvakou and colleagues found that in their 434-project sample, 37% of pull requests merged through GitHub facilities, a further 42% were identified as merged only by heuristics, and 19% could not be classified, because GitHub's merged attribute misses merges performed outside the merge button [17]. That 2014 measurement gap does not transfer directly to this census, which is built on the merge timestamp GitHub now records for squash and rebase merges as well; Section 3.3 reports what the timeline check found and bounds the remaining floor error from this record's own timeline evidence.

### Production detail

Data extraction for this paper was scripted (Section 2.1), and the author verified the extracted counts against the API responses before analysis. AI assistance in preparing this manuscript is declared at the end of the paper.

### Deposit and reproducibility detail

The deposit prepared with this paper contains the 285-row dataset, field-stripped search API responses, the extraction summary, the analysis scripts (pipeline, revision, and figure code), the domain codebook and classification, the reporting checklist, and minimised evidence summaries: a closure-attribution summary without closer logins, the repository base-rate summary, and the pull request size summary with its size table. Raw API responses are not deposited in full: they contain pull request body text, assignee lists, and reaction data that this paper does not use and has no reason to redistribute. The raw timeline and pull request responses behind the evidence summaries are working files excluded from the deposit for the same reason; the minimised summaries are the provenance prepared for deposit for Sections 3.3 and 3.6, and the extraction summary records the endpoints that produced them. The stripped responses keep identifiers, timestamps (including last-update timestamps, which the inactivity ages in Section 3.6 recompute from), states, comment counts, URLs, draft flags, label names, and merge timestamps, which is everything the dataset was built from; the stripping is recorded in the extraction summary. The author's manuscript, dataset compilation, and analysis are licensed CC BY 4.0. Underlying pull request metadata remains subject to GitHub's terms and to the rights of the projects and people who produced it; the licence note in the deposit states this boundary. Availability wording in the declarations is finalised only when the deposit is live. The accompanying scripts regenerate every dataset-derived number in Section 3 from the dataset, including the clustered intervals and the intraclass correlation; the evidence-pass numbers (closure attribution, base rates, change size) are regenerated from the minimised evidence summaries and the endpoints recorded in the extraction summary, because their raw API responses are excluded from the deposit.

## Appendix C. Supplementary results and discussion detail

Detail moved from the main text in the Version 2 condensation, verbatim. Section and table numbering from the main text is retained so cross-references resolve.

### Cohort detail

Domain classification (author-coded from repository purpose, codebook accompanying the paper; single coder, so the split is descriptive) puts 141 pull requests in 58 clinical or health-specific repositories (61.6% of decided cases merged, 53 of 86; Wilson 95% CI 51.1 to 71.2), 128 in 37 AI infrastructure repositories (54.0%, 47 of 87; 43.6 to 64.1), and 16 in 15 other or general repositories (2 decided cases, both merged; counts only). Clinical and infrastructure repositories together hold 269 of 285 pull requests (94.4%) and 99 of the 100 external merges; the remaining external merge sits in an other-domain repository. The record is therefore a clinical-AI-and-adjacent record, not a pure clinical AI record, and the title says so.

### Monthly cohorts

June 2026 dominates the record: 153 pull requests, 53.7% of the 214-day total, in a single month, with 105 of them created on 18 and 19 June (Table 2, Figure 1). October, November, and December together produced 96. The burst bought breadth: Phase 1 touched 74 repositories. It also bought a backlog: 78 Phase 1 pull requests were still open at extraction, more than four months after the phase ended (Section 3.6).

Table 2. Monthly cohorts by outcome at extraction, 16 December 2026. Median follow-up is potential follow-up at extraction. Percentages are suppressed where the decided denominator is under 10. December covers 1 to 16 December only.

| Month created | Pull requests | Merged | Closed without merge | Open | Decided fraction, % | Median follow-up, days | Merged of decided, % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| May 2026 | 12 | 2 | 0 | 10 | 16.7 | 210.7 | counts only (2 of 2 decided) |
| Jun 2026 | 153 | 42 | 47 | 64 | 58.2 | 180.5 | 47.2 (37.2 to 57.5) |
| Jul 2026 | 12 | 3 | 5 | 4 | 66.7 | 167.8 | counts only (3 of 8 decided) |
| Aug 2026 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| Sep 2026 | 12 | 5 | 2 | 5 | 58.3 | 80.6 | counts only (5 of 7 decided) |
| Oct 2026 | 39 | 22 | 9 | 8 | 79.5 | 60.1 | 71.0 (53.4 to 83.9) |
| Nov 2026 | 34 | 17 | 8 | 9 | 73.5 | 29.4 | 68.0 (48.4 to 82.8) |
| Dec 2026 | 23 | 11 | 2 | 10 | 56.5 | 8.0 | 84.6 (57.8 to 95.7) |

May's two decided cases are the two own-repository self-merges described in Section 3.1; May's merged share of all 12 submissions was 16.7%. December's decided-case rate rests on a median follow-up of 8.0 days and will move as its 10 open cases resolve.

Figure 1. Monthly cohorts by outcome at extraction. Bars show pull requests created in each month from May to December 2026 (n = 285), stacked by outcome at 16 December 2026: merged, closed without merge, open. August 2026 had no submissions and is shown as a zero bar. December covers 1 to 16 December only. Numbers above bars are monthly totals.

![](figures/figure1-monthly-cohorts.png)

### Phase contrast detail

At the same time, Phase 3's rate is concentrated: its seven most-merged repositories plus any one of three tied at three merges supplied 39 of its 50 merges, and dropping the two repositories with 6 merges in 6 decided Phase 3 cases (thedotmack/claude-mem and lumose-health/lumose) moves Phase 3 to 66.7% (38 of 57).

Table 4. Regrouping sensitivities for the phase contrast, crude decided-case rates at extraction, 16 December 2026. Each row redefines the two compared cohorts; rates carry 95% Wilson intervals and the final column gives the later-minus-earlier difference with a Newcombe 95% interval (the headline row carries the repository-cluster bootstrap interval instead). These are sensitivity displays for the crude estimand; Table 3 gives the common-horizon comparison.

| Comparison | Earlier cohort, merged of decided, % (95% CI) | Later cohort, merged of decided, % (95% CI) | Difference, points (Newcombe 95% CI) |
| --- | --- | --- | --- |
| Phase 1 vs Phase 3 (headline) | 47.5 (37.9 to 57.2), 47/99 | 72.5 (61.0 to 81.6), 50/69 | +25.0 (clustered 4.8 to 45.6) |
| June 2026 only vs Phase 3 | 47.2 (37.2 to 57.5), 42/89 | 72.5 (61.0 to 81.6), 50/69 | +25.3 (9.8 to 38.9) |
| Phase 1 vs Oct to Nov 2026 | 47.5 (37.9 to 57.2), 47/99 | 69.6 (56.7 to 80.1), 39/56 | +22.2 (5.9 to 36.3) |
| External repositories only | 46.4 (36.8 to 56.3), 45/97 | 72.5 (61.0 to 81.6), 50/69 | +26.1 (10.9 to 39.3) |
| Phase 3 excluding December | 47.5 (37.9 to 57.2), 47/99 | 69.6 (56.7 to 80.1), 39/56 | +22.2 (5.9 to 36.3) |
| September pooled with Phase 3 | 47.5 (37.9 to 57.2), 47/99 | 72.4 (61.4 to 81.2), 55/76 | +24.9 (10.2 to 37.9) |
| September pooled with Phase 1 | 49.1 (39.7 to 58.4), 52/106 | 72.5 (61.0 to 81.6), 50/69 | +23.4 (8.6 to 36.5) |

### Closure attribution detail

Closure attribution (Section 2.5) splits the 73 closures without merge by who closed them: 58 by another user (maintainer-side), 9 by the author, 5 by bot accounts, and 1 with no actor recorded. Median time to closure was 11.6 days for maintainer-side closures, 0.7 days for author self-closures, and 0.1 days for bot closures (two bot closures took over 60 days, consistent with stale-sweep bots). Eighteen of the 58 maintainer-side closures landed within one day. By phase: Phase 1 had 39 maintainer-side closures, 8 author self-closures, 4 bot closures, and 1 unattributed; Phase 3 had 18 maintainer-side closures and 1 bot closure, with no author self-closures. "Closed without merge" in this paper therefore means mostly a maintainer-side decision, with a small author-withdrawal component concentrated in Phase 1. The paper does not call closures rejections without that attribution attached.

The timeline check found no merge events on any of the 73 closed-unmerged pull requests and no reopen events. Fifteen closures cross-referenced a merged successor pull request; in 3 cases the successor was the author's own later pull request (the change landed under a new number), and in 12 cases the merged successor belonged to someone else, which may reflect re-implementation, a competing fix, or simple cross-referencing. Cross-references do not prove the author's change landed. The floor error from hidden merges is therefore bounded by this record's own evidence as small for the merge-timestamp construct: at most 3 of 73 closures are known supersessions by the author's own merged successor, and re-implementations by others are counted, correctly for this construct, as closures without merge. Whether the floor error differs by phase cannot be estimated from 3 cases; the paper treats differential floor error as unknown and small relative to the phase gap.

### Repository tiers, base rates, and change size

Table 6 groups repositories by realised submission volume. The tiers are post hoc: a repository reaches the five-or-more tier partly because earlier merges encouraged more submissions, so tier membership is partly caused by the outcomes it is then compared on. Tier rates are reported as description. The 1-pull-request tier merged 59.1% of decided cases (13 of 22; interval 38.7 to 76.7), the 2-to-4 tier 53.6% (15 of 28), and the 5-or-more tier 59.2% (74 of 125). The intervals are wide and the tiers differ mainly in decided fraction (32.4%, 57.1%, and 74.4%): high-volume repositories are repositories that engaged. The 5-or-more minus 1-pull-request tier difference is +0.1 points (clustered 95% CI −25.2 to 25.3). Depth in this record bought volume of merges and decisions, not a demonstrably higher decided-case rate, and the welcome-breeds-submissions direction (merges cause volume) fits the same numbers.

Table 6. Outcomes by realised repository submission volume at extraction, 16 December 2026. Tiers are defined by the total number of the author's pull requests each repository received in the census window, which is partly a consequence of earlier outcomes; the table is descriptive. Rates carry 95% Wilson intervals.

| Repository tier | Repositories | Pull requests | Merged | Closed without merge | Open | Decided fraction, % | Merged of decided, % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 pull request | 68 | 68 | 13 | 9 | 46 | 32.4 | 59.1 (38.7 to 76.7) |
| 2 to 4 pull requests | 18 | 49 | 15 | 13 | 21 | 57.1 | 53.6 (35.8 to 70.5) |
| 5 or more pull requests | 24 | 168 | 74 | 51 | 43 | 74.4 | 59.2 (50.4 to 67.4) |

Repository base rates put the author's outcomes beside each project's own norm. Repository names in this section carry the Appendix A qualifiers: counts at 16 December 2026 for this one contributor, at one instant, with open not meaning ignored. For the 24 repositories with five or more of the author's pull requests, same-window counts (16 May to 16 December 2026) of all pull requests created and all merged were extracted on 16 December 2026. Across those 24 repositories, 21,195 of 32,293 pull requests created in the window had merged by extraction (65.6%, a volume-weighted pooled share of all created, including still-open cases in the denominator and including maintainer and bot pull requests; one repository contributes about a quarter of the denominator, so the per-repository figures in Table A2 carry the information). The author's merged share of all his submissions to those repositories was 44.0% (74 of 168). The comparison is crude: repository totals include maintainers' own pull requests, which merge at high rates, and the author's cases in several of these repositories are still open. Repository-level detail is in Appendix Table A2. Two patterns are visible without over-reading them. In repositories where the author has decided cases and a substantial submission count, his merged share of all submissions runs below the repository norm in most cases (for example qdrant/qdrant: author 12.5%, repository 71.0%; future-agi/future-agi: 14.3% against 64.8%), and above it in a few (synthetichealth/synthea: 85.7% against 31.2%; Project-MONAI/MONAI: 66.7% against 50.8%). In four high-volume repositories (chroma-core/chroma, deepchem/deepchem, allenai/scispacy, beda-software/fhir-py) none of the author's pull requests had been decided at all, while those repositories merged between 0.0% and 54.3% of all pull requests created in the window. The author's outcomes are not simply the repositories' norms replayed; they reflect an external contributor's position in each project's queue.

Change size does not explain the phase gain away. For the 175 decided pull requests, size data were extracted from the pull request endpoint (additions, deletions, changed files, commits, review comments) on 16 December 2026 (Table 7). Phase 3 decided cases were larger than Phase 1 decided cases: median additions 102 lines against 13, median total churn (additions plus deletions) 102 against 22, median commits 3 against 1, and single-file changes were 7.2% of Phase 3 decided cases against 34.3% in Phase 1. One Phase 1 closure is an extreme outlier (779,581 additions across 2,053 files and 949 commits, consistent with a branch compared against the wrong base); medians are unaffected by it. Larger pull requests usually wait longer for evaluation [11,12], so on size alone Phase 3's larger decided cases would be expected to decide more slowly, not faster; size therefore does not explain Phase 3's faster decisions. Neither cited study models merge probability, so this paper makes no size-based claim about merge rates. The 78 open Phase 1 cases have no size data in this pass, so the comparison conditions on decision. Within phases, merged and closed cases had similar median churn (Phase 1: 22 against 23 lines; Phase 3: 121 against 101). Review-comment counts from the same endpoint (median 0 in both phases; Phase 3 mean 0.8, Phase 1 mean 0.3) confirm that line-level review discussion was sparse in this record and cannot carry the phase contrast either. Test inclusion and continuous-integration status were not extracted; size is measured, difficulty is only partly measured, and Section 5.2 keeps difficulty drift as a limitation on the phase gain. Post-merge reverts were not measured: merged in this paper means merged at extraction, not necessarily still present in the codebase.

Table 7. Change size among decided pull requests, by phase, extracted 16 December 2026 from the pull request endpoint (175 decided cases). Churn is additions plus deletions. Medians with interquartile ranges; Phase 2 percentages are shown as counts under the small-cell rule.

| Phase | Decided n | Additions, median (IQR) | Churn, median (IQR) | Changed files, median (IQR) | Commits, median (IQR) | Single-file, % | Churn at most 100 lines, % |
| --- | ---: | --- | ---: | --- | --- | ---: | ---: |
| Phase 1 | 99 | 13 (4 to 47) | 22 (8 to 60) | 2 (1 to 3) | 1 (1 to 2) | 34.3 | 82.8 |
| Phase 2 | 7 | 143 (83 to 194) | 144 (98 to 226) | 3 (2 to 6) | 2 (1 to 7) | counts only (0 of 7) | counts only (2 of 7) |
| Phase 3 | 69 | 102 (36 to 197) | 102 (38 to 201) | 2 (2 to 4) | 3 (1 to 4) | 7.2 | 46.4 |

### Open backlog detail

Attribution for the backlog starts on the contributor side. The June burst created 153 pull requests in 14 days, 105 of them on two days, before fit with each project could be established; a queue that size cannot be serviced by the contributor either, and stale submissions decay as codebases move. The author then created nothing in August 2026, so part of the silence around June work in late summer is the author's own absence. Maintainer-side non-decision is real as well: 65 of the 78 open Phase 1 cases sit in repositories that never decided any of the author's pull requests, including 10 in a single repository. Both sides of that ledger are in the data; neither side alone explains the backlog.

### Conversation comments (exploratory)

No research question covers comment volume; this section is exploratory and is labelled as such. The search record counts conversation comments only. It includes the author's own comments and bot comments, excludes line-level review comments, and accumulates over time at risk, so older and still-open pull requests have had more time to collect comments. It understates maintainer review effort wherever review happens in review threads rather than conversation.

The record carries 732 conversation comments. Merged pull requests had a median of 3 (interquartile range 1 to 5; mean 3.4; maximum 17); 17 merged pull requests had zero conversation comments and 17 had exactly one. Closures without merge had a median of 2 (interquartile range 1 to 3; mean 2.4; maximum 6); none had zero, and 22 had exactly one. Open pull requests had a median of 1 (interquartile range 0 to 2; mean 1.9); 49 had zero. The open maximum of 48 is a single long-running review thread in one repository (identifier in the accompanying dataset), an outlier that dominates the open mean. By phase, merged medians were 2 in Phase 1 and 4 in Phase 3, and open medians 0 in Phase 1 and 3 in Phase 3, consistent with Phase 3's faster engagement and with exposure differences. Tsay and colleagues found heavily commented pull requests less likely to merge [4], using a different comment measure in a different population; this census's conversation counts, with their exposure confound and author-comment inclusion, do not support a directional comparison, and none is drawn. The one firm observation is that every closure without merge had at least one conversation comment, while 17 merges had none: in this record, silent merges happen and silent closures do not, at the conversation level. Review-thread silence cannot be assessed from these fields.

### Discussion detail

Concentration reframes where contribution effort pays, with an exit rule attached. Twenty-four of 110 repositories (22%) produced 74 of 102 merges (73%), and the tier analysis shows depth bought decisions and merge volume, not a demonstrably higher decided-case rate. Mockus and colleagues described a similar core-periphery structure in Apache and Mozilla two decades ago [19]. Pinto and colleagues' casual contributors [7] are the mirror image of this record's 68 single-submission repositories: most touches are brief, and most brief touches in this record are still open from June.

Contributors have the first move in most of these exchanges: check for competing work before starting, follow the template, keep the change small enough to review, and withdraw or refresh stale submissions without being asked. The backlog in this record is the author's to clear, by reviving, rebasing, or closing his own stale submissions; 9 of the 73 closures in this record were already the author's own withdrawals, all in Phase 1 and September. What maintainers can do with this is bounded by cost, and the paper states the costs. A fast explicit decision, including a fast no with a reason, helps contributors reallocate; it also spends scarce reviewer time on work that may be far from mergeable, and for volunteer maintainers that time comes from the project itself. Options with different costs include a same-week triage response that says whether a pull request is in scope (cheap, does not require full review), a stated stale policy with a warning before closure (cheap, predictable), and full review (expensive, decisive). A fast no is the right tool for clear misfits: wrong scope, duplication, direction the project will not take. It is the wrong tool for developmental cases close to the project's standards, where a short pointer to the relevant guideline can turn a closure into a merge.

Who is missing from this record matters for every generalisation. Maintainers and reviewers appear only as decision timestamps and close actors; their constraints, roadmaps, and review loads are unmeasured. Fellow contributors appear only where a merged successor was cross-referenced; in June, other contributors working the same issues may have been duplicated by the burst, and this census cannot count them. First-time contributors are barely represented: this is a sustained, high-volume, domain-adjacent record produced with AI assistance, and its rates do not estimate a newcomer's prospects. Newcomer barrier research [6] describes a population this record passed through quickly and cannot speak for.

### Future work

### 6.1 Future work

Four extensions follow directly. First, extract change-level variables (lines changed, files touched, test inclusion, continuous-integration status, review rounds, first-response time) for the same 285 pull requests, so the technical and latency predictors in the literature [3,4,11,12] can be tested on this record and the phase contrast can be adjusted for change difficulty. Second, follow the June backlog to resolution: revive, rebase, or close each stale submission, and report what the decided-case rates and bounds become. Third, repeat the census quarterly and publish the phase rates as a running series, so the Phase 3 yield is tested against its own future at longer horizons, including the 90-day horizon Phase 3 cannot yet reach. Fourth, invite other independent clinical AI contributors to run the same census on their records; a small multi-contributor panel, with identical definitions, would turn one person's record into a field-level base rate. The accompanying extraction and analysis code reruns the census on any author's record by changing the query's author term and re-stating the eligibility rules in Section 2.2.

