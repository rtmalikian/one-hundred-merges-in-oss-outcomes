# Extraction summary: Week 10, longitudinal open-source contribution outcomes

Extraction date: 16 December 2026. Source: GitHub REST API through
`~/workspace/bin/gh-api-throttled`, calls run one at a time with the
wrapper's built-in delay. This extraction is COMPLETE: 285 of 285 pull
requests fetched across three pages. Every number in the manuscript must
trace to the files listed here.

## Author record

Query `author:rtmalikian type:pr`. The count check (`search_all_count.json`)
returned a total count of 285 pull requests. Page 1 fetched cleanly
(`search_all_p1.json`, 100 items). Page 2 fetched cleanly
(`search_all_p2.json`, 100 items). Page 3 fetched cleanly
(`search_all_p3.json`, 85 items). All three pages agree on `total_count`
285, and the combined 285 items carry 285 unique ids. No rate-limit error
occurred at any point in this run. Sort order: created, ascending.

Verified Week 10 figures (see `analysis.json` for the full computed set):

- Total pull requests: 285 (up from 275 on 9 December 2026, Week 9)
- Merged: 102 (up from 95). The 100th merge landed 11 December 2026.
- Closed unmerged: 73 (up from 72)
- Open: 110 (up from 108)
- Distinct repositories: 110 (up from 106); 96 distinct owners
- External repositories (owner is not rtmalikian): 275 pull requests,
  100 merged, 73 closed unmerged, 102 open, across 101 repositories
- Own repositories: 10 pull requests, 2 merged, 8 open, 9 repositories
- Merged share of decided pull requests: 58.3% (102 of 175; 95% Wilson
  interval 50.9 to 65.3)
- Phase 1 (May to July 2026): 177 pull requests; 47 of 99 decided merged
  (47.5%; 37.9 to 57.2)
- Phase 2 (September 2026): 12 pull requests; 5 of 7 decided merged
  (71.4%; 35.9 to 91.8)
- Phase 3 (October to December 2026): 96 pull requests; 50 of 69 decided
  merged (72.5%; 61.0 to 81.6)
- Time to merge: median 2.63 days, mean 12.38 days; 35 of 102 within one
  day, 72 within seven days, 93 within 30 days
- Time to close unmerged: median 7.02 days, mean 31.49 days; 27 of 73
  within one day, 36 within seven days, 47 within 30 days
- First-touch pull requests (first in a repository): 110; 30 of 54 decided
  merged (55.6%; 42.4 to 68.0). Repeat pull requests: 175; 72 of 121
  decided merged (59.5%; 50.6 to 67.8)
- Repository concentration: 24 repositories with five or more pull requests
  hold 168 of 285 pull requests and 74 of 102 merges. Only 38 of 110
  repositories have merged at least one of the author's pull requests.
  68 repositories received exactly one pull request.
- Open pull requests: median age 180.2 days at extraction; 78 of 110 open
  longer than 90 days; 64 longer than 180 days
- Comments: 732 in total across the record; median 3 on merged, 2 on closed
  unmerged, 1 on open pull requests
- Ten pull requests created after the Week 9 extraction (10 to 16 December
  2026): 5 merged, 5 open, 0 closed unmerged

The file `week10_pr_dataset.csv` holds all 285 rows (SHA-256
fd15d4c1c409b976bcc2f1eb903f4a37991b392c5e465840910486ea1307fab0).
`analysis.json` holds every derived figure used in the manuscript, computed
from that CSV by the analysis code kept with the paper. Figures are drawn
by `make_figures.py` from the same CSV.

## Definitions

- Merged: the search record carries a non-empty `pull_request.merged_at`.
- Closed unmerged: state closed with no merge timestamp.
- Open: state open at extraction.
- Decided: merged plus closed unmerged. Open pull requests are censored,
  not failures, and every rate in the paper states its denominator.
- Phase boundaries follow the author's contribution cadence, visible in
  Figure 1: a high-volume burst from May to July 2026 (153 pull requests
  in June alone), no pull requests created in August 2026, a small
  September restart, then a steadier October to December cadence. The
  phases are a post hoc descriptive segmentation set from monthly creation
  counts with the empty August as a structural break. The author had seen
  outcome summaries at nine earlier weekly censuses before this
  segmentation was written down, so it cannot claim independence from
  outcome knowledge; the monthly table is published so readers can regroup,
  and the manuscript reports regrouping sensitivities.

## Caveats carried into the manuscript

- Search-API merge detection misses only merges landed outside the pull
  request flow (for example direct cherry-picks). Squash and rebase merges
  performed through GitHub set the merge timestamp and are counted.
  Kalliamvakou and colleagues' 42% heuristic-merged share in their
  434-project sample came from 2014 mining signals and does not transfer to a merge-timestamp census. A timeline
  check of all 73 closed-unmerged pull requests (evidence/timelines/,
  evidence/closure_attribution.csv) found no merge events, no reopens,
  3 closures superseded by the author's own merged successor pull
  requests, and 12 cross-referencing someone else's merged pull request.
- The June 2026 cohort still has 64 open pull requests, most now older than
  180 days. Decided-only rates for Phase 1 will move if any of those close.
- This is one contributor's record. Nothing here estimates what a different
  contributor would achieve.

## Revision extraction passes (16 December 2026, Gate 4)

- Extraction instant for all ages/follow-up: 2026-12-16T18:00:00Z.
  Endpoint: GET /search/issues, q=author:rtmalikian+type:pr,
  sort=created&order=asc, per_page=100; incomplete_results=false on all
  pages. Authenticated credential; returned repositories are public.
- Closure attribution: GET /repos/{owner}/{repo}/issues/{n}/timeline for
  the 73 closed-unmerged pull requests. Final-close actor split:
  58 other user, 9 author, 5 bot, 1 unattributed. No reopen events.
  Files: evidence/timelines/*.json, evidence/closure_attribution.csv/.json.
- Repository base rates: for the 24 repositories with five or more author
  pull requests, two Search counts each (repo:X type:pr
  created:2026-05-16..2026-12-16, and the same with is:merged).
  Files: evidence/baserates/*.json, evidence/baserates_summary.json.
- Pull request size: GET /repos/{owner}/{repo}/pulls/{n} for the 175
  decided pull requests (additions, deletions, changed_files, commits,
  review_comments). Files: evidence/pulls/*.json,
  evidence/pr_size_summary.json.
- Deposit: raw search responses are NOT deposited in full. Raw timeline
  and pull request responses behind the evidence passes are likewise
  working files excluded from the deposit; the deposit carries minimised
  summaries (closure_attribution_summary.csv without closer logins,
  baserates_summary.json, pr_size_summary.json, pr_size.csv). Stripped
  responses in deposit/ keep id, number, title, state, created_at, updated_at,
  closed_at, comments, html_url, repository_url, draft, label names, and
  pull_request.merged_at; body text, assignees, reactions, and user
  objects are removed. search_all_count.json and all_prs_raw.json are
  working files; the provenance prepared for deposit is the three stripped pages
  plus this summary.
- Reproduction order: analysis_pipeline.py rebuilds week10_pr_dataset.csv
  from the three search pages (SHA-256 verified);
  analysis_revision.py computes analysis_revision.json (landmark,
  cumulative incidence, clustered bootstrap seed 20261216, exposure
  split, sensitivities); make_figures.py draws Figures 1-4.
  Software: Python 3.12, matplotlib.

- Gate 6 fix (16 December 2026): updated_at retained in the stripped
  responses and dataset so the Section 3.7 inactivity ages recompute
  from deposited material (analysis_revision.py, open_inactivity).
  Dataset SHA-256 changed accordingly.
