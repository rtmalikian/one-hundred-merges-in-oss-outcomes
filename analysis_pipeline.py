#!/usr/bin/env python3
"""Week 10 analysis pipeline: rebuild week10_pr_dataset.csv, analysis.json,
and analysis_landmark.json from the deposited raw Search API snapshots.

Inputs (deposited with the paper): search_all_p1_stripped.json,
search_all_p2_stripped.json, search_all_p3_stripped.json (field-stripped GitHub REST Search API responses for
GET /search/issues?q=author:rtmalikian+type:pr&per_page=100&page=N&sort=created&order=asc,
fetched 16 December 2026 through a throttled client), domain_classification.csv.

Outputs: week10_pr_dataset.csv, analysis.json, analysis_landmark.json.
Run: python3 analysis_pipeline.py
To rerun the census for a different author or date, refetch the three search
pages for that author first; this script does not call the API.
"""
import csv
import hashlib
import json
import math
import statistics as st
from collections import Counter
from datetime import datetime

EXTRACTION_INSTANT = "2026-12-16T18:00:00Z"  # UTC; ages computed against this


def dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def days(a, b):
    return (dt(b) - dt(a)).total_seconds() / 86400


def wilson(k, n):
    if n == 0:
        return [0, 0]
    p = k / n
    z = 1.96
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(100 * (c - m) / d, 1), round(100 * (c + m) / d, 1)]


