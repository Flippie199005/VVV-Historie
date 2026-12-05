/* logic.js — berekeningen van de VVV-historiesite.
 * Deze functies zijn LETTERLIJK overgenomen uit site/index.html (commit 951c229).
 * Niet aanpassen: de uitkomsten moeten gelijk blijven aan de huidige site (zie pipeline/test_claude.js).
 * Weergavehulpjes die deze functies aanroepen (plink, mlink, tlink, slink, badge, resPill, mediaFor, CR)
 * staan in app.js; links in de oude vorm (#wedstrijd-12) worden daar omgezet naar de vaste URL's.
 */
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const MON=['jan','feb','mrt','apr','mei','jun','jul','aug','sep','okt','nov','dec'];
const DAY=['zo','ma','di','wo','do','vr','za'];
const pd=s=>{const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)};
const fd=s=>{const d=pd(s);return `${DAY[d.getDay()]} ${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`};
const fds=s=>{if(s==='?')return 'datum onbekend';const d=pd(s);return `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`};
const nf=n=>n==null?'':Number(n).toLocaleString('nl-NL');
const pct=(a,b)=>b?Math.round(a*100/b)+'%':'–';
let D,M,P,S,O,C,FIRST,T=[],TI={},ST=[],SP={};const DECOPEN=new Set();
function mins(m){
  const lu=m.lu||[];if(!lu.length)return;
  const num=(t,k)=>{const r=new RegExp(k+'\\s*\\*?(\\d+)').exec(t);return r?Math.min(+r[1],120):null};
  let L=/verlenging|n\.v\./i.test(m.note||'')?120:90;
  for(const l of lu){const t=String(l[5]||'');const a=num(t,'I'),b=num(t,'U');if((a||0)>95||(b||0)>95)L=120}
  m.len=L;
  for(const l of lu){const t=String(l[5]||'');const hi=/I/.test(t),hu=/U/.test(t);
    l.inM=l[1]?0:num(t,'I');l.outM=hu?num(t,'U'):null;
    let en=hu?l.outM:L,st=l.inM;
    if(st==null||en==null||(!hu&&(l[4]>0||l[3]>=2)))l.mn=null;
    else l.mn=Math.max(0,Math.min(en,L)-Math.min(st,L));
    l.inv=!l[1];
  }
}
function minf(r){return r.minK?nf(r.min)+(r.minK<(r.a??r.apps)?'*':''):'?'}
function rol(l){if(!l)return '';const x=l[1]?'Basis':'Ingevallen'+(l.inM!=null?' '+l.inM+"'":'');return x+(l.outM!=null?', eruit '+l.outM+"'":(/U/.test(String(l[5]||''))?', gewisseld':''))+((l[4]>0||l[3]>=2)?', rood':'')}
const NRM=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
function seasonOf(d){const y=+d.slice(0,4),m=+d.slice(5,7);return m>=7?y+'-'+(y+1):(y-1)+'-'+y}
function compCode(c){c=c||'';if(/play|nacomp/i.test(c))return 'P';if(/beker|cup|pokal/i.test(c))return 'B';if(/europ|uefa|conference|intertoto/i.test(c))return 'E';if(/vriend/i.test(c))return 'V';return 'C'}
function unpack(d){
  if(d.fmt!==2)return;const K=['VVV-Venlo','VVV','FC VVV'];
  d.matches.forEach((m,i)=>{m.id=i;if(!m.s)m.s=seasonOf(m.d);if(!m.n){const k=K[m.k||0];m.n=m.h?k+' - '+m.o:m.o+' - '+k}delete m.k;
    if(m.lu)for(const l of m.lu){while(l.length<5)l.push(0);if(l.length<6)l.push('')}
    if(m.ev)for(const e of m.ev)if(e.p==null&&e.i!=null)e.p=d.players[e.i].n});
  d.fmt=1;
}
function prep(d){
  D=d;M=d.matches;P=d.players.map((p,i)=>({...p,i,apps:0,st:0,inv:0,min:0,minK:0,g:0,y:0,r:0,first:null,last:null,seasons:new Set(),gm:[]}));
  for(const m of M){
    m.cnt=m.c!=='X'&&m.c!=='V';m.fr=m.c==='V';m.res=m.gf==null?'':m.gf>m.ga?'W':m.gf<m.ga?'V':'G';m.y=+m.d.slice(0,4);m.md=m.d.slice(5);
    m.opp=m.n.split(' - ')[m.h?1:0];
    if(!m.cnt)continue;
    const hasLu=m.lu&&m.lu.length;
    mins(m);
    for(const l of m.lu||[]){const p=P[l[0]];p.apps++;if(l[1])p.st++;else p.inv++;if(l.mn!=null){p.min+=l.mn;p.minK++}p.g+=l[2];p.y+=l[3];p.r+=l[4];p.seasons.add(m.s);if(!p.first)p.first=m;p.last=m;if(l[2])p.gm.push([m,l[2]]);}
    if(!hasLu&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null){P[e.i].g++;P[e.i].gm.push([m,1]);}
  }
  for(const p of P){if(p.b&&p.first){p.debAge=age(p.b,p.first.d);p.lastAge=age(p.b,p.last.d)}}
  S={};for(const m of M){if(!m.cnt)continue;const s=S[m.s]||(S[m.s]={s:m.s,lv:d.levels[m.s]||'',lab:d.labels[m.s]||'',n:0,W:0,G:0,V:0,gf:0,ga:0,cn:0,cW:0,cG:0,cV:0,att:[],ms:[]});s.n++;s[m.res]++;s.gf+=m.gf;s.ga+=m.ga;s.ms.push(m);if(m.c==='C'){s.cn++;s['c'+m.res]++;if(m.h&&m.a)s.att.push(m.a)}}
  for(const m of M){if(m.fr){const s=S[m.s]||(S[m.s]={s:m.s,lv:d.levels[m.s]||'',lab:d.labels[m.s]||'',n:0,W:0,G:0,V:0,gf:0,ga:0,cn:0,cW:0,cG:0,cV:0,att:[],ms:[]});(s.fr=s.fr||[]).push(m)}}
  O={};for(const m of M){if(!m.cnt)continue;const o=O[m.o]||(O[m.o]={o:m.o,n:0,W:0,G:0,V:0,gf:0,ga:0,ms:[]});o.n++;o[m.res]++;o.gf+=m.gf;o.ga+=m.ga;o.ms.push(m)}
  O=Object.values(O).sort((a,b)=>b.n-a.n);O.forEach((o,i)=>o.id=i);
  C={};for(const m of M){if(!m.cnt||!m.tr)continue;const c=C[m.tr]||(C[m.tr]={n:m.tr,m:0,W:0,G:0,V:0,from:m.d,to:m.d});c.m++;c[m.res]++;c.to=m.d}
  FIRST=M.find(m=>m.cnt);
  ST=(d.staff||[]).map((x,i)=>({...x,i}));SP={};for(const x of ST)(SP[x.n]=SP[x.n]||[]).push(x);
  T=[];TI={};let prev=null;
  for(const m of M){if(!m.cnt||!m.tr)continue;let t=TI[m.tr];if(t==null){t=TI[m.tr]=T.length;T.push({n:m.tr,i:t,ms:[],W:0,G:0,V:0,gf:0,ga:0,st:[],info:(SP[m.tr]||[]).find(x=>x.f==='T')})}
    const o=T[t];o.ms.push(m);o[m.res]++;o.gf+=m.gf;o.ga+=m.ga;
    if(prev!==m.tr||!o.st.length||prev===null){if(prev!==m.tr)o.st.push({a:m,b:m,n:0,W:0,G:0,V:0})}
    const sx=o.st[o.st.length-1];sx.b=m;sx.n++;sx[m.res]++;prev=m.tr}
}
const tdead=n=>{const t=TI[n]!=null?T[TI[n]]:null;return !!(t&&t.info&&t.info.dd)};
function rng(ss){const ys=[...new Set(ss.map(s=>+s.slice(0,4)))].sort((a,b)=>a-b);const out=[];for(const y of ys){const l=out[out.length-1];if(l&&y===l[1])l[1]=y+1;else out.push([y,y+1])}return out.map(([a,b])=>a+'–'+b).join(', ')}
function life(x){const b=x.b?fds(x.b):(x.by||'');const d=x.dd?fds(x.dd):'';const bp=x.gp?' in '+esc(x.gp):'',dp=x.dp?' in '+esc(x.dp):'';return b||d||bp?((b||bp)?'Geboren '+(b||'')+bp:'')+(d?((b||bp)?' · ':'')+'overleden '+d+dp:''):''}
function age(b,d){const B=pd(b),X=pd(d);let a=X.getFullYear()-B.getFullYear();if(X.getMonth()<B.getMonth()||(X.getMonth()===B.getMonth()&&X.getDate()<B.getDate()))a--;const last=new Date(B);last.setFullYear(B.getFullYear()+a);return {y:a,d:Math.round((X-last)/864e5)}}
const tname=m=>D.types[m.c]+(m.rd?' · '+m.rd:'');
const sc=m=>`${m.h?m.gf:m.ga}-${m.h?m.ga:m.gf}`;
const htOf=m=>{if(m.ht)return m.ht;const ev=m.ev||[];if(m.gf==null||ev.length!==m.gf+m.ga||!ev.length&&m.gf+m.ga)return null;if(!ev.every(e=>e.m))return m.gf+m.ga===0?'0-0':null;let a=0,b=0;for(const e of ev){const mi=parseInt(e.m);if(!(mi<=45))continue;const home=(e.v?1:0)===(m.h?1:0);home?a++:b++}return a+'-'+b};
function weekInfo(){
  const now=new Date();const mon=new Date(now.getFullYear(),now.getMonth(),now.getDate()-((now.getDay()+6)%7));
  const days=[...Array(7)].map((_,i)=>{const d=new Date(mon);d.setDate(mon.getDate()+i);return d});
  const mds=days.map(d=>String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'));
  const tmp=new Date(Date.UTC(now.getFullYear(),now.getMonth(),now.getDate()));const dn=tmp.getUTCDay()||7;tmp.setUTCDate(tmp.getUTCDate()+4-dn);const y0=new Date(Date.UTC(tmp.getUTCFullYear(),0,1));const wk=Math.ceil(((tmp-y0)/864e5+1)/7);
  return {now,days,mds,wk,year:now.getFullYear()};
}
const ROUND=n=>n%25===0||n%10===0||n===65||n===75||n===85||n===95;
function notable(){
  const out=[];const cm=M.filter(m=>m.cnt);
  out.push([FIRST,'eerste officiële wedstrijd in de historie']);
  const ere=cm.find(m=>D.levels[m.s]==='Eredivisie');if(ere)out.push([ere,'eerste wedstrijd ooit in de Eredivisie']);
  const cup=cm.filter(m=>m.s==='1958-1959'&&m.c==='B').pop();if(cup)out.push([cup,'bekerfinale: VVV wint de KNVB beker']);
  for(const s of Object.values(S))if(s.lab==='Kampioen'||(s.lab||'').includes('Promotie')){const l=s.ms.filter(m=>m.c==='C').pop();if(l)out.push([l,`laatste competitieduel van ${s.lab==='Kampioen'?'het kampioensseizoen':'het promotieseizoen'} ${s.s}`])}
  [...cm].sort((a,b)=>(b.gf-b.ga)-(a.gf-a.ga)||b.gf-a.gf).slice(0,8).forEach(m=>out.push([m,'een van de grootste overwinningen ooit']));
  [...cm].filter(m=>m.a&&m.h).sort((a,b)=>b.a-a.a).slice(0,6).forEach(m=>out.push([m,'een van de best bezochte thuiswedstrijden']));
  const top=[...P].sort((a,b)=>b.apps-a.apps).slice(0,10).concat([...P].sort((a,b)=>b.g-a.g).slice(0,10));
  for(const p of new Set(top))if(p.first)out.push([p.first,`debuut van ${p.n}`]);
  return out;
}
function nextMatch(){
  const today=new Date();today.setHours(0,0,0,0);
  const f=(D.fixtures||[]).filter(f=>!f.af&&pd(f.d)>=today).sort((a,b)=>(a.d+(a.t||'')).localeCompare(b.d+(b.t||'')))[0];if(!f)return '';
  const days=Math.round((pd(f.d)-today)/864e5);const when=days===0?'vandaag':days===1?'morgen':`over ${days} dagen`;
  const home=f.h?'VVV-Venlo':f.o,away=f.h?f.o:'VVV-Venlo';
  const o=O.find(x=>x.o===f.o);const ms=o?o.ms:[];const fr=M.filter(m=>m.fr&&m.o===f.o);
  const items=[];
  const tbl=(D.tables||{})[CURS()];const pos=n=>{if(!tbl)return null;const r=tbl.rows.find(r=>r[1]===n);return r?{p:r[0],pts:r[8],m:r[2]}:null};
  const pv=pos('VVV-Venlo'),po=pos(f.o);
  if(pv&&po)items.push(['Stand',`VVV staat ${pv.p}e met ${pv.pts} punten, ${esc(f.o)} ${po.p}e met ${po.pts} punten (${Math.abs(pv.pts-po.pts)} punt${Math.abs(pv.pts-po.pts)===1?'':'en'} ${pv.pts>=po.pts?'voorsprong':'achterstand'}).`]);
  if(!ms.length){items.push(['Primeur',`Dit wordt de eerste officiële wedstrijd ooit tegen ${esc(f.o)}.`+(fr.length?` Wel ${fr.length} keer eerder in een oefenduel.`:'')])}
  else{
    items.push([`${ms.length+1}e duel`,`Het wordt de ${ms.length+1}e officiële ontmoeting. Tot nu toe ${o.W} keer gewonnen, ${o.G} keer gelijk en ${o.V} keer verloren (${o.gf}-${o.ga}).`]);
    const ven=ms.filter(m=>m.h===(f.h?1:0));if(ven.length){const c={W:0,G:0,V:0};ven.forEach(m=>c[m.res]++);items.push([f.h?'In Venlo':'Uit',`${f.h?'Thuis tegen':'Bij'} ${esc(f.o)}: ${ven.length} duels, ${c.W} gewonnen, ${c.G} gelijk, ${c.V} verloren.`])}
    const last=ms[ms.length-1];items.push(['Vorige keer',`${mlink(last,esc(last.n)+' '+sc(last))} op ${fds(last.d)} (${esc(D.types[last.c])}).`]);
    const l5=ms.slice(-5);items.push(['Laatste duels',`<span class="form">${l5.map(m=>`<a href="#wedstrijd-${m.id}" title="${esc(m.n+' '+sc(m)+' · '+fds(m.d))}">${resPill(m)}</a>`).join('')}</span>`]);
    let k=0,t=ms[ms.length-1].res;for(let i=ms.length-1;i>=0&&ms[i].res===t;i--)k++;
    let un=0;for(let i=ms.length-1;i>=0&&ms[i].res!=='V';i--)un++;let nw=0;for(let i=ms.length-1;i>=0&&ms[i].res!=='W';i--)nw++;
    if(un>=3)items.push(['Reeks',`VVV is al ${un} officiële duels ongeslagen tegen ${esc(f.o)}.`]);else if(nw>=3)items.push(['Reeks',`VVV won de laatste ${nw} officiële duels niet van ${esc(f.o)}.`]);else if(k>=2)items.push(['Reeks',`De laatste ${k} duels eindigden allemaal in ${t==='W'?'winst':t==='V'?'verlies':'een gelijkspel'}.`]);
    const best=[...ms].sort((a,b)=>(b.gf-b.ga)-(a.gf-a.ga)||b.gf-a.gf)[0],worst=[...ms].sort((a,b)=>(a.gf-a.ga)-(b.gf-b.ga)||b.ga-a.ga)[0];
    if(best.res==='W')items.push(['Grootste zege',`${mlink(best,esc(best.n)+' '+sc(best))} (${best.y}).`]);
    if(worst.res==='V')items.push(['Zwaarste nederlaag',`${mlink(worst,esc(worst.n)+' '+sc(worst))} (${worst.y}).`]);
    const g=new Map();for(const m of ms){for(const l of m.lu||[])if(l[2])g.set(l[0],(g.get(l[0])||0)+l[2]);if(!(m.lu||[]).length&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null&&e.f!=='ed')g.set(e.i,(g.get(e.i)||0)+1)}
    const top=[...g].sort((a,b)=>b[1]-a[1])[0];if(top&&top[1]>1)items.push(['Topscorer',`${plink(P[top[0]])} scoorde het vaakst tegen ${esc(f.o)}: ${top[1]} keer.`]);
    const cur=new Set(M.filter(m=>m.cnt&&m.s===CURS()).flatMap(m=>(m.lu||[]).map(l=>l[0])));const cs=[...g].filter(([i])=>cur.has(i)).sort((a,b)=>b[1]-a[1])[0];
    if(cs&&(!top||cs[0]!==top[0]))items.push(['Huidige selectie',`${plink(P[cs[0]])} scoorde al ${cs[1]} keer tegen ${esc(f.o)}.`]);
    const first=ms[0];items.push(['Eerste keer',`${mlink(first,esc(first.n)+' '+sc(first))} op ${fds(first.d)}.`]);
    const withA=ms.filter(m=>m.h&&m.a).sort((a,b)=>b.a-a.a)[0];if(withA&&f.h)items.push(['Publiek',`Best bezocht thuisduel tegen ${esc(f.o)}: ${nf(withA.a)} toeschouwers (${withA.y}).`]);
  }
  return `<section class="band nextm"><div class="wrap"><div class="nm-grid">
   <div class="nm-card"><div class="nm-lab">Volgende wedstrijd · ${when}</div>
    <div class="nm-teams">${badge(home,'lg')}<span>${esc(home)}</span><b>–</b><span>${esc(away)}</span>${badge(away,'lg')}</div>
    <div class="nm-when">${fd(f.d)}${f.t?' · '+esc(f.t):''} · ${esc(D.types[f.c]||'Competitie')}${f.note?` · <span>${esc(f.note)}</span>`:''}</div>
    ${o?`<p class="small"><a href="#club-${o.id}">Alle duels tegen ${esc(f.o)} →</a></p>`:''}</div>
   <div><h2>Weetjes over ${esc(f.o)}</h2><ul class="nm-facts">${items.map(([k,v])=>`<li><span class="tag">${k}</span><span>${v}</span></li>`).join('')}</ul></div>
  </div></div></section>`;
}
function milestones(){
  const today=new Date();today.setHours(0,0,0,0);
  const fx=(D.fixtures||[]).filter(f=>!f.af&&pd(f.d)>=today);
  const cm=M.filter(m=>m.cnt);const last=cm[cm.length-1];
  if(!fx.length)return {fx,items:[],last};
  const fxl=(k)=>{const f=fx[Math.min(k,fx.length-1)];return `${fds(f.d)}, ${esc(f.n)}`};
  const items=[];const add=(k,txt,tag)=>items.push({k,txt,tag});
  const curS=last.s;const recent6=new Set(cm.slice(-6).flatMap(m=>(m.lu||[]).map(l=>l[0])));const squad=P.filter(p=>recent6.has(p.i));
  const APP=[25,50,75,100,125,150,175,200,250,300,350,400,450];const GOAL=[10,25,50,75,100,125];
  const byApps=[...P].sort((a,b)=>b.apps-a.apps),byGoals=[...P].sort((a,b)=>b.g-a.g);
  for(const p of squad){
    const na=APP.find(x=>x>p.apps),da=na-p.apps;
    if(da<=3)add(da-1,da===1?`${plink(p)} kan zijn <b>${na}e officiële duel</b> voor VVV spelen (nu ${p.apps}).`:`${plink(p)} staat op ${p.apps} duels: nog ${da} tot <b>${na}</b>.`,`${na} duels`);
    const ng=GOAL.find(x=>x>p.g),dg=ng-p.g;
    if(p.g>=5&&dg<=2)add(dg-1+.5,`${plink(p)} staat op ${p.g} goals voor VVV: nog ${dg} tot <b>${ng}</b>.`,`${ng} goals`);
    const ra=byApps.indexOf(p);if(ra>0&&ra<100){const up=byApps[ra-1];const d=up.apps-p.apps+1;if(d<=3)add(d,`${plink(p)} passeert met nog ${d} duel${d>1?'s':''} ${plink(up)} (${up.apps}) op de ranglijst meeste wedstrijden (nu nr. ${ra+1}).`,'ranglijst')}
    const rg=byGoals.indexOf(p);if(rg>0&&rg<60&&p.g>0){const up=byGoals[rg-1];const d=up.g-p.g+1;if(d<=2)add(d+.2,`${plink(p)} passeert met nog ${d} goal${d>1?'s':''} ${plink(up)} (${up.g}) op de topscorersranglijst (nu nr. ${rg+1}).`,'ranglijst')}
  }
  // club counters per upcoming fixture
  const lvl=D.levels[curS];const nAll=cm.length;const nLvl=cm.filter(m=>m.c==='C'&&D.levels[m.s]===lvl).length;const nHome=cm.filter(m=>m.h).length;
  let hk=0,lk=0;
  fx.slice(0,10).forEach((f,k)=>{
    const a=nAll+k+1;if(a%100===0)add(k,`VVV speelt zijn <b>${nf(a)}e officiële wedstrijd</b>: ${fxl(k)}.`,`${nf(a)}e duel`);
    if(f.c==='C'){lk++;const l=nLvl+lk;if(l%100===0)add(k,`<b>${nf(l)}e competitieduel in de ${esc(lvl)}</b>: ${fxl(k)}.`,`${nf(l)}e in ${esc(lvl)}`)}
    if(f.h){hk++;const h=nHome+hk;if(h%100===0)add(k,`<b>${nf(h)}e officiële thuiswedstrijd</b>: ${fxl(k)}.`,`${nf(h)}e thuisduel`)}
    const o=O.find(x=>x.o===f.o);const before=fx.slice(0,k).filter(x=>x.o===f.o).length;const nth=(o?o.n:0)+before+1;
    if(nth%25===0||(nth>=10&&nth%10===0))add(k,`De <b>${nth}e ontmoeting</b> met ${o?`<a href="#club-${o.id}">${esc(f.o)}</a>`:esc(f.o)}: ${fxl(k)}${o?` (tot nu ${o.W} gewonnen, ${o.G} gelijk, ${o.V} verloren)`:''}.`,`${nth}e ontmoeting`);
  });
  // goals and wins: next round numbers, with estimate
  const tot={W:0,gf:0};cm.forEach(m=>{if(m.res==='W')tot.W++;tot.gf+=m.gf});
  const recent=cm.slice(-38);const gpm=recent.reduce((a,m)=>a+m.gf,0)/recent.length,wpm=recent.filter(m=>m.res==='W').length/recent.length;
  const ng=Math.ceil((tot.gf+1)/100)*100,dg=ng-tot.gf;const kg=Math.min(fx.length-1,Math.max(0,Math.ceil(dg/gpm)-1));
  if(dg<=25)add(kg,`Nog ${dg} doelpunten tot <b>VVV-doelpunt nummer ${nf(ng)}</b>. Met ${gpm.toFixed(1).replace('.',',')} per duel valt dat rond ${fxl(kg)}.`,`goal ${nf(ng)}`);
  const nw=Math.ceil((tot.W+1)/50)*50,dw=nw-tot.W;const kw=Math.min(fx.length-1,Math.max(0,Math.ceil(dw/Math.max(wpm,.1))-1));
  if(dw<=10)add(kw,`Nog ${dw} zeges tot <b>overwinning nummer ${nf(nw)}</b>.`,`zege ${nf(nw)}`);
  // coach
  const coach=last.tr;if(coach&&C[coach]){const n=C[coach].m;const CM=[25,50,75,100,150,200,250,300].find(x=>x>n);if(CM&&CM-n<=3)add(CM-n-1,`Trainer ${esc(coach)} staat op ${n} officiële duels: nog ${CM-n} tot <b>${CM}</b>.`,`trainer ${CM}`)}
  items.sort((a,b)=>a.k-b.k);
  return {fx,items,last};
}
function factPool(){
  const cm=M.filter(m=>m.cnt);const f=[];
  const big=[...cm].sort((a,b)=>(b.gf-b.ga)-(a.gf-a.ga))[0];f.push([`${big.gf}-${big.ga}`,`De grootste overwinning ooit: ${mlink(big)} op ${fds(big.d)}.`]);
  const bad=[...cm].sort((a,b)=>(b.ga-b.gf)-(a.ga-a.gf))[0];f.push([`${bad.gf}-${bad.ga}`,`De zwaarste nederlaag: ${mlink(bad)} op ${fds(bad.d)}.`]);
  const ts=[...P].sort((a,b)=>b.g-a.g)[0];f.push([`${ts.g} goals`,`${plink(ts)} is topscorer aller tijden in officiële wedstrijden.`]);
  const ma=[...P].sort((a,b)=>b.apps-a.apps)[0];f.push([`${ma.apps} duels`,`Niemand speelde vaker voor VVV dan ${plink(ma)}.`]);
  const att=[...cm].filter(m=>m.a&&m.h).sort((a,b)=>b.a-a.a)[0];f.push([nf(att.a),`toeschouwers bij ${mlink(att)} (${att.y}): het hoogste aantal bij een thuiswedstrijd.`]);
  const fo=O[0];f.push([`${fo.n}×`,`Vaakste tegenstander: <a href="#club-${fo.id}">${esc(fo.o)}</a> (${fo.W} gewonnen, ${fo.G} gelijk, ${fo.V} verloren).`]);
  const young=P.filter(p=>p.debAge).sort((a,b)=>(a.debAge.y*400+a.debAge.d)-(b.debAge.y*400+b.debAge.d))[0];if(young)f.push([`${young.debAge.y} jaar`,`${plink(young)} is de jongste debutant: ${young.debAge.y} jaar en ${young.debAge.d} dagen.`]);
  const old=P.filter(p=>p.lastAge).sort((a,b)=>(b.lastAge.y*400+b.lastAge.d)-(a.lastAge.y*400+a.lastAge.d))[0];if(old)f.push([`${old.lastAge.y} jaar`,`${plink(old)} is de oudste speler in een officieel duel.`]);
  const st=streak(cm,m=>m.res!=='V');f.push([`${st.n} duels`,`De langste reeks zonder nederlaag, van ${fds(st.a.d)} tot ${fds(st.b.d)}.`]);
  const sw=streak(cm,m=>m.res==='W');f.push([`${sw.n} zeges`,`Zoveel officiële wedstrijden op rij gewonnen, vanaf ${fds(sw.a.d)}.`]);
  const bs=Object.values(S).sort((a,b)=>b.gf-a.gf)[0];f.push([`${bs.gf} goals`,`In seizoen <a href="#seizoen-${bs.s.slice(0,4)}">${esc(bs.s)}</a> scoorde VVV het vaakst.`]);
  const pg=[];for(const m of cm)for(const l of m.lu||[])if(l[2]>=4)pg.push([m,l]);pg.sort((a,b)=>b[1][2]-a[1][2]);if(pg[0])f.push([`${pg[0][1][2]} goals`,`${plink(P[pg[0][1][0]])} in één wedstrijd: ${mlink(pg[0][0])} (${pg[0][0].y}).`]);
  const frs=M.filter(m=>m.fr);if(frs.length){const bf=[...frs].sort((a,b)=>(b.gf-b.ga)-(a.gf-a.ga))[0];f.push([`${bf.gf}-${bf.ga}`,`De grootste zege in een oefenduel: ${mlink(bf)} (${bf.y}). In totaal staan er ${nf(frs.length)} oefenwedstrijden in de database.`])}
  f.push([`${Object.keys(C).length}`,`trainers stonden in officiële wedstrijden langs de lijn bij VVV.`]);
  f.push([`${P.filter(p=>p.apps).length}`,`spelers kwamen minstens één keer in actie in een officieel duel.`]);
  const hs=Object.values(S).filter(s=>s.att.length>5).map(s=>({s,a:s.att.reduce((x,y)=>x+y,0)/s.att.length})).sort((a,b)=>b.a-a.a)[0];if(hs)f.push([nf(Math.round(hs.a)),`gemiddeld publiek bij thuiswedstrijden in ${esc(hs.s.s)}, het best bezochte seizoen.`]);
  return f;
}
function streak(ms,ok){let best={n:0},cur=0,a=null;for(const m of ms){if(ok(m)){if(!cur)a=m;cur++;if(cur>best.n)best={n:cur,a,b:m}}else cur=0}return best}
const LVN=[['Eredivisie','1e niveau'],['Eerste Divisie','2e niveau'],['Tweede Divisie','3e niveau']];const lvOf=m=>{const l=D.levels[m.s]||'';return LVN.some(x=>x[0]===l)?l:'Overig'};
function facetFill(id,base,pass,key,opts,cur){const el=document.getElementById(id);if(!el)return;const sub=base.filter(x=>pass(x,key));
  el.innerHTML=opts.map(([v,l,t])=>{const n=v===''?sub.length:sub.filter(t).length;if(!n&&v!==cur&&v!=='')return '';return `<option value="${esc(v)}"${v===cur?' selected':''}>${esc(l)} (${n})</option>`}).join('');}
function tpos(sn){const t=(D.tables||{})[sn];if(!t)return null;const r=t.rows.find(x=>x[9]);if(!r)return null;return {p:+r[0],n:t.rows.filter(x=>x[0]).length,cur:t.rows.some(x=>x[2]!==t.rows[0][2])||sn===CURS()}}
function CURS(){return Object.keys(D.tables||{}).sort().pop()}
function squadFor(sn){const st=S[sn];const agg=new Map();
  if(st)for(const m of st.ms)for(const l of m.lu||[]){const a=agg.get(l[0])||{a:0,g:0,st:0};a.a++;a.g+=l[2]||0;if(l[1])a.st++;agg.set(l[0],a)}
  const q=(D.squads&&D.squads.s&&D.squads.s[sn])||(D.squad&&D.squad.s===sn?D.squad.p:null);
  if(q){const ids=new Set(q.map(x=>x.i));const rows=q.map(x=>({...x,...(agg.get(x.i)||{a:0,g:0,st:0})}));
    const isCur=sn===((D.squads&&D.squads.cur)||(D.squad&&D.squad.s));for(const [i,a] of agg)if(!ids.has(i))rows.push({i,nr:'',k:0,pos:(P[i]&&P[i].pos)||'',gone:isCur?1:0,...a});return {official:1,rows}}
  return {official:0,rows:[...agg].map(([i,a])=>({i,nr:'',k:0,...a})).sort((x,y)=>y.a-x.a||y.g-x.g)}}
function bmatch(p,q){if(!p.b||!/\d/.test(q))return false;const [y,mm,dd]=p.b.split('-');const m=+mm,d=+dd;
  const f=[p.b,`${d}-${m}-${y}`,`${dd}-${mm}-${y}`,`${d}-${m}`,`${dd}-${mm}`,y,fds(p.b).toLowerCase()];
  return f.some(x=>x===q||x.startsWith(q+'-')||x.startsWith(q+' '))}
function aggP(ms){const A=new Map();const g=i=>A.get(i)||(A.set(i,{p:P[i],apps:0,st:0,inv:0,min:0,minK:0,g:0,y:0,r:0,first:null,last:null,seasons:new Set()}),A.get(i));
  for(const m of ms){if(!m.cnt)continue;for(const l of m.lu||[]){const a=g(l[0]);a.apps++;if(l[1])a.st++;else a.inv++;if(l.mn!=null){a.min+=l.mn;a.minK++}a.g+=l[2];a.y+=l[3];a.r+=l[4];a.seasons.add(m.s);if(!a.first)a.first=m;a.last=m}
    if(!(m.lu||[]).length&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null){g(e.i).g++}}
  for(const a of A.values()){const b=a.p.b;if(b&&a.first){a.debAge=age(b,a.first.d);a.lastAge=age(b,a.last.d)}}
  return [...A.values()]}
const TV=new Set(['van','de','der','den','ten','ter','te','het','in','\'t','op','von','el','la','le','da','dos','di','du','vd']);
const STL={b:'Bestaat nog',o:'Opgeheven / opgegaan',' ?':'Onbekend','?':'Onbekend'};
const cmeta=o=>(D.clubs||{})[o]||['','?'];
const LVS=['Eredivisie','Eerste Divisie','Tweede Divisie'];const lslug=s=>NRM(s);
function records(arg){
  const lv=LVS.find(l=>lslug(l)===arg)||'';
  const cm=M.filter(m=>m.cnt&&(!lv||(D.levels[m.s]||'')===lv));
  const AP=lv?aggP(cm):P;const plk=x=>plink(x.p||x);
  const lvCount=l=>new Set(M.filter(m=>m.cnt&&D.levels[m.s]===l).map(m=>m.s)).size;
  const chips=`<p class="chips">${[['','Alle niveaus'],...LVS.map(l=>[lslug(l),l+' ('+lvCount(l)+')'])].map(([k,t])=>`<a class="chip${k===(lv?lslug(lv):'')?' on':''}" href="#records${k?'-'+k:''}">${esc(t)}</a>`).join('')}</p>`;
  const tbl=(title,rows,head)=>`<div class="panel"><h3>${title}</h3><div class="scroll"><table><thead><tr>${head.map(h=>`<th${h[1]?' class="n"':''}>${h[0]}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table></div></div>`;
  const mrow=(m,v)=>`<tr><td>${mlink(m)}</td><td class="small">${fds(m.d)}</td><td class="n score" style="font-size:17px">${v??sc(m)}</td></tr>`;
  const wins=[...cm].sort((a,b)=>(b.gf-b.ga)-(a.gf-a.ga)||b.gf-a.gf).slice(0,10).map(m=>mrow(m));
  const loss=[...cm].sort((a,b)=>(b.ga-b.gf)-(a.ga-a.gf)||b.ga-a.ga).slice(0,10).map(m=>mrow(m));
  const goals=[...cm].sort((a,b)=>(b.gf+b.ga)-(a.gf+a.ga)).slice(0,10).map(m=>mrow(m));
  const att=[...cm].filter(m=>m.a&&m.h).sort((a,b)=>b.a-a.a).slice(0,10).map(m=>mrow(m,nf(m.a)));
  const topg=[...AP].sort((a,b)=>b.g-a.g).filter(p=>p.apps||p.g).slice(0,25).map((p,i)=>`<tr><td class="n">${i+1}</td><td>${plk(p)}</td><td class="n">${p.g}</td><td class="n">${p.apps}</td></tr>`);
  const topm=[...AP].sort((a,b)=>b.min-a.min).filter(p=>p.apps||p.g).slice(0,25).map((p,i)=>`<tr><td class="n">${i+1}</td><td>${plk(p)}</td><td class="n">${nf(p.min)}</td><td class="n">${p.apps}</td></tr>`);
  const topi=[...AP].sort((a,b)=>b.inv-a.inv).filter(p=>p.apps||p.g).slice(0,25).map((p,i)=>`<tr><td class="n">${i+1}</td><td>${plk(p)}</td><td class="n">${p.inv}</td><td class="n">${p.apps}</td></tr>`);
  const topa=[...AP].sort((a,b)=>b.apps-a.apps).filter(p=>p.apps||p.g).slice(0,25).map((p,i)=>`<tr><td class="n">${i+1}</td><td>${plk(p)}</td><td class="n">${p.apps}</td><td class="n">${p.g}</td></tr>`);
  const sea=[];for(const s of Object.values(S)){if(lv&&s.lv!==lv)continue;const g=new Map();for(const m of s.ms){for(const l of m.lu||[])if(l[2])g.set(l[0],(g.get(l[0])||0)+l[2]);if(!(m.lu||[]).length&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null)g.set(e.i,(g.get(e.i)||0)+1)}for(const [k,v] of g)sea.push([s.s,P[k],v])}
  const seaTop=sea.sort((a,b)=>b[2]-a[2]).slice(0,10).map(x=>`<tr><td>${plink(x[1])}</td><td><a href="#seizoen-${x[0].slice(0,4)}">${esc(x[0])}</a></td><td class="n">${x[2]}</td></tr>`);
  const young=AP.filter(p=>p.debAge).sort((a,b)=>(a.debAge.y*400+a.debAge.d)-(b.debAge.y*400+b.debAge.d)).slice(0,10).map(p=>`<tr><td>${plk(p)}</td><td class="small">${mlink(p.first,fds(p.first.d))}</td><td class="n">${p.debAge.y} j ${p.debAge.d} d</td></tr>`);
  const old=AP.filter(p=>p.lastAge).sort((a,b)=>(b.lastAge.y*400+b.lastAge.d)-(a.lastAge.y*400+a.lastAge.d)).slice(0,10).map(p=>`<tr><td>${plk(p)}</td><td class="small">${mlink(p.last,fds(p.last.d))}</td><td class="n">${p.lastAge.y} j ${p.lastAge.d} d</td></tr>`);
  const CC={};for(const m of cm){if(!m.tr)continue;const c=CC[m.tr]||(CC[m.tr]={n:m.tr,m:0,W:0,G:0,V:0,from:m.d,to:m.d});c.m++;c[m.res]++;c.to=m.d}
  const coaches=Object.values(CC).filter(c=>c.m>=20).sort((a,b)=>b.m-a.m).map(c=>`<tr><td>${tlink(c.n)}</td><td class="small">${c.from.slice(0,4)}–${c.to.slice(0,4)}</td><td class="n">${c.m}</td><td class="n">${c.W}-${c.G}-${c.V}</td><td class="n">${pct(c.W,c.m)}</td></tr>`);
  const st=[['Zonder nederlaag',m=>m.res!=='V'],['Overwinningen op rij',m=>m.res==='W'],['Zonder overwinning',m=>m.res!=='W'],['Nederlagen op rij',m=>m.res==='V']].map(([l,f])=>{const s=streak(cm,f);return `<tr><td>${l}</td><td class="small">${fds(s.a.d)} – ${fds(s.b.d)}</td><td class="n">${s.n}</td></tr>`});
  return `<section class="band"><div class="wrap"><h2>Records${lv?' · '+esc(lv):''}</h2>${chips}<p class="muted small">${lv?`Alle officiële wedstrijden (ook beker en nacompetitie) in de ${new Set(cm.map(m=>m.s)).size} seizoenen waarin VVV in de ${esc(lv)} speelde: ${cm.length} duels. Reeksen lopen door over de seizoenen heen.`:'Alle officiële wedstrijden (competitie, beker, nacompetitie, Europees).'}</p>
  <div class="grid2" style="margin-bottom:24px">${tbl('Topscorers aller tijden',topg,[['#',1],['Speler'],['Goals',1],['Duels',1]])}${tbl('Meeste wedstrijden',topa,[['#',1],['Speler'],['Duels',1],['Goals',1]])}</div>
  <div class="grid2" style="margin-bottom:24px">${tbl('Meeste speelminuten',topm,[['#',1],['Speler'],['Minuten',1],['Duels',1]])}${tbl('Vaakst ingevallen',topi,[['#',1],['Speler'],['Invalbeurten',1],['Duels',1]])}</div>
  <div class="grid2" style="margin-bottom:24px">${tbl('Grootste overwinningen',wins,[['Wedstrijd'],['Datum'],['Uitslag',1]])}${tbl('Zwaarste nederlagen',loss,[['Wedstrijd'],['Datum'],['Uitslag',1]])}</div>
  <div class="grid2" style="margin-bottom:24px">${tbl('Meeste doelpunten in één duel',goals,[['Wedstrijd'],['Datum'],['Uitslag',1]])}${tbl('Hoogste toeschouwersaantallen thuis',att,[['Wedstrijd'],['Datum'],['Publiek',1]])}</div>
  <div class="grid2" style="margin-bottom:24px">${tbl('Meeste goals in één seizoen',seaTop,[['Speler'],['Seizoen'],['Goals',1]])}${tbl('Reeksen',st,[['Reeks'],['Periode'],['Duels',1]])}</div>
  <div class="grid2" style="margin-bottom:24px">${tbl('Jongste debutanten',young,[['Speler'],['Debuut'],['Leeftijd',1]])}${tbl('Oudste spelers (laatste duel)',old,[['Speler'],['Laatste duel'],['Leeftijd',1]])}</div>
  ${tbl('Trainers (minstens 20 duels)',coaches,[['Trainer'],['Periode'],['Duels',1],['W-G-V',1],['Winst %',1]])}
  </div></section>`;
}
function palmares(){
  const L=D.labels||{},ks=Object.keys(L).sort();
  const has=(s,x)=>(L[s]||'').split('|').includes(x);
  const beker=ks.filter(s=>has(s,'Bekerwinnaar')),kamp=ks.filter(s=>has(s,'Kampioen')),per=ks.filter(s=>has(s,'Periodetitel')),prom=ks.filter(s=>has(s,'Promotie'));
  const sl=s=>`<a href="#seizoen-${s.slice(0,4)}">${esc(s)}</a>`;
  const rec=s=>{const ms=M.filter(m=>m.s===s&&m.c==='C'&&m.res);const w=ms.filter(m=>m.res==='W').length,g=ms.filter(m=>m.res==='G').length,v=ms.filter(m=>m.res==='V').length,gf=ms.reduce((a,m)=>a+m.gf,0),ga=ms.reduce((a,m)=>a+m.ga,0);return ms.length?`${ms.length} duels · ${w}-${g}-${v} · doelsaldo ${gf}-${ga}`:''};
  const trs=s=>[...new Set(M.filter(m=>m.s===s&&m.c!=='V'&&m.tr).map(m=>m.tr))];
  const foto=s=>{const f=mediaFor('seasons',s)[0];return f?`<a href="#selectie-${s.slice(0,4)}"><img loading="lazy" src="${esc(f.thumb||f.src)}" alt="Selectie ${esc(s)}" style="width:100%;border-radius:4px;margin-bottom:8px"></a>`:''};
  const card=(s,title,body)=>`<div class="kpi" style="padding:14px">${foto(s)}<span>${esc(title)}</span><b>★ ${esc(s)}</b><div class="small" style="margin-top:6px">${body}</div><p class="small" style="margin:8px 0 0"><a href="#seizoen-${s.slice(0,4)}">Naar het seizoen →</a></p></div>`;
  const cupCard=s=>{const ms=M.filter(m=>m.s===s&&m.c==='B');const fin=ms.find(m=>/^finale/i.test(m.rd||''));const t=trs(s);
    return card(s,'KNVB Beker',`${fin?`Finale ${fds(fin.d)}: <a href="#wedstrijd-${fin.id}">${esc(fin.n)} ${fin.gf}-${fin.ga}</a>`:''}${t.length?`<br>Trainer: ${t.map(esc).join(', ')}`:''}${ms.length?`<details style="margin-top:6px"><summary>Weg naar de beker</summary><ul style="margin:6px 0 0;padding-left:18px">${ms.map(m=>`<li>${esc(m.rd||'')}: <a href="#wedstrijd-${m.id}">${esc(m.n)} ${m.h?m.gf+'-'+m.ga:m.ga+'-'+m.gf}</a></li>`).join('')}</ul></details>`:''}`)};
  const kampCard=s=>{const p=tpos(s),t=trs(s);return card(s,'Kampioen '+(D.levels[s]||''),`${p?`Plek ${p.p} van ${p.n}<br>`:''}${rec(s)}${t.length?`<br>Trainer: ${t.map(esc).join(', ')}`:''}`)};
  const row=(s,extra)=>`<tr class="click" data-href="#seizoen-${s.slice(0,4)}"><td>${sl(s)}</td><td class="small">${esc(D.levels[s]||'')}</td><td class="n">${(()=>{const p=tpos(s);return p?`<b>${p.p}</b><span class="muted small">/${p.n}</span>`:''})()}</td><td class="small">${extra(s)}</td></tr>`;
  const promTxt=s=>{const nxt=Object.keys(D.levels).sort().find(k=>k>s);const via=M.some(m=>m.s===s&&m.c==='P');return `naar ${esc(D.levels[nxt]||'?')}${via?' (via nacompetitie)':''}${has(s,'Periodetitel')?' · ook periodetitel':''}`};
  const tbl=(l,f,h)=>`<div class="scroll"><table><thead><tr><th>Seizoen</th><th>Niveau</th><th class="n">Plek</th><th>${h}</th></tr></thead><tbody>${l.slice().reverse().map(s=>row(s,f)).join('')}</tbody></table></div>`;
  return `<section class="hero band"><div class="wrap"><h1>Palmares</h1><p>Alle prijzen van VVV-Venlo sinds de invoering van het betaald voetbal in 1954.</p>
  <div class="kpis"><div class="kpi"><b>${beker.length}×</b><span>KNVB Beker</span></div><div class="kpi"><b>${kamp.length}×</b><span>Kampioen Eerste Divisie</span></div><div class="kpi"><b>${per.length}×</b><span>Periodetitel</span></div><div class="kpi"><b>${prom.length+kamp.length}×</b><span>Promotie</span></div></div></div></section>
  <section class="band"><div class="wrap"><h2>Hoofdprijzen</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px">${beker.map(cupCard).join('')}${kamp.slice().reverse().map(kampCard).join('')}</div></div></section>
  <section class="band"><div class="wrap"><h2>Periodetitels</h2>${tbl(per,s=>has(s,'Promotie')?'promotie'+(M.some(m=>m.s===s&&m.c==='P')?' via nacompetitie':''):'','Bijzonderheden')}</div></section>
  <section class="band"><div class="wrap"><h2>Promoties</h2><p class="small muted">Zonder kampioenschap; de kampioensjaren staan hierboven.</p>${tbl(prom,promTxt,'Bijzonderheden')}</div></section>
  <section class="band"><div class="wrap"><p class="small muted">Uit de amateurtijd (vóór 1954) zijn prijzen nog niet opgenomen.</p></div></section>`;
}
/* homeCalc: de rekenregels uit home() van de huidige site, letterlijk overgenomen (alleen de HTML-opbouw is eruit gelaten). */
function homeCalc(){
  const W=weekInfo();const seasons=Object.values(S).filter(x=>x.n).sort((a,b)=>a.s<b.s?-1:1);
  const H={'Eredivisie':1,'Hoofdklasse A':.8,'1e Klasse D':.62,'Eerste Divisie':.62,'Tweede Divisie':.38};
  const curS=seasons[seasons.length-1].s;
  const cm=M.filter(m=>m.cnt);const tot={W:0,G:0,V:0,gf:0};cm.forEach(m=>{tot[m.res]++;tot.gf+=m.gf});
  // this week in history
  const wk=M.filter(m=>m.cnt&&W.mds.includes(m.md)&&m.y<W.year).map(m=>({m,ago:W.year-m.y})).sort((a,b)=>(ROUND(b.ago)-ROUND(a.ago))||((b.m.gf-b.m.ga)-(a.m.gf-a.m.ga))||(a.m.y-b.m.y));
  // births this week
  const born=P.filter(p=>p.b&&W.mds.includes(p.b.slice(5))&&p.apps+p.g>0).map(p=>({p,yrs:W.year-+p.b.slice(0,4)})).sort((a,b)=>(ROUND(b.yrs)-ROUND(a.yrs))||b.p.apps-a.p.apps);
  // upcoming jubilees: next 8 weeks
  const end=new Date(W.days[6]);end.setDate(end.getDate()+56);const start=W.days[0];
  const inWin=(md,y)=>{const d=new Date(y,+md.slice(0,2)-1,+md.slice(3));return d>=start&&d<=end?d:null};
  const jub=[];
  for(const [m,why] of notable()){for(const y of [W.year,W.year+1]){const d=inWin(m.md,y);const ago=y-m.y;if(d&&ago>0&&ROUND(ago))jub.push({d,txt:`${ago} jaar geleden: ${why}`,link:mlink(m,`${m.n} ${sc(m)}`),ago})}}
  // persoonlijke jubilea alleen voor wie nu bij VVV is: huidige selectie (spelers uit de laatste 6 officiële duels) en de huidige trainer
  const cmJ=M.filter(m=>m.cnt);const lastJ=cmJ[cmJ.length-1];const sqJ=new Set(cmJ.slice(-6).flatMap(m=>(m.lu||[]).map(l=>l[0])));
  for(const p of P){if(!sqJ.has(p.i))continue;for(const y of [W.year,W.year+1]){
    if(p.b){const d=inWin(p.b.slice(5),y);const ago=y-+p.b.slice(0,4);if(d&&ago%5===0)jub.push({d,txt:`wordt ${ago} jaar`,link:plink(p)+` <span class="muted small">(selectie, ${p.apps} wedstr.)</span>`,ago})}
    if(p.first){const d=inWin(p.first.md,y);const ago=y-p.first.y;if(d&&ago>0)jub.push({d,txt:`${ago} jaar geleden debuut voor VVV: ${p.first.n} ${sc(p.first)}`,link:plink(p),ago})}}}
  if(lastJ&&lastJ.tr){const f=cmJ.slice().reverse().find((m,i,arr)=>m.tr===lastJ.tr&&(!arr[i+1]||arr[i+1].tr!==lastJ.tr));if(f)for(const y of [W.year,W.year+1]){const d=inWin(f.md,y);const ago=y-f.y;if(d&&ago>0)jub.push({d,txt:`${ago} jaar trainer van VVV (eerste duel ${fds(f.d)})`,link:esc(lastJ.tr),ago})}}
  const fy=W.year-1903;for(const y of [W.year,W.year+1]){const d=inWin('02-07',y);if(d)jub.push({d,txt:`VVV bestaat ${y-1903} jaar (opgericht 7 februari 1903)`,link:'',ago:y-1903})}
  const seen=new Set();const jubU=jub.sort((a,b)=>a.d-b.d).filter(j=>{const k=j.txt+j.link;if(seen.has(k))return false;seen.add(k);return true}).slice(0,10);
  // facts of the week
  const facts=factPool();const pick=[];let seed=W.year*100+W.wk;for(let k=0;k<3&&facts.length;k++){seed=seed*16807%2147483647;pick.push(facts.splice(seed%facts.length,1)[0])}
  const nextNo=cm.length+1;const nextGoal=Math.ceil((tot.gf+1)/500)*500;
  return {W,seasons,H,curS,cm,tot,wk,born,jubU,pick,nextNo,nextGoal};
}
