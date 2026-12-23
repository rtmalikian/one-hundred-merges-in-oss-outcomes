"""Week 10 revision analyses (Gate 4). Reads week10_pr_dataset.csv only.
Extraction instant: 2026-12-16T18:00:00Z. Deterministic (seed 20261216)."""
import csv, json, random, statistics
from datetime import datetime, timezone

EXTRACT = datetime(2026,12,16,18,0,0,tzinfo=timezone.utc)
rows = list(csv.DictReader(open('week10_pr_dataset.csv')))
for r in rows:
    r['created'] = datetime.fromisoformat(r['created_at'].replace('Z','+00:00'))
    r['merged_dt'] = datetime.fromisoformat(r['merged_at'].replace('Z','+00:00')) if r['merged_at'] else None
    r['closed_dt'] = datetime.fromisoformat(r['closed_at'].replace('Z','+00:00')) if r['closed_at'] else None
    r['followup_days'] = (EXTRACT - r['created']).total_seconds()/86400
    r['event_days'] = None
    if r['state']=='merged': r['event_days'] = (r['merged_dt']-r['created']).total_seconds()/86400
    elif r['state']=='closed_unmerged': r['event_days'] = (r['closed_dt']-r['created']).total_seconds()/86400
    m = r['created_at'][:7]
    PHASE_BY_MONTH = {'2026-05':1,'2026-06':1,'2026-07':1,'2026-09':2,'2026-10':3,'2026-11':3,'2026-12':3}
    if m not in PHASE_BY_MONTH:
        raise ValueError(f'Unmapped creation month {m}: restate phase rules before rerunning')
    r['phase'] = PHASE_BY_MONTH[m]

def wilson(k,n):
    if n==0: return None
    z=1.959964; p=k/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*((p*(1-p)/n+z*z/(4*n*n))**0.5)
    return [round(100*(c-h)/d,1), round(100*(c+h)/d,1)]
def rate(sub):
    m=sum(1 for r in sub if r['state']=='merged'); c=sum(1 for r in sub if r['state']=='closed_unmerged')
    o=sum(1 for r in sub if r['state']=='open'); d=m+c
    return {'n':len(sub),'merged':m,'closed':c,'open':o,'decided':d,
            'merged_of_decided_pct': round(100*m/d,1) if d else None,'wilson95': wilson(m,d),
            'merged_of_all_pct': round(100*m/len(sub),1) if sub else None,
            'decided_fraction_pct': round(100*d/len(sub),1) if sub else None}

out={}
P={p:[r for r in rows if r['phase']==p] for p in (1,2,3)}
out['phases']={str(p):rate(P[p]) for p in P}
for p in P:
    fu=sorted(r['followup_days'] for r in P[p])
    out['phases'][str(p)]['followup_median_days']=round(statistics.median(fu),1)
    out['phases'][str(p)]['followup_min_days']=round(fu[0],1); out['phases'][str(p)]['followup_max_days']=round(fu[-1],1)

# CIF at horizons among eligible (followup >= horizon)
out['cif']={}
for p in (1,3):
    out['cif'][str(p)]={}
    for h in (7,30,60,90):
        elig=[r for r in P[p] if r['followup_days']>=h]
        m=sum(1 for r in elig if r['state']=='merged' and r['event_days']<=h)
        c=sum(1 for r in elig if r['state']=='closed_unmerged' and r['event_days']<=h)
        d=m+c
        out['cif'][str(p)][str(h)]={'eligible_n':len(elig),'merged_by_h':m,'closed_by_h':c,
            'cif_merged_pct':round(100*m/len(elig),1) if elig else None,
            'cif_closed_pct':round(100*c/len(elig),1) if elig else None,
            'undecided_pct':round(100*(len(elig)-d)/len(elig),1) if elig else None,
            'merged_share_of_decided_by_h_pct':round(100*m/d,1) if d else None,'decided_by_h':d}

# Landmark decided-by-30 share among eligible >=30d followup (unified eligibility)
def landmark(p,h=30):
    elig=[r for r in P[p] if r['followup_days']>=h]
    dec=[r for r in elig if r['event_days'] is not None and r['event_days']<=h]
    m=sum(1 for r in dec if r['state']=='merged')
    return m,len(dec)
