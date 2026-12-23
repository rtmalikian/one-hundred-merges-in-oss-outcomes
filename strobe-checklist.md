# STROBE checklist mapping: Week 10 manuscript

Study type: longitudinal observational census of a single contributor's public pull request record. The STROBE statement (von Elm et al., Lancet 2007) was written for epidemiology of human populations; items are mapped here in adapted form, and non-applicable items say so. Section references are to week10-longitudinal-oss-outcomes.md (v3, Gate 4 Loop 2). Updated 16 December 2026 after Gate 5 Round 1.

| STROBE item | Where addressed | Status |
| --- | --- | --- |
| 1a Design indicated in title/abstract | Title states "single-contributor census"; Abstract Method | Met |
| 1b Informative abstract summary | Abstract (Context/Objective/Method/Results/Conclusions, 235 words) | Met |
| 2 Background and rationale | Introduction | Met |
| 3 Objectives and hypotheses | Section 1.1, four research questions; no pre-registered hypotheses, stated as questions | Met, with the absence of pre-registration stated in Section 2.3 |
| 4 Study design | Sections 2.1 to 2.3 (census, outcomes, phases) | Met |
| 5 Setting, locations, dates | Section 2.1 (GitHub REST API, extraction 16 Dec 2026, creation window 16 May to 16 Dec 2026) | Met |
| 6a Eligibility criteria | Section 2.2 (author-defined eligibility; drafts all false; own repositories included and separated; reopenings checked) | Met |
| 6b Matching criteria | No matching in a single-contributor census | Not applicable |
| 7 Variables | Sections 2.2-2.3 (outcomes, phases, first/repeat, exposure classes, tiers, domains) | Met |

| 8 Data sources and measurement | Sections 2.1, 2.5, 2.6 (endpoint, parameters, extraction instant, validation passes, production mode) | Met |
| 9 Bias: efforts to address | Sections 2.5 (floor validation), 3.3 (common horizons, bounds, tipping point), 5.5 (author position); residual biases in Section 5 | Met |
| 10 Study size | Complete census; no sample-size calculation applies; stated in Section 2.1 | Met |
| 11 Quantitative variables and groupings | Section 2.3 (phase boundaries and provenance), Section 2.4 (follow-up horizons 7/30/60 days), Table 2 (monthly regrouping published) | Met |
| 12a Statistical methods | Section 2.4 (Wilson reference intervals, cluster bootstrap differences, cumulative incidence, conditional medians labelled) | Met |
| 12b Subgroups/interactions | Sections 3.3 (regroupings), 3.5 (phase-stratified and exposure analyses) | Met |
| 12c Missing data | Section 2.4: core fields (timestamps, state, comment count) complete for all 285 records; no missing-data method required | Met |
| 12d Loss to follow-up | Open pull requests are censored with follow-up windows stated; bounds and tipping point in Section 3.3 | Met |
| 12e Sensitivity analyses | Table 4 regroupings; drop-two repository sensitivity; closure-attribution and base-rate passes | Met |
| 13a Numbers at each stage | Tables 1-2 (counts by outcome at extraction); Figure 1 | Met |
| 13b Reasons for non-participation | Complete census of returned records; exclusions (deleted/privatised repositories) stated in Section 2.1 | Met (adapted) |
| 13c Flow diagram | Adapted: cohort flow over time shown in Figure 4 (cumulative opened/merged/closed); no exclusion stages arise in a complete census | Met (adapted) |
| 14a Descriptive data | Section 3.1, Tables 1-2, 5-6 | Met |
| 14b Missing data per variable | Section 2.4: no missing values in core fields for any of the 285 records | Met |
| 14c Follow-up time summary | Phase follow-up medians/ranges (Section 3.3), monthly median follow-up (Table 2) | Met |
| 15 Outcome data | Sections 3.1-3.8 | Met |
| 16a Main results with precision | Differences with cluster bootstrap intervals (Section 3.3); Wilson reference intervals in tables | Met |
| 16b Adjusted estimates and confounder control | No adjusted estimates attempted in a descriptive census (Section 2.4); confounding discussed in Sections 4 and 5.2 | Not applicable |
| 16c Absolute/relative risk translation | Absolute incidences and point differences reported throughout | Met |
| 17 Other analyses | Sections 3.5-3.8 (exposure split, tiers, base rates, comments exploratory) | Met |
| 18 Key results summary | Abstract and Section 6 | Met |
| 19 Limitations | Section 5 (construct/internal/external/conclusion validity, author position) | Met |
| 20 Interpretation | Section 4, claims tied to estimands; hypotheses labelled | Met |
| 21 Generalisability | Section 5.3 (single contributor; protocol transferable, rates not) | Met |
| 22 Funding | Statements and Declarations (none) | Met |

Items with no analogue in a repository-record census (for example, participant matching, loss to follow-up of human subjects) are covered by the censoring treatment: open pull requests are censored observations with follow-up windows stated, never counted as failures.
