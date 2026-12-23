"""Week 10 figures v2. All values recomputed from week10_pr_dataset.csv.
Extraction instant 2026-12-16T18:00:00Z. No in-artwork titles."""
import csv, json, os, statistics
os.makedirs('figures', exist_ok=True)
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

EXTRACT = datetime(2026,12,16,18,0,0,tzinfo=timezone.utc)
rows = list(csv.DictReader(open('week10_pr_dataset.csv')))
for r in rows:
    r['created'] = datetime.fromisoformat(r['created_at'].replace('Z','+00:00'))
    r['merged_dt'] = datetime.fromisoformat(r['merged_at'].replace('Z','+00:00')) if r['merged_at'] else None
    r['closed_dt'] = datetime.fromisoformat(r['closed_at'].replace('Z','+00:00')) if r['closed_at'] else None
    r['followup'] = (EXTRACT-r['created']).total_seconds()/86400
    r['event_days'] = None
    if r['state']=='merged': r['event_days']=(r['merged_dt']-r['created']).total_seconds()/86400
    elif r['state']=='closed_unmerged': r['event_days']=(r['closed_dt']-r['created']).total_seconds()/86400
    m=r['created_at'][:7]
    PHASE_BY_MONTH={'2026-05':1,'2026-06':1,'2026-07':1,'2026-09':2,'2026-10':3,'2026-11':3,'2026-12':3}
    if m not in PHASE_BY_MONTH:
        raise ValueError(f'Unmapped creation month {m}: restate phase rules before rerunning')
    r['phase']=PHASE_BY_MONTH[m]

plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
C_M='#1a7f4b'; C_C='#b03a2e'; C_O='#7f8c8d'

# Figure 1: monthly cohorts, fixed May-Dec axis incl August zero
months=['2026-05','2026-06','2026-07','2026-08','2026-09','2026-10','2026-11','2026-12']
labels=['May','Jun','Jul','Aug','Sep','Oct','Nov','Dec*']
m_=[];c_=[];o_=[]
for m in months:
    sub=[r for r in rows if r['created_at'][:7]==m]
    m_.append(sum(1 for r in sub if r['state']=='merged'))
    c_.append(sum(1 for r in sub if r['state']=='closed_unmerged'))
    o_.append(sum(1 for r in sub if r['state']=='open'))
fig,ax=plt.subplots(figsize=(7.2,3.4))
x=range(len(months))
ax.bar(x,m_,color=C_M,label='Merged')
ax.bar(x,c_,bottom=m_,color=C_C,label='Closed without merge')
ax.bar(x,o_,bottom=[a+b for a,b in zip(m_,c_)],color=C_O,label='Open at extraction')
for i,(a,b,cc) in enumerate(zip(m_,c_,o_)):
    tot=a+b+cc
    if tot: ax.text(i,tot+3,str(tot),ha='center',fontsize=8)
ax.set_xticks(list(x)); ax.set_xticklabels(labels)
ax.set_ylabel('Pull requests created')
ax.set_ylim(0,175)
ax.legend(frameon=False,ncol=3,loc='upper right',fontsize=8)
fig.tight_layout(); fig.savefig('figures/figure1-monthly-cohorts.png',dpi=220); plt.close(fig)

# Figure 2: phase rates, two panels: crude decided-only and 30-day landmark
def wilson(k,n):
    z=1.959964; p=k/n; d=1+z*z/n; cc=p+z*z/(2*n); h=z*((p*(1-p)/n+z*z/(4*n*n))**0.5)
    return 100*(cc-h)/d,100*(cc+h)/d
fig,axes=plt.subplots(1,2,figsize=(7.2,3.4),sharey=True)
for ax,mode,title in [(axes[0],'crude','Decided by extraction'),(axes[1],'lm','Decided within 30 days')]:
    vals=[];los=[];his=[];ns=[]
    for p in (1,2,3):
        if mode=='crude':
            dec=[r for r in rows if r['phase']==p and r['state']!='open']
        else:
            dec=[r for r in rows if r['phase']==p and r['followup']>=30 and r['event_days'] is not None and r['event_days']<=30]
        k=sum(1 for r in dec if r['state']=='merged'); n=len(dec)
        lo,hi=wilson(k,n); vals.append(100*k/n); los.append(100*k/n-lo); his.append(hi-100*k/n); ns.append((k,n))
    # Phase 2 (7 decided cases) is counts-only under the small-cell rule: no bar drawn
    ax.bar([0,2],[vals[0],vals[2]],color=['#4a6fa5','#1a7f4b'],width=0.55)
    ax.errorbar([0,2],[vals[0],vals[2]],yerr=[[los[0],los[2]],[his[0],his[2]]],fmt='none',ecolor='black',capsize=4,lw=1)
    for i,(v,(k,n)) in enumerate(zip(vals,ns)):
        if i==1:
            ax.text(i,8,f'{k}/{n} decided\n(% suppressed, n<10;\nno bar drawn)',ha='center',fontsize=7)
        else:
            ax.text(i,v+his[i]+3,f'{v:.1f}%\n{k}/{n}',ha='center',fontsize=8)
    ax.set_xticks([0,1,2]); ax.set_xticklabels(['Phase 1\nMay–Jul','Phase 2\nSep','Phase 3\nOct–Dec'],fontsize=8)
    ax.set_title(title,fontsize=9)
    ax.set_ylim(0,125)