out['landmark30']={str(p):{'merged':landmark(p)[0],'decided':landmark(p)[1],
    'pct':round(100*landmark(p)[0]/landmark(p)[1],1),'wilson95':wilson(*landmark(p))} for p in (1,3)}
out['landmark30_diff_pp']=round(out['landmark30']['3']['pct']-out['landmark30']['1']['pct'],1)

# Complete-resolution bounds
out['bounds']={}
for p in (1,3):
    r_=rate(P[p]); lo=100*r_['merged']/r_['n']; hi=100*(r_['merged']+r_['open'])/r_['n']
    out['bounds'][str(p)]=[round(lo,1),round(hi,1)]

# Tipping point: how many Phase 3 opens must close unmerged for Wilson intervals to touch Phase 1 upper
def touch():
    p1=wilson(47,99)
    for k in range(0,28):
        lo=wilson(50,69+k)[0]
        if lo<=p1[1]: return k
    return None
out['tipping_p3_opens_to_close_for_wilson_touch']=touch()
# scenario: P3 opens resolve at P1 late-decision split (decisions after day 60 in P1: merged 6, closed 17)
late=[r for r in P[1] if r['event_days'] is not None and r['event_days']>60]
lm=sum(1 for r in late if r['state']=='merged'); lc=len(late)-lm
out['p1_late_decisions']={'merged':lm,'closed':lc}
exp_m=50+27*lm/(lm+lc); out['p3_scenario_final_rate_pct']=round(100*exp_m/(69+27),1)
exp_m1=47+78*lm/(lm+lc); out['p1_scenario_final_rate_pct']=round(100*exp_m1/177,1)

# Regrouping sensitivities
out['sensitivities']={}
out['sensitivities']['p3_excl_december']=rate([r for r in P[3] if r['created_at'][:7]!='2026-12'])
out['sensitivities']['june_only']=rate([r for r in rows if r['created_at'][:7]=='2026-06'])
out['sensitivities']['oct_nov']=rate([r for r in rows if r['created_at'][:7] in ('2026-10','2026-11')])
ext=[r for r in rows if r['owner']!='rtmalikian']
out['sensitivities']['external_p1']=rate([r for r in ext if r['phase']==1])
out['sensitivities']['external_p3']=rate([r for r in ext if r['phase']==3])
out['sensitivities']['sep_pooled_with_p3']=rate(P[2]+P[3])
out['sensitivities']['sep_pooled_with_p1']=rate(P[1]+P[2])

# Repo overlap
p1repos={r['repo'] for r in P[1]}; p2repos={r['repo'] for r in P[2]}; p3repos={r['repo'] for r in P[3]}
both=p1repos&p3repos
# Loop-2 provenance correction (2026-12-19): len(p3-p1)=31 counts repositories
# absent from Phase 1, not new to the record (3 first appeared in Phase 2);
# len(p1-p3)=70 counts Phase 1 repositories absent from Phase 3, not never
# revisited after Phase 1 (chroma-core/chroma was revisited in Phase 2).
out['repo_overlap']={'p1_repos':len(p1repos),'p2_repos':len(p2repos),'p3_repos':len(p3repos),'both':len(both),'both_list':sorted(both),
    'p3_absent_from_p1':len(p3repos-p1repos),'p3_new_to_record':len(p3repos-p1repos-p2repos),
    'p3_first_in_p2_list':sorted((p3repos-p1repos)&p2repos),
    'p3_prs_to_p1_repos':sum(1 for r in P[3] if r['repo'] in p1repos),
    'p1_not_in_p3':len(p1repos-p3repos),'p1_never_revisited_after_p1':len(p1repos-p2repos-p3repos),
    'p1_revisited_after_p1_list':sorted(p1repos&(p2repos|p3repos))}
out['sensitivities']['p3_absent_from_p1_only']=rate([r for r in P[3] if r['repo'] not in p1repos])
out['sensitivities']['p3_overlap_repos_only']=rate([r for r in P[3] if r['repo'] in p1repos])

# Leave-one-repo-out for P3 decided rate
loo=[]
for repo in sorted(p3repos):
    sub=[r for r in P[3] if r['repo']!=repo]; rr=rate(sub)
    loo.append({'dropped':repo,'pct':rr['merged_of_decided_pct'],'merged':rr['merged'],'decided':rr['decided']})
