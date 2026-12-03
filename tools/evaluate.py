"""Score the game's balance over many headless games.

Usage: NG=6 python3 evaluate.py TAG
Runs NG games with the camp council deciding and NG with random orders, then
prints penalty scores (lower is better) and how often each disaster happened.
Set RESCORE=1 to rescore saved results without replaying.
"""
import json,sys,subprocess,statistics as st,os,time
HERE=os.path.dirname(os.path.abspath(__file__))
SP=os.path.join(HERE,'runs');os.makedirs(SP,exist_ok=True)
GAME=os.path.join(HERE,'..','index.html')
tag=sys.argv[1]; opt=sys.argv[2] if len(sys.argv)>2 else '{"nR":3}'
RS=os.environ.get('RESCORE')
if not RS: subprocess.run(['python3',os.path.join(HERE,'build_harness.py'),GAME,os.path.join(SP,'test.html')],check=True)
t0=time.time()
NG=int(os.environ.get('NG','3'));PR=int(os.environ.get('PR','1'))
ps=[] if RS else [subprocess.Popen(['python3',os.path.join(HERE,'run_games.py'),opt,str(NG),s,f'{SP}/ev_{tag}_{s}_{k}.json'],cwd=SP) for s in ('auto','random') for k in range(PR)]
for p in ps: p.wait()
R=[]
for s in ('auto','random'):
    if RS: R+=json.load(open(f'{SP}/ev_{tag}_{s}.json')); continue
    L=[]
    for k in range(PR): L+=json.load(open(f'{SP}/ev_{tag}_{s}_{k}.json'))
    json.dump(L,open(f'{SP}/ev_{tag}_{s}.json','w')); R+=L
NH=1200
def clip(x): return max(0.0,min(1.0,x))
early=[1.0 if (r['over'] and r['week']<52) else (0.5 if r['over'] and r['week']<156 else 0.0) for r in R]
w1=[(r['weeks'][0][1]/NH if r['weeks'] else 0) for r in R]
cv=st.pstdev(w1)/max(1e-6,st.mean(w1))
endf=[r['end'][0]/NH for r in R]
def band(x): return 0 if .2<=x<=.45 else clip((0.2-x)/.2 if x<.2 else (x-.45)/.3)
dead=[]
for r in R:
    ws=r['weeks']; 
    dead.append(sum(1 for w in ws if w[3]<5)/max(1,len(ws)))
cash=[]
for r in R:
    for c in r['reals']:
        if not c[0]: cash.append(c[2])
tr=[r['trades']['ok'] for r in R]
camps_auto=[c for r in R if r['strat']=='auto' for c in r['reals']]
surv=sum(1 for c in camps_auto if not c[0])/max(1,len(camps_auto))
P={'early_wipes':st.mean(early),'week1_swing':clip(cv),'end_band':st.mean(band(x) for x in endf),
   'dead_air':st.mean(clip(max(0,d-.2)/.8) for d in dead),'unspent':clip((st.mean(cash) if cash else 0)/21600),
   'trade':st.mean(clip(1-t/20) for t in tr),'council_camps':0 if .5<=surv<=.9 else clip((0.5-surv)/.5 if surv<.5 else (surv-.9)/.4)}
score=st.mean(P.values())
def isrb(w): return len(w)>8 and len(w[8])>7 and w[8][7]==1
dead2=[]
for r in R:
    ws=[w for w in r['weeks'] if not isrb(w)]
    dead2.append(sum(1 for w in ws if w[3]<5)/max(1,len(ws)))
reach=sum(1 for r in R if any(isrb(w) for w in r['weeks']))/len(R)
rbg=[r for r in R if any(isrb(w) for w in r['weeks'])]
back=(sum(1 for r in rbg if r['weeks'][-1][8][9]>0)/len(rbg)) if rbg else 0
def band2(r):
    x=r['end'][0]/NH; ws=r['weeks']; thriving=bool(ws) and isrb(ws[-1])
    hi=.6 if thriving else .45
    return 0 if .2<=x<=hi else clip((0.2-x)/.2 if x<.2 else (x-hi)/.3)
P2=dict(P); P2['end_band']=st.mean(band2(r) for r in R); P2['dead_air']=st.mean(clip(max(0,d-.2)/.8) for d in dead2)
P2['rebuild_reach']=0 if .3<=reach<=.8 else clip((.3-reach)/.3 if reach<.3 else (reach-.8)/.2)
P2['comeback']=0 if (not rbg or .15<=back<=.6) else clip((.15-back)/.15 if back<.15 else (back-.6)/.4)
score2=st.mean(P2.values())
print(f"[{tag}] score_v1={score:.3f}  score_v2={score2:.3f}  games={len(R)}  ({time.time()-t0:.0f}s)")
for k,v in P2.items(): print(f"   {k:14s} {v:.2f}")
print('   rebuild reach',round(reach,2),' comeback',round(back,2),' dead2',[round(x,2) for x in dead2])
print('   raw: week1', [round(x,2) for x in w1],' end',[round(x,2) for x in endf],' dead',[round(x,2) for x in dead],' trades',tr,' councilSurv',round(surv,2),' cash',[round(c) for c in cash],' over',[(r['over'],round(r['week'],1)) for r in R],' errs',[r['errs'][:1] for r in R if r['errs']])
EV={}
for r in R:
    ws=r['weeks']
    if ws and len(ws[-1])>8 and len(ws[-1][8])>11 and isinstance(ws[-1][8][11],dict):
        for k,v in ws[-1][8][11].items(): EV.setdefault(k,[]).append(v)
if EV: print('   EVENTS per game (mean / max):',', '.join(f"{k} {st.mean(v):.1f}/{max(v)}" for k,v in EV.items()))
json.dump({'tag':tag,'score':score,'score2':score2,'P':P2},open(f'{SP}/score_{tag}.json','w'))
