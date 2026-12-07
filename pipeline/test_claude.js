// Test voor de nieuwe frontend in site/claude/.
// 1. Alle pagina's renderen zonder fouten.
// 2. De uitkomsten zijn gelijk aan de huidige site (site/index.html) op vaste steekproeven.
// Gebruik (vanuit de repo-root):  node pipeline/test_claude.js
const {JSDOM}=require('jsdom');const fs=require('fs');const path=require('path');
const ROOT=path.resolve(__dirname,'..');
const rd=f=>fs.readFileSync(path.join(ROOT,f),'utf8');
const files={'stats.json':rd('site/stats.json'),'clublogos.json':rd('site/clublogos.json'),'data.json':rd('site/data.json'),'beelden.json':rd('site/beelden.json'),'version.json':rd('site/version.json'),'media.json':rd('site/media.json')};
const fetchStub=u=>{const k=Object.keys(files).find(f=>u.includes(f));if(!k)return Promise.resolve({ok:false,json:()=>Promise.resolve(null),text:()=>Promise.resolve('')});
  return Promise.resolve({ok:true,text:()=>Promise.resolve(files[k]),json:()=>Promise.resolve(JSON.parse(files[k]))})};
let fails=0,checks=0;const ok=(c,msg)=>{checks++;if(!c){fails++;console.log('  FOUT:',msg)}};
const same=(a,b,msg)=>{a=String(a);b=String(b);if(a===b)return ok(true,msg);let i=0;while(a[i]===b[i])i++;ok(false,msg+'\n     oud:   …'+a.slice(Math.max(0,i-90),i+70)+'\n     nieuw: …'+b.slice(Math.max(0,i-90),i+70))};
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const norm=s=>String(s).replace(/\(overleden\)/g,'').replace(/\s+/g,' ').trim();

function loadNew(hash){
  const html=rd('site/claude/index.html');
  const dom=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/VVV-Historie/claude/'+(hash||'')});
  const w=dom.window;w.scrollTo=()=>{};w.fetch=fetchStub;w.HTMLDialogElement&&(w.HTMLDialogElement.prototype.showModal=function(){this.open=true});
  const errs=[];w.addEventListener('error',e=>errs.push(e.message));
  w.eval(rd('site/claude/assets/logic.js')+'\n'+rd('site/claude/assets/app.js')+'\n;window.__n={get BMAP(){return BMAP},openViewer,get D(){return D},get P(){return P},get M(){return M},get O(){return O},get S(){return S},records,palmares,milestones,factPool,nextMatch,homeCalc,oldToNew,fixLinks,route,squadFor,MID:()=>MID,PERS:()=>PERS,KMC:()=>KMC};');
  return {w,errs};
}
// De huidige site kent tp "A" (amateur) niet en zou amateurduels als officieel tellen. Voor een eerlijke
// vergelijking van de rekenregels krijgt hij daarom de data zonder amateurduels (de nieuwe site telt die apart).
const DPRO=(()=>{const d=JSON.parse(files['data.json']);d.matches=d.matches.filter(m=>m.tp!=='A');return JSON.stringify(d)})();
const fetchOld=u=>u.includes('data.json')?Promise.resolve({ok:true,text:()=>Promise.resolve(DPRO),json:()=>Promise.resolve(JSON.parse(DPRO))}):fetchStub(u);
function loadOld(){
  const html=rd('site/index.html');
  const dom=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/VVV-Historie/#home'});
  const w=dom.window;w.scrollTo=()=>{};w.fetch=fetchOld;
  let script=html.match(/<script>\n\{\n([\s\S]*?)\n\}\n<\/script>/)[1];
  script='{\n'+script+'\n;window.__o={get P(){return P},get M(){return M},get O(){return O},get S(){return S},records,palmares,milestones,factPool,nextMatch,home,seizoen,selectie,wedstrijd,squadFor,route};\n}';
  w.eval(script);return {w};
}
const go=async(w,h)=>{w.location.hash=h;w.dispatchEvent(new w.HashChangeEvent('hashchange'));await sleep(5)};
const txt=(w,sel)=>{const e=w.document.querySelector(sel);return e?norm(e.textContent):''};