loo.sort(key=lambda x:x['pct'])
out['p3_leave_one_out_lowest5']=loo[:5]
# drop two 6/6 repos (claude-mem, lumose)
out['p3_drop_claudemem_lumose']=rate([r for r in P[3] if r['repo'] not in ('thedotmack/claude-mem','lumose-health/lumose')])

# Cluster bootstrap: crude decided difference and landmark30 difference
random.seed(20261216)
def cluster_diff(stat_fn, reps=4000):
    repos=sorted({r['repo'] for r in rows})
    by={repo:[r for r in rows if r['repo']==repo] for repo in repos}
    diffs=[]
    for _ in range(reps):
        sample=[]
        for repo in repos:
            sample.extend(by[random.choice(repos)])
        d=stat_fn(sample)
        if d is not None: diffs.append(d)
    diffs.sort()
    return [round(diffs[int(0.025*len(diffs))],1), round(diffs[int(0.975*len(diffs))],1)], round(100*sum(1 for d in diffs if d<=0)/len(diffs),1)
def crude(sample):
    def rr(p):
        sub=[r for r in sample if r['phase']==p]; d=sum(1 for r in sub if r['state']!='open')
        m=sum(1 for r in sub if r['state']=='merged')
        return 100*m/d if d else None
    a,b=rr(1),rr(3)
    return None if a is None or b is None else b-a
def lm30(sample):
    def rr(p):
        dec=[r for r in sample if r['phase']==p and r['followup_days']>=30 and r['event_days'] is not None and r['event_days']<=30]
        if not dec: return None
        return 100*sum(1 for r in dec if r['state']=='merged')/len(dec)
    a,b=rr(1),rr(3)
    return None if a is None or b is None else b-a
cb=cluster_diff(crude)
out['cluster_bootstrap_crude_diff']={'point_pp':round(crude(rows),1),'ci95':cb[0],'pct_le_zero':cb[1]}
cb=cluster_diff(lm30)
out['cluster_bootstrap_landmark30_diff']={'point_pp':round(lm30(rows),1),'ci95':cb[0],'pct_le_zero':cb[1]}

# --- Loop 2 additions (Gate 5 R2): ICC, per-rate and median cluster intervals,
# RQ4/Table 4 difference intervals. Resampling frame: all 110 repositories pooled.
def icc_decided(sample):
    from collections import defaultdict as _dd
    g=_dd(list)
    for r in sample:
        if r['state']!='open': g[r['repo']].append(1.0 if r['state']=='merged' else 0.0)
    g={k:v for k,v in g.items() if v}
    N=sum(len(v) for v in g.values()); k=len(g)
    if k<2 or N<=k: return None
    grand=sum(sum(v) for v in g.values())/N
    ssb=sum(len(v)*(sum(v)/len(v)-grand)**2 for v in g.values())
    ssw=sum(sum((x-sum(v)/len(v))**2 for x in v) for v in g.values())
    msb=ssb/(k-1); msw=ssw/(N-k)
    k0=(N-sum(len(v)**2 for v in g.values())/N)/(k-1)
    return round((msb-msw)/(msb+(k0-1)*msw),3)
out['icc_decided_outcome']={'all':icc_decided(rows),
    'phase1':icc_decided(P[1]),'phase3':icc_decided(P[3]),
    'repos_with_decided':len({r['repo'] for r in rows if r['state']!='open'})}

def cluster_ci(stat_fn, reps=4000):
    repos=sorted({r['repo'] for r in rows})
    by={repo:[r for r in rows if r['repo']==repo] for repo in repos}
    vals=[]
    for _ in range(reps):
        sample=[]
        for repo in repos: sample.extend(by[random.choice(repos)])
        v=stat_fn(sample)
        if v is not None: vals.append(v)
    vals.sort()
    return {'point':round(stat_fn(rows),1) if stat_fn(rows) is not None else None,
            'ci95':[round(vals[int(0.025*len(vals))],1),round(vals[int(0.975*len(vals))],1)],
            'pct_le_zero':round(100*sum(1 for v in vals if v<=0)/len(vals),1),'valid_resamples':len(vals)}
def decided_pct(sub):
    d=[r for r in sub if r['state']!='open']
    return 100*sum(1 for r in d if r['state']=='merged')/len(d) if d else None