axes[0].set_ylabel('Merged share of decided cases (%)')
axes[1].tick_params(labelleft=True)
fig.tight_layout(); fig.savefig('figures/figure2-phase-merge-share.png',dpi=220); plt.close(fig)

# Figure 3: cumulative incidence by phase (merge and closure), eligible-corrected step curves
def aalen_johansen(sub, tmax=90):
    # event times: (time, kind) kind 1=merge 2=close; censoring at followup for open
    events=sorted({r['event_days'] for r in sub if r['event_days'] is not None and r['event_days']<=tmax})
    S=1.0; cifm=0.0; cifc=0.0
    xs=[0.0]; ym=[0.0]; yc=[0.0]
    for t in events:
        Y=sum(1 for r in sub if (r['event_days'] is None and r['followup']>=t) or (r['event_days'] is not None and r['event_days']>=t))
        dm=sum(1 for r in sub if r['state']=='merged' and r['event_days']==t)
        dc=sum(1 for r in sub if r['state']=='closed_unmerged' and r['event_days']==t)
        if Y==0: break
        cifm+=S*dm/Y; cifc+=S*dc/Y
        S*=1-(dm+dc)/Y
        xs+=[t,t]; ym+=[ym[-1],100*cifm]; yc+=[yc[-1],100*cifc]
    xs.append(tmax); ym.append(ym[-1]); yc.append(yc[-1])
    return xs,ym,yc
fig,axes=plt.subplots(1,2,figsize=(7.2,3.4),sharey=True)
for ax,p in zip(axes,(1,3)):
    sub=[r for r in rows if r['phase']==p]
    if p==3:
        # Truncate at the last Phase 3 event (65.0 days); maximum follow-up 75.1 days.
        # Segment beyond day 60 rests on a risk set of 5 or fewer and is drawn dashed.
        xs,ym,yc=aalen_johansen(sub,tmax=65.1)
        cut=[i for i,x in enumerate(xs) if x<=60][-1]
        # insert a day-60 breakpoint so the dashed segment starts exactly at day 60
        xs_s=xs[:cut+1]+[60.0]; ym_s=ym[:cut+1]+[ym[cut]]; yc_s=yc[:cut+1]+[yc[cut]]
        xs_d=[60.0]+xs[cut+1:]; ym_d=[ym[cut]]+ym[cut+1:]; yc_d=[yc[cut]]+yc[cut+1:]
        ax.plot(xs_s,ym_s,color=C_M,lw=2,label='Merged')
        ax.plot(xs_s,yc_s,color=C_C,lw=2,label='Closed without merge')
        ax.plot(xs_d,ym_d,color=C_M,lw=2,ls='--')
        ax.plot(xs_d,yc_d,color=C_C,lw=2,ls='--')
        ax.set_xlim(0,165)
        ax.text(0.97,0.06,'Dashed beyond day 60:\nrisk set 5 or fewer.\nCurves end at last event (day 65).',transform=ax.transAxes,ha='right',va='bottom',fontsize=6.5,
                bbox=dict(boxstyle='round,pad=0.3',fc='white',ec='#999999',alpha=0.9))
    else:
        xs,ym,yc=aalen_johansen(sub,tmax=165)
        ax.plot(xs,ym,color=C_M,lw=2,label='Merged')
        ax.plot(xs,yc,color=C_C,lw=2,label='Closed without merge')
        ax.set_xlim(0,165)
    ax.set_xlabel('Days since creation'); ax.set_ylim(0,80)
    ax.set_title(f'Phase {p} (n={len(sub)})',fontsize=9)
    ax.grid(alpha=0.25)
axes[0].set_ylabel('Cumulative incidence (%)')
axes[0].legend(frameon=False,fontsize=8,loc='upper left')
fig.tight_layout(); fig.savefig('figures/figure3-cumulative-incidence.png',dpi=220); plt.close(fig)

# Figure 4: cumulative opened / merged / closed-unmerged over calendar time
fig,ax=plt.subplots(figsize=(7.2,3.4))
opened=sorted(r['created'] for r in rows)
merged=sorted(r['merged_dt'] for r in rows if r['merged_dt'])
closed=sorted(r['closed_dt'] for r in rows if r['state']=='closed_unmerged')
def step(ax,ts,color,label):
    xs=[ts[0]]; ys=[0]
    for i,t in enumerate(ts,1): xs+=[t,t]; ys+=[i-1,i]
    ax.plot(xs,ys,color=color,lw=1.8,label=label)
step(ax,opened,'#4a6fa5','Opened (285)')
step(ax,merged,C_M,'Merged (102)')
step(ax,closed,C_C,'Closed without merge (73)')
ax.set_ylabel('Cumulative pull requests')
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
fig.autofmt_xdate(rotation=30)
ax.legend(frameon=False,fontsize=8,loc='upper left')
ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig('figures/figure4-cumulative.png',dpi=220); plt.close(fig)
print('figures written')