(async()=>{
  const N=loadNew('#/');const O=loadOld();await sleep(1500);
  const nw=N.w,ow=O.w,n=nw.__n,o=ow.__o;
  ok(n&&o,'beide sites geladen');
  const NCR='<span class="cross" title="overleden"><span aria-hidden="true"> †</span><span class="sr"> (overleden)</span></span>',OCR='<span class="cross" title="overleden"> †</span>';
  const conv=h=>n.fixLinks(h).split(NCR).join(OCR); // alleen weergave van het kruisje verschilt
  // de oude site heeft data zonder amateurduels gekregen: zijn #wedstrijd-<index> eerst omzetten naar de index in de volledige data
  const convOld=h=>conv(String(h).replace(/(href|data-href)="#wedstrijd-(\d+)"/g,(a,attr,i)=>{const om=o.M[+i];const nm=n.M.find(x=>x.d===om.d&&x.o===om.o);return `${attr}="#wedstrijd-${nm.id}"`}));

  console.log('1. Pagina\'s renderen');
  const routes=['#/vvv','#/vvv/oprichting','#/','#/seizoenen','#/seizoen/1976-1977','#/seizoen/1976-1977/selectie','#/seizoen/2026-2027','#/seizoen/2026-2027/selectie','#/seizoen/1958-1959','#/wedstrijden','#/wedstrijd/1976-08-07','#/wedstrijd/1965-08-15-2','#/personen','#/personen/staf','#/personen/bestuur','#/speler/huub-vercoulen','#/speler/rob-baan','#/speler/jo-van-daalen','#/tegenstanders','#/club/RKC%20Waalwijk','#/club/Jong%20PSV','#/records','#/records/eredivisie','#/palmares','#/beeldbank','#/bestaat-niet'];
  for(const r of routes){await go(nw,r);const t=txt(nw,'#main');ok(t.length>40&&!/undefined|NaN|\[object/.test(t),r+' geeft lege of foute inhoud: '+t.slice(0,120));console.log('  ',r,t.length,'|',t.slice(0,90))}
  ok(!N.errs.length,'scriptfouten: '+N.errs.join('; '));

  console.log('2. Oude links worden omgeleid');
  const red={'#seizoen-1976':'#/seizoen/1976-1977','#selectie-1976':'#/seizoen/1976-1977/selectie','#palmares':'#/palmares','#records':'#/records','#records-eredivisie':'#/records/eredivisie','#home':'#/'};
  for(const [a,b] of Object.entries(red))ok(n.oldToNew(a)===b,`${a} → ${n.oldToNew(a)} (verwacht ${b})`);
  const FULL=JSON.parse(files['data.json']).matches;ok(n.oldToNew('#wedstrijd-100')==='#/wedstrijd/'+n.M[100].wid&&n.M[100].d===FULL[100].d,'#wedstrijd-100 wijst naar dezelfde wedstrijd (index in data.json)');
  ok(n.oldToNew('#speler-10')==='#/speler/'+o.P[10].id,'#speler-10');
  ok(n.oldToNew('#club-5')==='#/club/'+encodeURIComponent(o.O[5].o),'#club-5');
  await go(nw,'#seizoen-1976');await sleep(20);ok(nw.location.hash==='#/seizoen/1976-1977','hash #seizoen-1976 wordt in de browser omgezet, nu: '+nw.location.hash);

  console.log('3. Berekeningen gelijk aan de huidige site');
  // minuten: de nieuwe site telt bij rood/tweede geel de minuut van de kaart (KMC); verder gelijk aan de huidige site
  const kc={};for(const c of n.KMC()){kc[c.i]=kc[c.i]||{min:0,k:0};kc[c.i].min+=c.mn;kc[c.i].k++}
  const badP=o.P.map((p,i)=>{const q=n.P[i],c=kc[i]||{min:0,k:0};const okk=['apps','st','inv','g','y','r'].every(k=>p[k]===q[k])&&p.min+c.min===q.min&&p.minK+c.k===q.minK&&(p.first&&p.first.d)===(q.first&&q.first.d);return okk?null:p.n}).filter(Boolean);
  ok(!badP.length,'spelerstotalen (prep) gelijk, op de kaartminuten na: '+badP.slice(0,5));
  ok(n.KMC().length>0,'kaartminuten gebruikt: '+n.KMC().length+' duels');
  const roox=n.P.find(p=>p.n==='John Roox');const rm=n.M.find(m=>m.d==='1994-12-10'&&m.cnt);const rl=rm&&rm.lu.find(l=>l[0]===roox.i);ok(rl&&rl.mn===65,'John Roox 10-12-1994: rood in de 65e → 65 minuten ('+(rl&&rl.mn)+')');
  await go(nw,'#/wedstrijd/1994-12-10');const rr=[...nw.document.querySelectorAll('table.lu tbody tr')].find(tr=>/John Roox/.test(tr.textContent));ok(rr&&/65'/.test(rr.querySelector('td.n').textContent)&&!/veld uit/.test(rr.textContent),'opstelling: John Roox 65 minuten, zonder tekst veld uit');
  ok(JSON.stringify(Object.values(o.S).map(s=>[s.s,s.n,s.W,s.G,s.V,s.gf,s.ga]))===JSON.stringify(Object.values(n.S).map(s=>[s.s,s.n,s.W,s.G,s.V,s.gf,s.ga])),'seizoenstotalen gelijk');
  ok(JSON.stringify(o.O.map(x=>[x.o,x.n,x.W,x.G,x.V]))===JSON.stringify(n.O.map(x=>[x.o,x.n,x.W,x.G,x.V])),'tegenstanders gelijk');
  // records zonder de kaartminuten (KMC) moeten exact gelijk zijn aan de huidige site; met = alleen de minuten anders
  const zonderKaartmin=f=>{const ls=n.KMC().map(c=>{const m=n.M.find(x=>x.d===c.d&&x.cnt&&(x.lu||[]).some(l=>l[0]===c.i));const l=m.lu.find(l=>l[0]===c.i);const v=l.mn;l.mn=null;const p=n.P[c.i];p.min-=v;p.minK--;return [l,v,p]});try{return f()}finally{for(const [l,v,p] of ls){l.mn=v;p.min+=v;p.minK++}}};
  ok(/43\.895/.test(n.records('')),'records: minuten John Roox inclusief rode kaart (43.895)');
  for(const a of ['','eredivisie','eerstedivisie','tweededivisie'])same(convOld(o.records(a)),conv(zonderKaartmin(()=>n.records(a))),'records '+(a||'alle niveaus')+' (zonder kaartminuten gelijk)');
  const tx=h=>{const d=new JSDOM('<div>'+h+'</div>').window.document;d.querySelectorAll('.sr').forEach(e=>e.remove());return norm(d.body.textContent)}; // schermlezertekst telt niet mee
  ok(tx(o.palmares())===tx(n.palmares()),'palmares (tekst) gelijk');
  ok(tx(conv(o.factPool().map(f=>f.join(' ')).join('|')))===tx(n.factPool().map(f=>f.join(' ')).join('|')),'weetjes-pool gelijk');
  const msO=o.milestones(),msN=n.milestones();ok(tx(msO.items.map(i=>i.tag+i.txt).join('|'))===tx(msN.items.map(i=>i.tag+i.txt).join('|')),'mijlpalen gelijk');
  same(tx(o.nextMatch()),tx(n.nextMatch()),'volgende wedstrijd + weetjes gelijk');
  // home: jubilea en weetjes van de week
  ow.location.hash='#home';o.route();const oj=[...ow.document.querySelectorAll('.panel')].find(p=>/Aankomende jubilea/.test(p.textContent));
  await go(nw,'#/');const nj=[...nw.document.querySelectorAll('.panel')].find(p=>/Komende jubilea/.test(p.textContent));
  const lis=p=>p?[...p.querySelectorAll('li')].map(l=>{l=l.cloneNode(true);l.querySelectorAll('.sr').forEach(e=>e.remove());return norm(l.textContent).replace(/wedstr\./g,'duels')}):['?'];ok(JSON.stringify(lis(oj))===JSON.stringify(lis(nj)),'jubilea gelijk: '+lis(oj).length+' vs '+lis(nj).length);
  const of=[...ow.document.querySelectorAll('.fact')].map(x=>norm(x.textContent)),nf_=[...nw.document.querySelectorAll('.fact')].map(x=>norm(x.textContent));ok(JSON.stringify(of)===JSON.stringify(nf_),'weetjes van de week gelijk');
  const ow8=[...ow.document.querySelectorAll('.panel')].find(p=>/Deze week in de historie/.test(p.textContent)),nw8=[...nw.document.querySelectorAll('.panel')].find(p=>/Deze week in de historie/.test(p.textContent));
  same(lis(ow8).map(s=>s.replace(/ /g,'')).join('|'),lis(nw8).map(s=>s.replace(/ /g,'')).join('|'),'deze week + jarig gelijk');

  console.log('4. Steekproeven');
  // seizoen 1976-1977
  ow.location.hash='#seizoen-1976';o.route();await go(nw,'#/seizoen/1976-1977');
  const kO=[...ow.document.querySelectorAll('.hero .kpi b')].map(b=>b.textContent),kN=[...nw.document.querySelectorAll('.hero .kpi b')].map(b=>b.textContent);ok(JSON.stringify(kO)===JSON.stringify(kN),'kerncijfers 1976-1977: '+kO+' / '+kN);
  const venray=n.M.find(m=>m.s==='1976-1977'&&/Venray/.test(m.o)&&m.lu);ok(venray,'Venray 1976-1977 met opstelling gevonden');
  if(venray){await go(nw,'#/wedstrijd/'+venray.wid);const om=o.M.find(m=>m.d===venray.d&&m.o===venray.o);ow.location.hash='#wedstrijd-'+om.id;o.route();
    const oNames=[...ow.document.querySelectorAll('.lineup .plist li')].map(li=>norm(li.querySelector('.pn a').textContent)+(venray.cnt?'|'+norm((li.querySelector('.pm .muted')||{}).textContent||''):''));
    const nNames=[...nw.document.querySelectorAll('table.lu tbody tr')].map(tr=>norm(tr.querySelector('td a').textContent)+(venray.cnt?'|'+norm(tr.querySelector('td.n').textContent):''));
    ok([...nw.document.querySelectorAll('table.lu td.n')].some(td=>/\d+'/.test(td.textContent)),'opstelling Venray toont minuten');
    ok(JSON.stringify(oNames)===JSON.stringify(nNames),'opstelling Venray gelijk ('+nNames.length+' spelers)');console.log('   Venray',venray.d,nNames.join(', '))}
  await go(nw,'#/wedstrijd/1976-08-07');const bar=nw.document.querySelector('.mk.mp');ok(bar&&/gemist/.test(bar.textContent)&&/strafschop (gemist|gestopt)/.test(bar.getAttribute('data-tip')),'tijdbalk Barcelona: gemiste strafschop');
  ok(nw.document.querySelectorAll('.gal figure').length>=1,'wedstrijd Barcelona toont gekoppelde beelden');
  ok(!/Toeschouwers[^]*Bijzonderheden[^]*toeschouwers/i.test(txt(nw,'.note')),'toeschouwers niet in bijzonderheden');
  // 2026-2027
  ow.location.hash='#selectie-2026';o.route();await go(nw,'#/seizoen/2026-2027/selectie');
  const lines=d=>[...d.querySelectorAll('.sqh')].map(h=>norm(h.textContent).replace(/^Vertrokken \(\d+\)$/,'Vertrokken'));{const som=lines(nw.document).map(t=>+(t.match(/^(?!Vertrokken)\D+\((\d+)\)$/)||[0,0])[1]).reduce((x,y)=>x+y,0);ok(som===JSON.parse(files['data.json']).squad.p.length,'selectie 2026-2027 per linie = officiële lijst ('+som+'): '+lines(nw.document).join(', '))}
  ok(nw.document.querySelectorAll('.sq-nr').length>0,'rugnummers op selectiekaarten');
  await go(nw,'#/seizoen/2026-2027');ok(/Tussenstand na speelronde/.test(txt(nw,'#main')),'tussenstand 2026-2027');ok(nw.document.querySelector('table.stand tr.me'),'VVV gemarkeerd in stand');
  ok(nw.document.querySelector('.teamfoto .bron'),'teamfoto met bron op seizoenspagina');
  // palmares
  await go(nw,'#/palmares');ok(nw.document.querySelectorAll('.palm .hero .kpi').length===4,'palmares: 4 tellers');ok(/weg naar de beker/i.test(txt(nw,'#main'))&&/vóór 1954/.test(txt(nw,'#main')),'palmares: weg naar de beker + amateurtijd');
  // speler met galerij
  const withGal=Object.entries(JSON.parse(files['beelden.json']).index.persoon).find(([k,v])=>v.length>1);
  if(withGal){await go(nw,'#/speler/'+withGal[0]);ok(nw.document.querySelector('.portrait img')&&nw.document.querySelectorAll('.gal figure').length===withGal[1].length-1,'speler '+withGal[0]+': portret + galerij ('+(withGal[1].length-1)+')')}
  await go(nw,'#/speler/huub-vercoulen');ok(nw.document.querySelector('.portrait .bron'),'portret met bron');
  // tegenstander met logo
  await go(nw,'#/club/RKC%20Waalwijk');ok(nw.document.querySelector('h1 img.badge'),'RKC Waalwijk met logo');
  await go(nw,'#/club/RBC%20Roosendaal');ok((nw.document.querySelector('h1 img.badge')||{}).src?.includes('rbc-roosendaal.png'),'RBC Roosendaal met logo');
  await go(nw,'#/club/Jong%20PSV');const jp=nw.document.querySelector('h1 img.badge');ok(jp&&/psv/i.test(jp.src),'Jong PSV krijgt PSV-logo');
  await go(nw,'#/tegenstanders');ok(nw.document.querySelectorAll('#of-res img.badge').length>=30,'tegenstanderslijst toont clublogo\'s: '+nw.document.querySelectorAll('#of-res img.badge').length);
  await go(nw,'#/seizoen/1976-1977');ok(nw.document.querySelectorAll('table.stand img.badge').length>=10,'stand 1976-1977 toont clublogo\'s');
  await go(nw,'#/beeldbank');ok(![...nw.document.querySelectorAll('#bf-res img')].some(i=>/logos\//.test(i.src)&&!/vvv/.test(i.src)),'geen tegenstanderlogo\'s in de beeldbank');
  // stadion: alleen tonen als bekend, met de naam die op de datum gold (test met voorbeelddata)
  await go(nw,'#/wedstrijd/1976-08-07');ok(!/Stadion/.test(txt(nw,'dl.info')),'geen stadionregel zonder st');
  const MI=n.MID();n.D.stadions={koel:{naam:'De Koel',plaats:'Venlo',namen:[{naam:'De Koel',van:'1972',tot:'2006-06-30'},{naam:'Seacon Stadion – De Koel',van:'2006-07-01'}]}};MI['1976-08-07'].st='koel';if(MI['2026-11-14'])MI['2026-11-14'].st='koel';
  await go(nw,'#/wedstrijd/1976-08-07');ok(/Stadion ?De Koel, Venlo/.test(txt(nw,'dl.info')),'stadionregel 1976: '+txt(nw,'dl.info'));
  if(n.MID()['2026-11-14']){await go(nw,'#/wedstrijd/2026-11-14');ok(/Stadion ?Seacon Stadion – De Koel, Venlo/.test(txt(nw,'dl.info')),'stadionnaam per periode: '+txt(nw,'dl.info'))}
  delete n.D.stadions;delete MI['1976-08-07'].st;if(MI['2026-11-14'])delete MI['2026-11-14'].st;
  await go(nw,'#/wedstrijd/1982-08-04');const al=[...nw.document.querySelectorAll('a')].find(a=>/^Alle duels tegen PSV$/.test(a.textContent));ok(al&&al.getAttribute('href')==='#/club/PSV','link Alle duels tegen PSV');
  ok(nw.document.querySelector('ul.list.dated li'),'vorige ontmoetingen met eigen datumkolom');
  // strafschoppenseries
  await go(nw,'#/wedstrijd/2023-06-03');ok(/strafschoppen 2-0/.test(txt(nw,'.mh'))&&/VVV verliest na strafschoppen/.test(txt(nw,'.mh')),'Almere 2023: strafschoppen 2-0 (thuis-uit) + verlies: '+txt(nw,'.mh .mid'));
  ok(nw.document.querySelectorAll('ol.tl.pen .pk').length===8&&/Nick Venema/.test(txt(nw,'ol.tl.pen'))&&/gestopt/.test(txt(nw,'ol.tl.pen')),'Almere 2023: verloop serie met 8 nemers');
  await go(nw,'#/wedstrijd/2008-05-04');ok(/VVV wint/.test(txt(nw,'.mh'))&&/serie verloren/.test(txt(nw,'.mh'))&&/strafschoppen 8-9/.test(txt(nw,'.mh')),'play-offs 2008: gewonnen, serie verloren: '+txt(nw,'.mh .mid'));
  await go(nw,'#/seizoen/1991-1992');ok(/n\.s\. 4-3/.test(txt(nw,'#sf-res')),'seizoenslijst toont n.s. bij strafschoppen');
  ok(n.M.filter(m=>m.pen).every(m=>m.res!=='W'||m.gf>m.ga),'uitslag gf/ga ongemoeid');
  await go(nw,'#/wedstrijd/1992-02-26');ok(/rust 1-1 ?\(strafschoppen 3-4\)/.test(txt(nw,'.mh .mid')),'strafschoppen onder ruststand: '+txt(nw,'.mh .mid'));ok(nw.document.querySelectorAll('.mh img.badge').length===2,'Sparta (historische naam) krijgt logo');
  await go(nw,'#/wedstrijd/2023-06-03');const sides=[...nw.document.querySelectorAll('.mh .side')].map(x=>[...x.querySelectorAll('.pd')].map(d=>d.classList.contains('ok')?'+':'-').join(''));
  ok(sides[0]==='--++'&&sides[1]==='----','bolletjes Almere (thuis) / VVV: '+sides.join(' / '));
  await go(nw,'#/wedstrijd/1992-02-26');ok(!nw.document.querySelector('.pd'),'geen bolletjes zonder bekend verloop');
  await go(nw,'#/wedstrijd/1992-10-28');ok([...nw.document.querySelectorAll('.mh img.badge')].some(i=>/ajax-1991-2025/.test(i.src)),'Ajax 1992-10-28: logo 1991-2025');
  await go(nw,'#/wedstrijd/1989-05-13');ok([...nw.document.querySelectorAll('.mh img.badge')].some(i=>/logos\/ajax\.svg/.test(i.src)),'Ajax 1989-05-13: klassiek logo');
  await go(nw,'#/club/Ajax');ok(/logos\/ajax\.svg/.test(nw.document.querySelector('h1 img.badge').src),'clubpagina Ajax: huidig (klassiek) logo');
  await go(nw,'#/seizoen/1976-1977');const firstP=()=>txt(nw,'#spl tbody tr td');const p0=firstP();
  nw.document.querySelector('[data-ssort="g"]').click();ok(firstP()==='Stefan Kurcinac','sorteren op goals: '+firstP());
  nw.document.querySelector('[data-ssort="g"]').click();ok(firstP()!=='Stefan Kurcinac','omgekeerd sorteren op goals');
  nw.document.querySelector('[data-ssort="n"]').click();ok(/^A/.test(firstP()),'sorteren op naam: '+firstP());
  nw.document.querySelector('[data-ssort="a"]').click();ok(firstP()===p0,'terug op duels: '+firstP());
  // 1954-1955 in twee delen
  await go(nw,'#/seizoen/1954-1955');ok(nw.document.querySelectorAll('.deelkeuze a').length===3&&/na de fusie/.test(txt(nw,'.deelkeuze a[aria-current]')),'1954-1955: keuze NBVB/KNVB, standaard KNVB na de fusie');
  const knvbN=nw.document.querySelectorAll('#sf-res tbody tr').length;
  await go(nw,'#/seizoen/1954-1955/nbvb');ok(/NBVB/.test(txt(nw,'.deelkeuze a[aria-current]'))&&/Sportclub Venlo '54/.test(txt(nw,'.hero .sub')),'NBVB gekozen: '+txt(nw,'.hero .sub').slice(0,80));
  const nb=nw.document.querySelectorAll('#sf-res tbody tr').length;ok(nb===12&&knvbN===28,'wedstrijden NBVB 12 / KNVB 28: '+nb+' / '+knvbN);
  ok(/Fortuna '54/.test(txt(nw,'table.stand'))&&nw.document.querySelector('table.stand tr.me'),'NBVB-stand met Sportclub Venlo gemarkeerd');
  await go(nw,'#/seizoen/1954-1955/nbvb/selectie');ok(nw.document.querySelectorAll('.sq').length===20,'NBVB-selectie 20 spelers: '+nw.document.querySelectorAll('.sq').length);
  await go(nw,'#/seizoen/1954-1955/knvb/selectie');ok(nw.document.querySelectorAll('.sq').length===18,'KNVB-selectie 18 spelers');
  await go(nw,'#/seizoen/1954-1955/selectie');ok(/KNVB/.test(txt(nw,'.deelkeuze a[aria-current]'))&&nw.document.querySelectorAll('.sq').length===18,'oude selectie-link → KNVB-selectie');
  // amateurduels (tp A) tellen apart
  ok(n.M.filter(m=>m.am).length>=100&&n.M.filter(m=>m.am).every(m=>!m.cnt&&m.d<'1954-11-26'),'amateurduels (tot de fusie van 1954) zichtbaar maar cnt=false');
  ok(n.M.filter(m=>m.am&&m.s==='1954-1955').length===9,'de 9 KNVB-duels najaar 1954 tellen als amateur');
  await go(nw,'#/');ok(/van 1954-1955 tot nu/.test(txt(nw,'#main')),'home: betaald voetbal vanaf 1954-1955: '+(txt(nw,'#main').match(/officiële wedstrijden van [^ ]+/)||[''])[0]);
  // 1954-1955 in drie delen (data: seizoen_delen met fase)
  await go(nw,'#/seizoen/1954-1955');ok(nw.document.querySelectorAll('.deelkeuze a').length===3,'1954-1955: drie tabjes: '+[...nw.document.querySelectorAll('.deelkeuze a b')].map(b=>b.textContent).join(' | '));
  await go(nw,'#/seizoen/1954-1955/knvb-najaar');ok(/KNVB \(najaar 1954\)/.test(txt(nw,'.deelkeuze a[aria-current]'))&&nw.document.querySelectorAll('#sf-res tbody tr').length===13,'KNVB najaar: 9 competitieduels + 4 Zilveren Bal: '+nw.document.querySelectorAll('#sf-res tbody tr').length);
  ok(/amateurduels/.test(txt(nw,'.hero .kpis'))&&/2-0-7/.test(txt(nw,'.hero .kpis'))&&/12e/.test(txt(nw,'.hero .kpis'))&&/Stand bij het afbreken/.test(txt(nw,'#main')),'KNVB najaar (amateurs): 2-0-7, 12e, stand bij het afbreken: '+txt(nw,'.hero .kpis'));
  ok(/Doelpuntenmakers/.test(txt(nw,'#main')),'KNVB najaar: doelpuntenmakers (totaal)');
  await go(nw,'#/seizoen/1954-1955/knvb-najaar/selectie');ok(nw.document.querySelectorAll('.sq').length>=10,'KNVB najaar: selectie '+nw.document.querySelectorAll('.sq').length);
  await go(nw,'#/wedstrijd/1954-09-12');ok(/Sportclub Venlo/.test(txt(nw,'.mh')),'1954-09-12 blijft het NBVB-duel (vaste ID)');
  await go(nw,'#/wedstrijd/1954-09-12-2');ok(/Limburgia/.test(txt(nw,'.mh')),'1954-09-12-2 = Limburgia - VVV');
  // puntensysteem onder de stand
  await go(nw,'#/seizoen/1976-1977');ok(/Tweepuntensysteem/.test(txt(nw,'#main')),'1976-1977: tweepuntensysteem vermeld');
  await go(nw,'#/seizoen/1994-1995');ok(/Tweepuntensysteem/.test(txt(nw,'#main')),'1994-1995: tweepuntensysteem vermeld');
  await go(nw,'#/seizoen/1995-1996');ok(!/Tweepuntensysteem/.test(txt(nw,'#main')),'1995-1996: geen tweepuntensysteem');
  await go(nw,'#/seizoen/1954-1955/nbvb');ok(/Tweepuntensysteem/.test(txt(nw,'#main')),'NBVB 1954: tweepuntensysteem vermeld');
  // selectieregel zonder id: op naam gekoppeld
  await go(nw,'#/seizoen/1954-1955/knvb-najaar/selectie');const ak=[...nw.document.querySelectorAll('a.sq')].find(a=>/Arend Koolen/.test(a.textContent));ok(ak&&ak.getAttribute('href')==='#/speler/arend-koolen'&&/twijfelachtig|Bevestigd/.test(ak.textContent),'Arend Koolen klikbaar in selectie KNVB-najaar, met notitie');
  await go(nw,'#/speler/arend-koolen');ok(/Trainer/.test(txt(nw,'#main'))&&/1954-1955/.test(txt(nw,'#main .sec'))&&/amateurcompetitie/.test(txt(nw,'#main')),'persoonspagina Arend Koolen: trainer 1954-1955 met notitie');
  // amateurstanden (tables[s].amateur, competitie), ook seizoenen zonder wedstrijden
  await go(nw,'#/seizoen/1922-1923');ok(/Amateurtijd · 2e klasse Zuid B/.test(txt(nw,'.hero'))&&/1e ?van 10 in de 2e klasse Zuid B/.test(txt(nw,'.hero .kpis'))&&/Eindstand 2e klasse Zuid B/.test(txt(nw,'#main'))&&/Amateurcompetitie: telt niet mee/.test(txt(nw,'#main')),'1922-1923: amateurstand met competitie en plek: '+txt(nw,'.hero').slice(0,120));
  await go(nw,'#/seizoenen');const r25=[...nw.document.querySelectorAll('tbody tr')].find(tr=>/^1925-1926/.test(tr.textContent.trim()));ok(r25&&/2e klasse B/.test(r25.textContent)&&/amateur/.test(r25.textContent),'overzicht: 1925-1926 met competitie en label amateur');
  // over VVV
  await go(nw,'#/vvv/oprichting');const OPR=JSON.parse(files['data.json']).oprichting;
  ok(/7 feb 1903/.test(txt(nw,'#main'))&&/M\. van Gasselt/.test(txt(nw,'#main'))&&nw.document.querySelectorAll('.verhaal article').length===OPR.verhaal.length,'oprichting: datum, eerste bestuur, verhaal');
  ok(nw.document.querySelectorAll('#main table tbody tr').length===OPR.oprichters.length,'oprichting: alle oprichters ('+OPR.oprichters.length+')');
  ok(nw.document.querySelectorAll('.bronlijst li').length===OPR.bronnen.length&&[...nw.document.querySelectorAll('.bronlijst a')].every(a=>/^https:\/\/resolver\.kb\.nl\//.test(a.href)),'oprichting: alle bronnen met Delpher-link');
  ok(nw.document.querySelectorAll('.jub article').length===OPR.jubilea.length&&nw.document.querySelectorAll('.jub a[href^="#/wedstrijd/"]').length>=1,'oprichting: jubilea met link naar jubileumwedstrijd');
  await go(nw,'#/vvv');ok(/jaar sinds de oprichting/.test(txt(nw,'#main'))&&/De naam van de club/.test(txt(nw,'#main'))&&nw.document.querySelectorAll('#tl li').length===JSON.parse(files['stats.json']).tijdlijn.length,'clubfeiten: kerncijfers, clubnamen en tijdlijn');
  nw.document.querySelector('[data-tl="prijs"]').click();ok([...nw.document.querySelectorAll('#tl li')].filter(li=>!li.hidden).every(li=>li.dataset.soort==='prijs'),'tijdlijnfilter op prijs');
  // video's en audio
  const BJ=JSON.parse(files['beelden.json']).beelden;
  const vLink=BJ.find(b=>b.soort==='video'&&b.url&&!b.bestand&&(b.koppelingen||[]).some(k=>k.type==='wedstrijd'));
  if(vLink){const wk=vLink.koppelingen.find(k=>k.type==='wedstrijd');await go(nw,'#/wedstrijd/'+wk.id);const a=nw.document.querySelector('a.vgo[href="'+vLink.url+'"]');ok(a&&a.target==='_blank'&&/Bekijk in De Schatkamer/.test(a.textContent),'video-link: knop Bekijk in De Schatkamer, opent nieuw tabblad ('+vLink.id+')')}
  const aLink=BJ.find(b=>b.soort==='audio'&&b.url&&!b.bestand&&(b.koppelingen||[]).some(k=>k.type==='wedstrijd'));
  if(aLink){const wk=aLink.koppelingen.find(k=>k.type==='wedstrijd');await go(nw,'#/wedstrijd/'+wk.id);const a=nw.document.querySelector('a.vgo[href="'+aLink.url+'"]');ok(a&&a.target==='_blank'&&/Beluister in De Schatkamer/.test(a.textContent),'audio-link: knop Beluister in De Schatkamer ('+aLink.id+')');ok(/Beeld en geluid van deze wedstrijd/.test(txt(nw,'#main')),'galerijtitel beeld en geluid')}
  if(vLink){await go(nw,'#/beeldbank');const sel=nw.document.querySelector('#bf-soort');sel.value='video';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));const fs=[...nw.document.querySelectorAll('.gal.bank figure')];const f=fs.find(x=>x.querySelector('a.vgo'));ok(f&&!/Gekoppeld aan:/.test(f.textContent)&&f.classList.contains('mini'),'beeldbank: kale miniatuur (geen koppelingen)');
    if(f){f.querySelector('.vtile').click();const vb=nw.document.querySelector('#viewerbody');ok(/Gekoppeld aan:/.test(vb.textContent)&&vb.querySelector('a.btn[target=_blank]'),'beeldbank: klik op tegel opent details met koppelingen en knop naar De Schatkamer')}}
  await go(nw,'#/seizoen/1958-1959');ok(!nw.document.querySelector('.teamfoto .vtile'),'video wordt niet als teamfoto gebruikt');
  await go(nw,'#/beeldbank');ok(/video's/.test(txt(nw,'.hero'))&&/radiofragmenten/.test(txt(nw,'.hero')),'beeldbank noemt video\'s en radiofragmenten');
  // bladeren in de vergroting
  await go(nw,'#/beeldbank');const tiles=[...nw.document.querySelectorAll('.gal.bank [data-beeld]')];tiles[0].click();
  const vt=()=>txt(nw,'#viewer .vteller'),vimg=()=>(nw.document.querySelector('#viewerbody img,#viewerbody .vext,#viewerbody video')||{}).outerHTML||'';
  const NB=+(txt(nw,'#bf-res .summary').match(/\d+/)||[0])[0];ok(vt()==='1 / '+NB,'vergroting: teller 1 / '+NB+' (alle beelden van de keuze): '+vt());const i1=vimg();
  nw.document.querySelector('#viewernext').click();ok(vt()==='2 / '+NB&&vimg()!==i1,'volgende: beeld 2');
  nw.document.dispatchEvent(new nw.KeyboardEvent('keydown',{key:'ArrowLeft',bubbles:true}));ok(vt()==='1 / '+NB&&vimg()===i1,'pijltjestoets links: terug naar beeld 1');
  nw.document.querySelector('#viewerprev').click();ok(vt()===NB+' / '+NB,'vorige vanaf 1: naar het laatste beeld (ook voorbij de eerste 60)');
  {const dl=nw.document.querySelector('#viewer');dl.close?dl.close():dl.removeAttribute('open');}
  // bronvermelding + link naar origineel (bron_url)
  const BU=JSON.parse(files['beelden.json']).beelden.find(b=>b.bron_url&&!['video','audio'].includes(b.soort)&&/Gemeentearchief/.test(b.bron||''));
  if(BU){n.openViewer(BU.id);const vb=nw.document.querySelector('#viewerbody');const a=vb.querySelector('a.orig');ok(/Gemeentearchief Venlo/.test(vb.textContent)&&a&&a.getAttribute('href')===BU.bron_url&&a.target==='_blank','vergroting: bron + Bekijk origineel bij de bron ('+BU.id+')');
    const k=(BU.koppelingen||[]).find(k=>k.type==='seizoen'||k.type==='wedstrijd');if(k){await go(nw,(k.type==='seizoen'?'#/seizoen/':'#/wedstrijd/')+k.id);ok([...nw.document.querySelectorAll('figure .bron a.orig')].some(a=>a.getAttribute('href')===BU.bron_url),'galerij: bron + link naar origineel zichtbaar onder de foto')}
    if(k&&k.type==='seizoen'){const ids=new Set([...nw.document.querySelectorAll('#main [data-beeld]')].map(x=>x.dataset.beeld));const all=JSON.parse(files['beelden.json']).index.seizoen[k.id]||[];ok(all.every(i=>ids.has(i)||(JSON.parse(files['beelden.json']).beelden.find(b=>b.id===i)||{}).soort==='audio'||ids.size>0&&nw.document.querySelector('a.vgo')),'seizoen '+k.id+': alle beelden zichtbaar ('+ids.size+' van '+all.length+')')}}
  // speler voor eigen bestand en YouTube (testbeelden, alleen in deze test)
  const BBt=n.BMAP;BBt.t1={id:'t1',soort:'video',bestand:'https://pub-x.r2.dev/video/test.mp4',bijschrift:'test',bron:'eigen',koppelingen:[]};BBt.t2={id:'t2',soort:'video',url:'https://www.youtube.com/watch?v=dQw4w9WgXcQ',bron:'YouTube',koppelingen:[]};
  n.openViewer('t1');ok(nw.document.querySelector('#viewerbody video source[src$="test.mp4"]'),'eigen mp4 speelt in de site');
  n.openViewer('t2');ok(/youtube-nocookie\.com\/embed\/dQw4w9WgXcQ/.test(nw.document.querySelector('#viewerbody').innerHTML),'YouTube via privacyvriendelijke speler');
  BBt.t3={id:'t3',soort:'audio',bestand:'https://pub-x.r2.dev/audio/test.mp3',bijschrift:'radio',bron:'eigen',koppelingen:[]};n.openViewer('t3');ok(nw.document.querySelector('#viewerbody audio[src$="test.mp3"]'),'eigen audiobestand speelt in de site');
  delete BBt.t1;delete BBt.t2;delete BBt.t3;
  // amateurtijd per speler: gelijk aan stats.json (spelers[id].amateur), apart van betaald voetbal
  {const SP=JSON.parse(files['stats.json']).spelers;const bad=[];let nA=0;
   for(const p of n.P){const st=SP[p.id]&&SP[p.id].amateur;const a=p.am&&(p.am.a||p.am.g)?p.am:null;if(!st&&!a)continue;nA++;
     if(!st||!a||st.wedstrijden!==a.a||st.goals!==a.g||st.basis!==a.st||st.invaller!==a.inv||st.seizoenen.join()!==[...a.ss].sort().join())bad.push(p.id)}
   ok(!bad.length&&nA>0,'amateurtotalen per speler gelijk aan stats.json ('+nA+' spelers): '+bad.slice(0,5));
   const both=n.P.filter(p=>p.apps&&p.am&&p.am.a);ok(both.every(p=>SP[p.id].betaald.wedstrijden===p.apps),'betaald-blok stats.json = duels betaald voetbal');
   const nass=n.P.find(p=>p.id==='gijs-nass');await go(nw,'#/speler/gijs-nass');const tb=nw.document.querySelector('table.split');
   ok(tb&&/Betaald voetbal\s*265/.test(norm(tb.textContent))&&/Amateurtijd\s*7/.test(norm(tb.textContent))&&/Totaal\s*272/.test(norm(tb.textContent)),'Gijs Nass: 265 betaald + 7 amateur = 272 ('+(tb&&norm(tb.textContent)).slice(0,120)+')');
   const only=n.P.find(p=>p.am&&p.am.a&&!p.apps&&!p.g);await go(nw,'#/speler/'+only.id);ok(/amateurduels bekend/.test(txt(nw,'#main'))&&/Amateurtijd/.test(txt(nw,'#main')),'alleen-amateurspeler heeft eigen pagina: '+only.id);
   await go(nw,'#/personen');ok(/Tijdperk/.test(txt(nw,'#main')),'spelerslijst: filter Tijdperk');
   ok(/Amat\./.test(txt(nw,'#main')),'spelerslijst: kolom Amat.')}
  // tags uit het beheerscherm: filter en zoeken in de beeldbank
  {const eerste=Object.values(n.BMAP).find(b=>!b.status);eerste.tags=['testtag-xyz'];delete eerste._m;await go(nw,'#/beeldbank');
   ok(/Alle tags/.test(txt(nw,'#main')),'beeldbank: filter Tag als er tags zijn');n.openViewer(eerste.id);ok(/testtag-xyz/.test(nw.document.querySelector('#viewerbody').textContent),'viewer toont tags');delete eerste.tags;delete eerste._m}
  // nacompetitie (verzoek #4): per seizoen tab, per groep stand + uitslagen, VVV-duels gekoppeld
  {const NCD=JSON.parse(files['data.json']).nacompetitie||{};let goed=0;const bad=[];
   for(const [sn,nc] of Object.entries(NCD)){await go(nw,'#/seizoen/'+sn+'/nacompetitie');const main=nw.document.querySelector('#main');
     const tabOk=[...main.querySelectorAll('nav.tabs a')].some(a=>a.textContent==='Nacompetitie'&&a.getAttribute('aria-current')==='page');
     const ids=nc.groepen.flatMap(g=>g.wedstrijden||[]);const linked=new Set([...main.querySelectorAll('table.ncuit a')].map(a=>a.getAttribute('href').replace('#/wedstrijd/','')));
     const nst=main.querySelectorAll('table.stand').length,want=nc.groepen.filter(g=>g.stand&&!g.finale).length;
     if(tabOk&&ids.every(i=>linked.has(i))&&nst===want&&main.querySelectorAll('table.ncuit').length===nc.groepen.length)goed++;else bad.push(sn+` tab:${tabOk} gekoppeld:${[...linked].length}/${ids.length} standen:${nst}/${want}`)}
   ok(!bad.length&&goed===Object.keys(NCD).length,'nacompetitie: '+goed+' seizoenen met stand, uitslagen en gekoppelde VVV-duels '+bad.join('; '));
   await go(nw,'#/seizoen/1990-1991');const cm=txt(nw,'#main');ok(/Competitie/.test(cm)&&/staan onder Nacompetitie/.test(cm)&&!nw.document.querySelector('#main a[href="#/wedstrijd/1991-06-09"]'),'competitietab zonder nacompetitieduels, met verwijzing');
   await go(nw,'#/seizoen/1990-1991/nacompetitie');ok(/Finale/.test(txt(nw,'#main'))&&/Tweepuntensysteem/.test(txt(nw,'#main')),'1990-91: finale en tweepuntennoot');
   await go(nw,'#/seizoen/1988-1989/nacompetitie');ok(!/Nacompetitie/.test([...nw.document.querySelectorAll('nav.tabs a')].map(a=>a.textContent).join()),'seizoen zonder nacompetitie: geen tab')}
  // bronnen per wedstrijd (bronnenlijst / broncontrole)
  {const DM=JSON.parse(files['data.json']).matches;await go(nw,'#/wedstrijd/1976-08-07');const pn=nw.document.querySelector('.panel.bronnen');
   ok(pn&&/Uitslag: 5 bronnen/.test(pn.textContent)&&/Verschillen tussen bronnen/.test(pn.textContent)&&/site: 20\.000/.test(pn.textContent),'wedstrijd 1976-08-07: bronnen, telling en verschillen');
   const kb=pn&&pn.querySelector('button[data-beeld="b1014"]');ok(!!kb,'krantenknipsel als bron opent het beeld');if(kb){kb.click();ok(/b1014|knipsel/i.test(nw.document.querySelector('#viewerbody').innerHTML),'viewer opent knipsel')}
   await go(nw,'#/wedstrijd/2026-12-04');ok(!/Nog alleen uit het clubarchief/.test(txt(nw,'#main'))&&/Transfermarkt/.test(txt(nw,'#main')),'recent duel: uitslag uit Transfermarkt, niet uit het clubarchief');
   const nv=DM.filter(m=>(m.broncontrole||{}).verschillen>0).length;await go(nw,'#/wedstrijden');const sel=[...nw.document.querySelectorAll('select')].find(x=>[...x.options].some(o=>o.value==='v'&&/verschillen/.test(o.textContent)));
   ok(!!sel,'wedstrijdlijst: filter Bronnen');if(sel){sel.value='v';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await new Promise(r=>setTimeout(r,50));ok(new RegExp('^'+nv+' ').test(norm(txt(nw,'#main .summary'))),'filter verschillen: '+nv+' duels ('+norm(txt(nw,'#main .summary'))+')')}}
  // huidige selectie: tussentijds vertrokken spelers (in squads.s via opstelling, niet op de officiële lijst) onder Vertrokken
  {const DD=JSON.parse(files['data.json']);const cur=DD.squads.cur;const off=new Set(DD.squad.p.map(q=>q.i));const weg=DD.squads.s[cur].filter(x=>!off.has(x.i)).map(x=>DD.players[x.i].n);
   await go(nw,'#/seizoen/'+cur+'/selectie');const sec=[...nw.document.querySelectorAll('#main h3')].find(h=>/Vertrokken/.test(h.textContent));const nxt=sec&&sec.nextElementSibling;
   ok(!weg.length||(sec&&weg.every(n=>nxt.textContent.includes(n))),'vertrokken spelers huidige selectie: '+weg.join(', '))}
  // verzoeken 3, 5, 7, 8, 9, 10
  {const DD=JSON.parse(files['data.json']),SS=JSON.parse(files['stats.json']),BBJ=JSON.parse(files['beelden.json']).beelden;
   for(const ta of SS.trainers_amateur){await go(nw,'#/speler/'+ta.id);const t=txt(nw,'#main');ok(/Trainer in de amateurtijd/.test(t)&&t.includes(String(ta.wedstrijden))&&t.includes(`${ta.W}-${ta.G}-${ta.V}`),'#3 amateurtrainer '+ta.naam+' ('+ta.wedstrijden+')')}
   const ni=BBJ.find(b=>b.insluitbaar===false);if(ni){n.openViewer(ni.id);const vb=nw.document.querySelector('#viewerbody');ok(!vb.querySelector('iframe')&&/Bekijk op YouTube/.test(vb.textContent),'#8 niet-insluitbaar: knop Bekijk op YouTube')}
   const yt=BBJ.find(b=>b.afspeel_url&&/start=/.test(b.afspeel_url))||BBJ.find(b=>b.afspeel_url);n.openViewer(yt.id);const ifr=nw.document.querySelector('#viewerbody iframe');ok(ifr&&ifr.getAttribute('src')===yt.afspeel_url,'#5 speler gebruikt afspeel_url');
   await go(nw,'#/vvv/oprichting');const op=txt(nw,'#main');ok(/Gedrukte bronnen/.test(op)&&/Jubileumboek 75 jaar/.test(op)&&/eerste elftal in de NVB-competitie/i.test(op)&&op.includes('Fr. Paes'),'#7 boeken en eerste NVB-elftal');
   const mb=DD.matches.find(m=>(m.bronnenlijst||[]).some(b=>b.beoordeling));await go(nw,'#/wedstrijd/'+mb.d);ok(/Uitgezochte verschillen/.test(txt(nw,'#main'))&&nw.document.querySelector('.bcbeoordeeld s'),'#9 beoordeelde verschillen doorgestreept ('+mb.d+')');
   await go(nw,'#/seizoen/1982-1983');const c=txt(nw,'#main');ok(/VVV won de derde periode/.test(c)&&/staan onder Extra competitie/.test(c)&&!nw.document.querySelector('#main a[href="#/wedstrijd/1983-01-29"]'),'#10 periodetitel en verwijzing, duels niet dubbel');
   await go(nw,'#/seizoen/1982-1983/extra');const x=txt(nw,'#main');ok(/Telt niet mee/.test(x)&&/Veendam/.test(x)&&nw.document.querySelector('#main a[href="#/wedstrijd/1983-05-03"]')&&nw.document.querySelectorAll('#main table.ncuit tbody tr').length===DD.extra_competitie['1982-1983'].programma.length,'#10 tab extra competitie')}
  // geen links naar de oude historiesite
  for(const r of routes){await go(nw,r);ok(!/historie\.vvv-venlo\.nl/.test(nw.document.body.innerHTML),'link naar historie.vvv-venlo.nl op '+r)}
  // oefenduelen in grijs
  await go(nw,'#/seizoen/1976-1977');ok(nw.document.querySelector('tr.fr'),'oefenduels grijs in seizoenslijst');
  ok(!N.errs.length,'scriptfouten: '+N.errs.join('; '));
  console.log(`\n${checks-fails}/${checks} controles geslaagd`);process.exit(fails?1:0);
})().catch(e=>{console.error(e);process.exit(1)});