out['cluster_rate_cis']={
 'overall':cluster_ci(lambda s: decided_pct(s)),
 'phase1':cluster_ci(lambda s: decided_pct([r for r in s if r['phase']==1])),
 'phase3':cluster_ci(lambda s: decided_pct([r for r in s if r['phase']==3]))}
def cond_median(state, phase=None):
    def f(s):
        d=sorted(r['event_days'] for r in s if r['state']==state and (phase is None or r['phase']==phase))
        return statistics.median(d) if d else None
    return f
out['cluster_median_cis']={}
for label,st,ph in [('pooled_merged','merged',None),('pooled_closed','closed_unmerged',None),
                    ('p1_merged','merged',1),('p1_closed','closed_unmerged',1),
                    ('p3_merged','merged',3),('p3_closed','closed_unmerged',3)]:
    f=cond_median(st,ph); c=cluster_ci(f); c['point']=round(f(rows),2)
    c['ci95']=[round(c['ci95'][0],2),round(c['ci95'][1],2)]; out['cluster_median_cis'][label]=c
out['cluster_merged_of_all_diff']=cluster_ci(lambda s:
    (lambda a,b: None if a is None or b is None else b-a)(
        (100*sum(1 for r in s if r['phase']==1 and r['state']=='merged')/sum(1 for r in s if r['phase']==1)) if any(r['phase']==1 for r in s) else None,
        (100*sum(1 for r in s if r['phase']==3 and r['state']=='merged')/sum(1 for r in s if r['phase']==3)) if any(r['phase']==3 for r in s) else None))

def newcombe_diff(k1,n1,k2,n2):
    # Newcombe (1998) interval for p2-p1 in percentage points, from Wilson bounds
    def wb(k,n):
        z=1.959964; p=k/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*((p*(1-p)/n+z*z/(4*n*n))**0.5)
        return (c-h)/d,(c+h)/d
    p1,p2=k1/n1,k2/n2; l1,u1=wb(k1,n1); l2,u2=wb(k2,n2); d=p2-p1
    lo=d-((p2-l2)**2+(u1-p1)**2)**0.5; hi=d+((u2-p2)**2+(p1-l1)**2)**0.5
    return {'diff_pp':round(100*d,1),'ci95':[round(100*lo,1),round(100*hi,1)]}
def md(sub): return (sum(1 for r in sub if r['state']=='merged'), sum(1 for r in sub if r['state']!='open'))
out['table4_newcombe_diffs']={
 'june_vs_phase3':newcombe_diff(*md([r for r in rows if r['created_at'][:7]=='2026-06']),*md(P[3])),
 'phase1_vs_oct_nov':newcombe_diff(*md(P[1]),*md([r for r in rows if r['created_at'][:7] in ('2026-10','2026-11')])),
 'external_p1_vs_p3':newcombe_diff(*md([r for r in ext if r['phase']==1]),*md([r for r in ext if r['phase']==3])),
 'phase1_vs_p3_excl_december':newcombe_diff(*md(P[1]),*md([r for r in P[3] if r['created_at'][:7]!='2026-12'])),
 'sep_with_p1_vs_p3':newcombe_diff(*md(P[1]+P[2]),*md(P[3])),
 'p1_vs_sep_with_p3':newcombe_diff(*md(P[1]),*md(P[2]+P[3])),
 'merged_of_all_p1_vs_p3':newcombe_diff(47,177,50,96)}

# RQ4: first vs repeat, phase-stratified; prior-outcome exposure at submission time
rows_sorted=sorted(rows,key=lambda r:r['created'])
seen={}
for r in rows_sorted:
    prior=seen.get(r['repo'],[])
    r['first_in_repo']=len(prior)==0
    # exposure by prior outcomes known at this PR's creation time
    prior_decided=[q for q in prior if q['event_days'] is not None and (q['merged_dt'] or q['closed_dt'])<=r['created']]
    if not prior: r['exposure']='first'
    elif any(q['state']=='merged' for q in prior_decided): r['exposure']='repeat_after_merge'
    elif any(q['state']=='closed_unmerged' for q in prior_decided): r['exposure']='repeat_after_close'
    else: r['exposure']='repeat_prior_pending'
    seen.setdefault(r['repo'],[]).append(r)