def build_dataset():
    items = []
    for p in (1, 2, 3):
        import os
        _fn = f"search_all_p{p}_stripped.json"
        if not os.path.exists(_fn): _fn = f"search_all_p{p}.json"
        d = json.load(open(_fn))
        items += d["items"]
    rows = []
    for i in items:
        repo = i["repository_url"].split("/repos/")[-1]
        pr = i.get("pull_request") or {}
        merged_at = pr.get("merged_at")
        state = "merged" if merged_at else i["state"]
        if state == "closed":
            state = "closed_unmerged"
        rows.append(
            dict(
                repo=repo,
                owner=repo.split("/")[0],
                number=i["number"],
                title=i["title"].replace("\n", " "),
                state=state,
                created_at=i["created_at"],
                closed_at=i.get("closed_at") or "",
                merged_at=merged_at or "",
                updated_at=i.get("updated_at") or "",
                comments=i.get("comments", 0),
                url=i["html_url"],
                id=i["id"],
            )
        )
    rows.sort(key=lambda r: r["created_at"])
    with open("week10_pr_dataset.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("rows", len(rows), "sha256", hashlib.sha256(open("week10_pr_dataset.csv", "rb").read()).hexdigest())
    return rows


def block(rs):
    c = Counter(r["state"] for r in rs)
    d = c["merged"] + c["closed_unmerged"]
    return dict(
        n=len(rs), merged=c["merged"], closed_unmerged=c["closed_unmerged"], open=c["open"],
        decided=d, merged_of_decided_pct=round(100 * c["merged"] / d, 1) if d else None,
        ci95=wilson(c["merged"], d), merged_of_all_pct=round(100 * c["merged"] / len(rs), 1) if rs else None,
        repos=len({r["repo"] for r in rs}),
    )


PHASE_BY_MONTH = {"2026-05": "P1", "2026-06": "P1", "2026-07": "P1", "2026-09": "P2",
                  "2026-10": "P3", "2026-11": "P3", "2026-12": "P3"}


def phase(r):
    m = r["created_at"][:7]
    if m not in PHASE_BY_MONTH:
        raise ValueError(f"Unmapped creation month {m}: restate phase rules before rerunning")
    return PHASE_BY_MONTH[m]


def main():
    rows = build_dataset()
    A = {}
    A["overall"] = block(rows)
    A["external"] = block([r for r in rows if r["owner"] != "rtmalikian"])
    A["own"] = block([r for r in rows if r["owner"] == "rtmalikian"])
    A["phases"] = {p: block([r for r in rows if phase(r) == p]) for p in ("P1", "P2", "P3")}
    A["monthly"] = {m: block([r for r in rows if r["created_at"][:7] == m]) for m in sorted({r["created_at"][:7] for r in rows})}
    tm = sorted(days(r["created_at"], r["merged_at"]) for r in rows if r["state"] == "merged")
    tc = sorted(days(r["created_at"], r["closed_at"]) for r in rows if r["state"] == "closed_unmerged")

    def q(x, p):
        return round(x[min(len(x) - 1, int(p * len(x)))], 2)

    A["time_to_merge_days"] = dict(n=len(tm), median=round(st.median(tm), 2), mean=round(st.mean(tm), 2), p25=q(tm, .25), p75=q(tm, .75), max=round(max(tm), 1), within_1d=sum(1 for v in tm if v <= 1), within_7d=sum(1 for v in tm if v <= 7), within_30d=sum(1 for v in tm if v <= 30))
    A["time_to_close_unmerged_days"] = dict(n=len(tc), median=round(st.median(tc), 2), mean=round(st.mean(tc), 2), p25=q(tc, .25), p75=q(tc, .75), max=round(max(tc), 1), within_1d=sum(1 for v in tc if v <= 1), within_7d=sum(1 for v in tc if v <= 7), within_30d=sum(1 for v in tc if v <= 30))
    seen = set(); first = []; repeat = []
    for r in rows:
        (repeat if r["repo"] in seen else first).append(r); seen.add(r["repo"])
    A["first_touch"] = block(first); A["repeat"] = block(repeat)
    rc = Counter(r["repo"] for r in rows)
    A["repo_tiers"] = {"1 PR": block([r for r in rows if rc[r["repo"]] == 1]), "2-4 PRs": block([r for r in rows if 2 <= rc[r["repo"]] <= 4]), "5+ PRs": block([r for r in rows if rc[r["repo"]] >= 5])}
    A["repos_total"] = len(rc)
    A["repos_with_merge"] = len({r["repo"] for r in rows if r["state"] == "merged"})
    A["single_pr_repos"] = sum(1 for v in rc.values() if v == 1)
    merges = sorted(r["merged_at"] for r in rows if r["state"] == "merged")
    A["merge_milestones"] = {str(k): merges[k - 1] for k in (1, 25, 50, 75, 100, 102)}
    ages = sorted(days(r["created_at"], EXTRACTION_INSTANT) for r in rows if r["state"] == "open")
    A["open_age_days"] = dict(n=len(ages), median=round(st.median(ages), 1), p75=q(ages, .75), max=round(max(ages), 1), over_90d=sum(1 for a in ages if a > 90), over_180d=sum(1 for a in ages if a > 180))
    A["merges_by_month"] = dict(sorted(Counter(r["merged_at"][:7] for r in rows if r["state"] == "merged").items()))
    A["top_repos_by_prs"] = rc.most_common(12)
    A["top_repos_by_merges"] = Counter(r["repo"] for r in rows if r["state"] == "merged").most_common(12)
    for s in ("merged", "closed_unmerged", "open"):
        cs = sorted(int(r["comments"]) for r in rows if r["state"] == s)
        A[f"comments_{s}"] = dict(median=st.median(cs), mean=round(st.mean(cs), 2), max=max(cs), total=sum(cs))
    A["comments_total"] = sum(int(r["comments"]) for r in rows)
    A["new_since_week9"] = block([r for r in rows if r["created_at"] > "2026-12-09T23:59:59Z"])
    json.dump(A, open("analysis.json", "w"), indent=1)

    # Landmark and sensitivity analyses
    L = {}
    for p in ("P1", "P2", "P3"):
        rs = [r for r in rows if phase(r) == p]
        m30 = sum(1 for r in rs if r["state"] == "merged" and days(r["created_at"], r["merged_at"]) <= 30)
        c30 = sum(1 for r in rs if r["state"] == "closed_unmerged" and days(r["created_at"], r["closed_at"]) <= 30)
        L[f"{p}_landmark30"] = dict(n=len(rs), merged30=m30, closed30=c30, decided30=m30 + c30, merged_pct=round(100 * m30 / (m30 + c30), 1), ci95=wilson(m30, m30 + c30))
        L[f"{p}_cuminc30_all"] = dict(merged_pct_of_all=round(100 * m30 / len(rs), 1), closed_pct_of_all=round(100 * c30 / len(rs), 1))
        c = Counter(r["state"] for r in rs)
        L[f"{p}_bounds_final_merged_share"] = [round(100 * c["merged"] / len(rs), 1), round(100 * (c["merged"] + c["open"]) / len(rs), 1)]
        fu = sorted(days(r["created_at"], EXTRACTION_INSTANT) for r in rs)
        L[f"{p}_followup_days"] = dict(min=round(fu[0], 1), median=round(fu[len(fu) // 2], 1), max=round(fu[-1], 1))
    m30 = sum(1 for r in rows if r["state"] == "merged" and days(r["created_at"], r["merged_at"]) <= 30)
    c30 = sum(1 for r in rows if r["state"] == "closed_unmerged" and days(r["created_at"], r["closed_at"]) <= 30)
    L["overall_landmark30"] = dict(merged30=m30, closed30=c30, merged_pct=round(100 * m30 / (m30 + c30), 1), ci95=wilson(m30, m30 + c30))
    tag = {}; seen = set()
    for r in rows:
        tag[r["id"]] = "repeat" if r["repo"] in seen else "first"; seen.add(r["repo"])
    for p in ("P1", "P3"):
        for t in ("first", "repeat"):
            rs = [r for r in rows if phase(r) == p and tag[r["id"]] == t]
            L[f"{p}_{t}"] = block(rs)
    p1repos = {r["repo"] for r in rows if phase(r) == "P1"}; p3repos = {r["repo"] for r in rows if phase(r) == "P3"}
    L["repo_overlap"] = dict(p1=len(p1repos), p3=len(p3repos), both=len(p1repos & p3repos), p3_new=len(p3repos - p1repos))
    decided_repos = {r["repo"] for r in rows if r["state"] != "open"}
    L["p1_open_in_never_deciding_repos"] = sum(1 for r in rows if phase(r) == "P1" and r["state"] == "open" and r["repo"] not in decided_repos)
    L["repos_never_decided"] = len({r["repo"] for r in rows} - decided_repos)

    def contrast(rs1, rs2, label):
        L[label] = dict(a=block(rs1), b=block(rs2))

    contrast([r for r in rows if phase(r) == "P1"], [r for r in rows if phase(r) == "P3" and r["created_at"][:7] != "2026-12"], "sens_excl_december")
    contrast([r for r in rows if phase(r) == "P1" and r["owner"] != "rtmalikian"], [r for r in rows if phase(r) == "P3" and r["owner"] != "rtmalikian"], "sens_external_only")
    contrast([r for r in rows if r["created_at"][:7] == "2026-06"], [r for r in rows if r["created_at"][:7] in ("2026-10", "2026-11")], "sens_june_vs_octnov")
    contrast([r for r in rows if phase(r) == "P1"], [r for r in rows if phase(r) == "P3" and r["repo"] not in p1repos], "sens_p3_new_repos_only")
    # Domain rates
    dom = {r["repo"]: r["domain"] for r in csv.DictReader(open("domain_classification.csv"))}
    for d in ("clinical", "infra", "other"):
        L[f"domain_{d}"] = block([r for r in rows if dom[r["repo"]] == d])
    L["domain_clinical_plus_infra"] = block([r for r in rows if dom[r["repo"]] in ("clinical", "infra")])
    json.dump(L, open("analysis_landmark.json", "w"), indent=1)
    print("analysis.json and analysis_landmark.json written")


if __name__ == "__main__":
    main()
