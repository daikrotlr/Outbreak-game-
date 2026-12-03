"""Play N headless games and save the results as JSON.

Usage: python3 run_games.py '{"nR":3}' 6 auto runs/out.json
Strategy is "auto" (camp council decides) or "random" (random orders and upgrades).
"""
import json,sys
from playwright.sync_api import sync_playwright
import os
SP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'runs')
opt=json.loads(sys.argv[1]); n=int(sys.argv[2]); strat=sys.argv[3]; out=sys.argv[4]
res=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for i in range(n):
        pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+SP+'/test.html'); pg.wait_for_timeout(200)
        r=pg.evaluate('([o,s])=>{var r=H.run(o,0,s);r.logs=r.logs.length;return r}',[opt,strat]); r['errs']=errs; r['strat']=strat; res.append(r); pg.close()
    b.close()
json.dump(res,open(out,'w'))