out['rq4']={}
out['rq4']['pooled_first']=rate([r for r in rows if r['first_in_repo']])
out['rq4']['pooled_repeat']=rate([r for r in rows if not r['first_in_repo']])
for p in (1,3):
    out['rq4'][f'phase{p}_first']=rate([r for r in P[p] if r['first_in_repo']])
    out['rq4'][f'phase{p}_repeat']=rate([r for r in P[p] if not r['first_in_repo']])
for e in ('first','repeat_after_merge','repeat_after_close','repeat_prior_pending'):
    out['rq4'][e]=rate([r for r in rows if r['exposure']==e])
def _diff(a,b):
    return None if a is None or b is None else b-a
out['rq4_cluster_diffs']={
 'pooled_repeat_minus_first':cluster_ci(lambda s:_diff(decided_pct([r for r in s if r['first_in_repo']]),decided_pct([r for r in s if not r['first_in_repo']]))),
 'phase1_repeat_minus_first':cluster_ci(lambda s:_diff(decided_pct([r for r in s if r['phase']==1 and r['first_in_repo']]),decided_pct([r for r in s if r['phase']==1 and not r['first_in_repo']]))),
 'phase3_repeat_minus_first':cluster_ci(lambda s:_diff(decided_pct([r for r in s if r['phase']==3 and r['first_in_repo']]),decided_pct([r for r in s if r['phase']==3 and not r['first_in_repo']]))),
 'after_merge_minus_after_close':cluster_ci(lambda s:_diff(decided_pct([r for r in s if r['exposure']=='repeat_after_close']),decided_pct([r for r in s if r['exposure']=='repeat_after_merge']))),
 'after_merge_minus_prior_pending':cluster_ci(lambda s:_diff(decided_pct([r for r in s if r['exposure']=='repeat_prior_pending']),decided_pct([r for r in s if r['exposure']=='repeat_after_merge'])))}
out['rq4_newcombe']={'pooled_repeat_minus_first':newcombe_diff(*md([r for r in rows if r['first_in_repo']]),*md([r for r in rows if not r['first_in_repo']]))}
# Tier difference (5+ minus 1-PR), cluster bootstrap
_repocount={}
for r in rows: _repocount[r['repo']]=_repocount.get(r['repo'],0)+1
out['tier_cluster_diff']=cluster_ci(lambda s:_diff(
    decided_pct([r for r in s if _repocount[r['repo']]==1]),
    decided_pct([r for r in s if _repocount[r['repo']]>=5])))
# Churn quartiles from the PR-size evidence pass (for Table 7)
import os
_ps='evidence/pr_size.csv' if os.path.exists('evidence/pr_size.csv') else 'pr_size.csv'
if os.path.exists(_ps):
    _sz=list(csv.DictReader(open(_ps)))
    out['pr_size_churn']={}
    for ph in ('1','2','3'):
        ch=sorted(int(r['additions'])+int(r['deletions']) for r in _sz if r['phase']==ph)
        if ch:
            q=lambda f: round(ch[min(len(ch)-1,int(f*len(ch)))],0)
            out['pr_size_churn'][ph]={'n':len(ch),'median':statistics.median(ch),'p25':q(0.25),'p75':q(0.75)}

