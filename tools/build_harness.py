"""Build a headless test copy of the game.

Usage: python3 build_harness.py ../index.html runs/test.html
Adds a window.H.run(options, maxFrames, strategy) hook that plays a full game
without a browser UI and returns weekly stats.
"""
import sys
src=open(sys.argv[1]).read()
src=src.replace("rt[route]++;","rt[route]++;window.INC=window.INC||{c:0,o:0};window.INC[h.cp?'c':'o']++;",1)
src=src.replace("function log(t){","function log(t){(window.LOGS=window.LOGS||[]).push([frame,t]);",1)
hook=r"""
window.H={run:function(opt,maxF,strategy){
 for(var k in opt){var e=$(k);if(e.type==='checkbox')e.checked=opt[k];else e.value=opt[k]}
 window.LOGS=[];reset();
 function decide(){decSel.forEach(function(r){var os=[].map.call(r[2].options,function(o){return o.value});r[2].value=(strategy==='auto')?os[0]:os[Math.random()*os.length|0]});
  if(strategy!=='auto')leaders.forEach(function(L){if(L.fallen)return;for(var t=0;t<6;t++){var k=CUP[Math.random()*CUP.length|0][0],c=upCost(L.up[k]);if(L.up[k]<3&&L.cash>=c){L.cash-=c;L.up[k]++}}});
  if(strategy!=='auto')leaders.forEach(function(L){L.auto=false});startWeek()}
 if(deciding)decide();
 var weeks=[],wf=TOTAL/(+$('gW').value),fate=[],t0=performance.now();
 while(!over&&frame<TOTAL&&frame<(maxF||1e9)){step();
  var wkn=Math.floor(frame/wf);if(wkn>curWk&&frame<TOTAL){curWk=wkn;checkFallen();var c=count();weeks.push([wkn,c.h,c.i,c.z,leaders.filter(function(L){return !L.fallen}).length,Math.round(IF.grid),Math.round(IF.roads),plants.filter(function(p){return p.melt}).length,(function(){var am=0,am0=0,dry=0,cp=0,wn=0,wo=0,mu=0,hold=0;camps.forEach(function(q){am+=q.am||0;am0+=q.am0||0;if((q.am||0)<1)dry++;cp+=q.pop});agents.forEach(function(x){if((x.t==='h'||x.t==='a')&&!x.cp){wn++;if(x.t==='a'&&x.am!==undefined&&x.am<1)wo++}if(x.t==='z'&&x.mut)mu++});return[Math.round(am/Math.max(1,am0)*100),dry,camps.length,cp,wn,wo,mu,RB.on?1:0,RB.res,RB.back,MU.hot?1:0,(typeof EVT!=='undefined'?JSON.parse(JSON.stringify(EVT)):{})]})()]);if(openWeek())decide()}}
 var c=count();
 return {ms:Math.round(performance.now()-t0),week:+(frame/wf).toFixed(2),over:over,banner:$('banner').innerText,end:[c.h,c.i,c.z],weeks:weeks,fate:fate,
  reals:leaders.map(function(L){return[L.fallen,L.camp.pop,Math.round(L.cash),Object.keys(L.up).reduce(function(s,k){return s+L.up[k]},0),L.pol.exp]}),
  kills:kills,rt:rt,fights:fights,dF:dF,dW:dW,dK:dK,dO:dO,dI:dI,dS:dS,retired:retired,rotted:rotted,breaches:breaches,refused:refused,earned:Math.round(earned),spent:Math.round(spent),
  fuel:camps.map(function(c){return Math.round(c.fu/c.fu0*100)}),IF:{r:Math.round(IF.roads),b:Math.round(IF.build),p:Math.round(IF.plumb),g:Math.round(IF.grid)},melt:plants.filter(function(p){return p.melt}).length,dam:dams.filter(function(d){return d.fail}).length,colN:colN,
  camps:camps.map(function(c){return[c.pop,Math.round(c.food/c.f0*100),Math.round(c.w/c.w0*100),Math.round(c.fu/c.fu0*100),Math.round(c.nz)]}),V:V,logs:window.LOGS,inc:window.INC,trades:trades}
}};
"""
tail="reset();deciding=false;$('dec').style.display='none';running=false;tsig='';loop();"
assert tail in src
src=src.replace(tail,"reset();deciding=false;$('dec').style.display='none';running=false;tsig='';"+hook)
open(sys.argv[2],'w').write(src)