# Time to decision conditional, by phase; CIF already above
out['ttd']={}
for label,sub in [('merged',[r for r in rows if r['state']=='merged']),('closed',[r for r in rows if r['state']=='closed_unmerged'])]:
    d=sorted(r['event_days'] for r in sub)
    out['ttd'][label]={'n':len(d),'median':round(statistics.median(d),2),'p25':round(d[len(d)//4],2),'p75':round(d[3*len(d)//4],2),
        'le1':sum(1 for x in d if x<=1),'le7':sum(1 for x in d if x<=7),'le30':sum(1 for x in d if x<=30),'gt60':sum(1 for x in d if x>60)}
for p in (1,3):
    for label,st in [('merged','merged'),('closed','closed_unmerged')]:
        d=sorted(r['event_days'] for r in P[p] if r['state']==st)
        out['ttd'][f'p{p}_{label}']={'n':len(d),'median':round(statistics.median(d),2) if d else None}

# Open ages by phase
out['open_age']={}
for p in (1,2,3):
    ages=sorted(r['followup_days'] for r in P[p] if r['state']=='open')
    out['open_age'][str(p)]={'n':len(ages),'median':round(statistics.median(ages),1) if ages else None,
        'gt90':sum(1 for a in ages if a>90),'gt180':sum(1 for a in ages if a>180)}
ages=sorted(r['followup_days'] for r in rows if r['state']=='open')
out['open_age']['all']={'n':len(ages),'median':round(statistics.median(ages),1),'gt90':sum(1 for a in ages if a>90),'gt180':sum(1 for a in ages if a>180)}
# Inactivity ages from updated_at (deposited in the dataset since the Gate 6 fix)
inact=sorted((EXTRACT-datetime.fromisoformat(r['updated_at'].replace('Z','+00:00'))).total_seconds()/86400 for r in rows if r['state']=='open' and r.get('updated_at'))
out['open_inactivity']={'n':len(inact),'median_days':round(statistics.median(inact),1),'gt90':sum(1 for a in inact if a>90),'gt180':sum(1 for a in inact if a>180)}

# Comments
out['comments']={}
for label,st in [('merged','merged'),('closed','closed_unmerged'),('open','open')]:
    c=sorted(int(r['comments']) for r in rows if r['state']==st)
    out['comments'][label]={'n':len(c),'median':statistics.median(c),'p25':c[len(c)//4],'p75':c[3*len(c)//4],
        'mean':round(statistics.mean(c),2),'max':c[-1],'zero':sum(1 for x in c if x==0),'one':sum(1 for x in c if x==1)}

# Tiers and never-decided split
from collections import Counter, defaultdict
byrepo=defaultdict(list)
for r in rows: byrepo[r['repo']].append(r)
never_decided=[k for k,v in byrepo.items() if all(r['state']=='open' for r in v)]
decided_none_merged=[k for k,v in byrepo.items() if any(r['state']!='open' for r in v) and not any(r['state']=='merged' for r in v)]
out['repo_split']={'total_repos':len(byrepo),'never_decided':len(never_decided),'prs_in_never_decided':sum(len(byrepo[k]) for k in never_decided),
    'decided_none_merged':len(decided_none_merged),'ever_merged':sum(1 for v in byrepo.values() if any(r['state']=='merged' for r in v)),
    'p1_open_in_never_decided':sum(1 for r in P[1] if r['state']=='open' and r['repo'] in set(never_decided))}
def tier(sub_repos):
    return rate([r for k in sub_repos for r in byrepo[k]])
out['tiers']={'one_pr':tier([k for k,v in byrepo.items() if len(v)==1]),
    'two_to_four':tier([k for k,v in byrepo.items() if 2<=len(v)<=4]),
    'five_plus':tier([k for k,v in byrepo.items() if len(v)>=5])}
out['concentration']={'repos_5plus':sum(1 for v in byrepo.values() if len(v)>=5),
    'prs_in_5plus':sum(len(v) for v in byrepo.values() if len(v)>=5),
    'merges_in_5plus':sum(1 for k,v in byrepo.items() if len(v)>=5 for r in v if r['state']=='merged')}

# Monthly with decided fraction + median followup
out['monthly']={}
for m in sorted({r['created_at'][:7] for r in rows}):
    sub=[r for r in rows if r['created_at'][:7]==m]; rr=rate(sub)
    rr['median_followup_days']=round(statistics.median([r['followup_days'] for r in sub]),1)
    out['monthly'][m]=rr

# Domain rates (from domain_classification.csv)
dom={r['repo']:r['domain'] for r in csv.DictReader(open('domain_classification.csv'))}
out['domains']={}
for d in sorted(set(dom.values())):
    sub=[r for r in rows if dom.get(r['repo'])==d]; rr=rate(sub)
    rr['repos']=sum(1 for k,v in dom.items() if v==d)
    out['domains'][d]=rr

json.dump(out,open('analysis_revision.json','w'),indent=1)
print(json.dumps({k:out[k] for k in ('landmark30','landmark30_diff_pp','bounds','tipping_p3_opens_to_close_for_wilson_touch','p3_scenario_final_rate_pct','cluster_bootstrap_crude_diff','cluster_bootstrap_landmark30_diff','repo_overlap','repo_split')},indent=1))
print(json.dumps(out['cif'],indent=1))
print(json.dumps(out['rq4'],indent=1)[:3000])
