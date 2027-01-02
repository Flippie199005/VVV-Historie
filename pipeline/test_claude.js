// Test voor de site (site/; besluit Dave 20-12-2026: de enige site).
// 1. Alle pagina's renderen zonder fouten.
// 2. Geen tellingen in de html-site (besluit Dave 10-12-2026): de getallen komen uit stats.json en week.json.
// 3. Steekproeven en de verzoeken uit docs/VERZOEKEN.md.
// Gebruik (vanuit de repo-root):  node pipeline/test_claude.js
const {JSDOM}=require('jsdom');const fs=require('fs');const path=require('path');
const ROOT=path.resolve(__dirname,'..');
const rd=f=>fs.readFileSync(path.join(ROOT,f),'utf8');
const files={'stats.json':rd('site/stats.json'),'week.json':rd('site/week.json'),'clublogos.json':rd('site/clublogos.json'),'data.json':rd('site/data.json'),'beelden.json':rd('site/beelden.json'),'version.json':rd('site/version.json'),'media.json':rd('site/media.json'),'verhalen.json':rd('site/verhalen/verhalen.json')};
const fetchStub=u=>{const k=Object.keys(files).find(f=>u.includes(f));if(!k)return Promise.resolve({ok:false,json:()=>Promise.resolve(null),text:()=>Promise.resolve('')});
  return Promise.resolve({ok:true,text:()=>Promise.resolve(files[k]),json:()=>Promise.resolve(JSON.parse(files[k]))})};
let fails=0,checks=0;const ok=(c,msg)=>{checks++;if(!c){fails++;console.log('  FOUT:',msg)}};
let ZDLIJST=[];const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const norm=s=>String(s).replace(/\(overleden\)/g,'').replace(/\s+/g,' ').trim();
const ST=JSON.parse(files['stats.json']),WK=JSON.parse(files['week.json']),DD=JSON.parse(files['data.json']);
function loadNew(hash,taal,voor){
  const html=rd('site/index.html');
  const dom=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/VVV-Historie/'+(hash||'')});
  const w=dom.window;w.scrollTo=()=>{};w.fetch=fetchStub;w.HTMLDialogElement&&(w.HTMLDialogElement.prototype.showModal=function(){this.open=true});
  const errs=[];w.addEventListener('error',e=>errs.push(e.message));
  if(taal&&taal.startsWith('browser:')){const l=taal.slice(8);Object.defineProperty(w.navigator,'languages',{value:[l]});Object.defineProperty(w.navigator,'language',{value:l});taal=null}
  else w.localStorage.setItem('vvv-taal',taal||'nl'); // jsdom meldt zelf en-US als browsertaal
  const tf='site/assets/i18n/'+taal+'.js';
  if(voor)voor(w);
  w.eval((taal&&taal!=='nl'&&fs.existsSync(path.join(ROOT,tf))?rd(tf)+'\n':'')+rd('site/assets/i18n.js')+'\n'+rd('site/assets/logic.js')+'\n'+rd('site/assets/app.js')+'\n;window.__n={get BMAP(){return BMAP},openViewer,get D(){return D},get P(){return P},get M(){return M},oldToNew,fixLinks,route,MID:()=>MID,PERS:()=>PERS,BIJ:BIJDRAGEN,BIJ_MAX,TAAL,T_MIST,fds,fd,nf,sluitAan,BRUG_SEIZOENEN,NRM,ZNRM};window.$t=$t;window.$tv=$tv;');
  return {w,errs};
}
const go=async(w,h)=>{w.location.hash=h;w.dispatchEvent(new w.HashChangeEvent('hashchange'));await sleep(5)};
const txt=(w,sel)=>{const e=w.document.querySelector(sel);return e?norm(e.textContent):''};

(async()=>{
  const N=loadNew('#/');await sleep(1500);
  const nw=N.w,n=nw.__n;ok(n&&n.M&&n.M.length,'site geladen');

  console.log('1. Pagina\'s renderen');
  const routes=['#/vvv','#/vvv/oprichting','#/','#/seizoenen','#/seizoen/1976-1977','#/seizoen/1976-1977/selectie','#/seizoen/2026-2027','#/seizoen/2026-2027/selectie','#/seizoen/1958-1959','#/wedstrijden','#/wedstrijd/1976-08-07','#/wedstrijd/1965-08-15-2','#/personen','#/personen/staf','#/personen/bestuur','#/speler/huub-vercoulen','#/speler/rob-baan','#/speler/jo-van-daalen','#/tegenstanders','#/club/RKC%20Waalwijk','#/club/Jong%20PSV','#/records','#/records/eredivisie','#/palmares','#/beeldbank','#/vvv/tijdlijn','#/vvv/stadions','#/stadion/de-koel','#/stadion/de-kraal','#/personen/amateur-prof','#/verhalen','#/verhaal/bekerjaar-1959','#/verhaal/barcelona-1976','#/verhaal/de-kraal','#/zoeken/Honda','#/bijdragen','#/contact','#/speler/gijs-nass','#/speler/rob-baan','#/speler/toon-van-beek','#/bestaat-niet'];
  for(const r of routes){await go(nw,r);const t=txt(nw,'#main');ok(t.length>40&&!/undefined|NaN|\[object|null/.test(t),r+' geeft lege of foute inhoud: '+(t.match(/.{0,60}(undefined|NaN|\[object|null).{0,40}/)||[t.slice(0,120)])[0]);console.log('  ',r,t.length,'|',t.slice(0,90))}
  ok(!N.errs.length,'scriptfouten: '+N.errs.join('; '));

  console.log('2. Oude links worden omgeleid');
  const red={'#seizoen-1976':'#/seizoen/1976-1977','#selectie-1976':'#/seizoen/1976-1977/selectie','#palmares':'#/palmares','#records':'#/records','#records-eredivisie':'#/records/eredivisie','#home':'#/'};
  for(const [a,b] of Object.entries(red))ok(n.oldToNew(a)===b,`${a} → ${n.oldToNew(a)} (verwacht ${b})`);
  ok(n.oldToNew('#wedstrijd-100')==='#/wedstrijd/'+n.M[100].wid&&n.M[100].d===DD.matches[100].d,'#wedstrijd-100 wijst naar dezelfde wedstrijd (index in data.json)');
  ok(n.oldToNew('#speler-10')==='#/speler/'+DD.players[10].id,'#speler-10');
  await go(nw,'#seizoen-1976');await sleep(20);ok(nw.location.hash==='#/seizoen/1976-1977','hash #seizoen-1976 wordt in de browser omgezet, nu: '+nw.location.hash);

  console.log('3. Geen tellingen: getallen uit stats.json en week.json');
  for(const f of ['prep','mins','aggP','squadFor','records','streak','nextMatch','notable','milestones','factPool','homeCalc','palmares','seasonTop','wgv','wgvA','amateurPrep','kaartMinuten','age'])
    if(f!=='prep'&&f!=='records'&&f!=='palmares')ok(nw.eval('typeof '+f)==='undefined','rekenfunctie '+f+' bestaat niet meer');
  {const code=rd('site/assets/i18n.js')+rd('site/assets/logic.js')+rd('site/assets/app.js');ok(!/\.apps\+\+|\[m\.res\]\+\+|\.gf\+=|\.min\+=/.test(code),'geen optellingen van uitslagen/minuten in de code')}
  const T=ST.totalen;await go(nw,'#/');const home=txt(nw,'#main');
  ok(home.includes(T.betaald.wedstrijden.toLocaleString('nl-NL'))&&home.includes(T.betaald.voor.toLocaleString('nl-NL')),'home: totalen uit stats.json');
  ok(nw.document.querySelectorAll('.seasonband a').length===Object.keys(ST.seizoenen).length,'home: seizoensband uit stats.json → seizoenen');
  const vw=WK.volgende_wedstrijd;if(vw){ok(nw.document.querySelectorAll('.nm-facts li').length===(vw.feiten||[]).length,'home: weetjes over de tegenstander uit week.json');ok(home.includes(vw.o),'home: volgende wedstrijd '+vw.o)}
  ok([...nw.document.querySelectorAll('.fact')].length===WK.weetjes_week.length,'home: weetjes van de week uit week.json');
  for(const i of WK.weetjes_week)ok(home.includes(WK.weetjes[i].kop),'weetje '+WK.weetjes[i].kop);
  for(const j of WK.jubilea)ok(home.includes(j.jaren+' jaar'),'jubileum '+j.tekst);
  for(const m of WK.mijlpalen)ok(home.includes(m.label),'mijlpaal '+m.label);
  ok(!/Deze week in de historie/.test(home),'deze week in de historie niet meer op de voorpagina (wens Dave 18-12-2026)');ok(/Jarig/.test(home),'jarig blijft op de voorpagina');
  ok(!/achterstand/i.test(home),'achterstand niet getoond');
  // ontdekpagina als startpagina
  await go(nw,'#/');ok(/Onze club/i.test(txt(nw,'.ux-hero h1'))&&nw.document.querySelector('form[data-zoek]'),'ontdekpagina: hero met zoekveld');
  ok(nw.document.querySelectorAll('.ux-doors a').length===5&&nw.document.querySelectorAll('.ux-card').length===3,'ontdekpagina: vijf deuren en drie verhalen');
  ok(nw.document.querySelector('details.ux-details .seasonband'),'ontdekpagina: oude startinhoud in het uitklapblok');
  {const f=nw.document.querySelector('form[data-zoek]');f.querySelector('input').value='Honda';f.dispatchEvent(new nw.Event('submit',{bubbles:true,cancelable:true}));await sleep(10);nw.dispatchEvent(new nw.HashChangeEvent('hashchange'));await sleep(5);ok(/Keisuke Honda/.test(txt(nw,'#main')),'zoeken: Honda vindt Keisuke Honda')}
  // verhalen, jarigen, nieuwe velden van C
  {const VH=JSON.parse(files['verhalen.json']).verhalen;await go(nw,'#/verhalen');ok(nw.document.querySelectorAll('.ux-card').length===VH.filter(v=>!v.concept).length,'verhalen: overzicht');
   for(const v of VH){await go(nw,'#/verhaal/'+v.id);const t=txt(nw,'#main');ok(t.includes(v.titel)&&!/\[\[/.test(t),'verhaal '+v.id+': tekst zonder losse [[codes]]');
     for(const w of v.wedstrijden||[])ok(nw.document.querySelector('a[href="#/wedstrijd/'+w+'"]'),'verhaal '+v.id+': link naar '+w)}}
  await go(nw,'#/');{const MN=['jan','feb','mrt','apr','mei','jun','jul','aug','sep','okt','nov','dec'];const fdk2=s=>(+s.slice(8,10))+' '+MN[+s.slice(5,7)-1];const J=WK.jarigen_nu||WK.jarigen||[];const t=txt(nw,'#main .panel.jarig');ok(t,'ontdek: jarig-blok (.panel.jarig) aanwezig');ok(J.every(j=>t.includes(j.naam)),'ontdek: jarig ('+J.length+', verzoek 18: jarigen_nu)');if(WK.jarigen_nu){const extra=(WK.jarigen||[]).filter(j=>!WK.jarigen_nu.some(k=>k.id===j.id));ok(extra.every(j=>!t.includes(j.naam)||WK.jarigen_nu.some(k=>k.naam===j.naam)),'jarig: alleen gisteren, vandaag en morgen');ok(!/Gisteren|Vandaag|Morgen/.test(t)||!WK.jarigen_nu.length,'jarig: datum, geen label');ok(WK.jarigen_nu.every(j=>t.includes(fdk2(j.d))),'jarig: datum bij elke jarige')}const o=J.find(j=>j.overleden);if(o){const li=[...nw.document.querySelectorAll('#main .panel.jarig li')].find(x=>x.textContent.includes(o.naam));ok(li&&/†/.test(li.textContent)&&!/jaar/.test(li.querySelector('.r').textContent),'jarig: overleden blijft in de lijst (met † bij de naam), zonder leeftijd')}ok(!/zou \d+ jaar/.test(t),'jarig: geen "zou … jaar zijn geworden" (wens Dave 23-12-2026)')}
  ok(txt(nw,'.ux-upcoming').includes(WK.tellers.volgende_officiele_wedstrijd.toLocaleString('nl-NL')),'ontdek: officieel duel nummer uit tellers');
  {const tp=ST.trainers.find(x=>(x.periodes||[]).length>1&&x.debutanten);await go(nw,'#/speler/'+tp.id);ok(/Periodes/.test(txt(nw,'#main'))&&/Meest gebruikte spelers/.test(txt(nw,'#main'))&&txt(nw,'#main').includes(tp.debutanten+' spelers debuteerden'),'trainer: periodes, meest gebruikt, debutanten ('+tp.id+')')}
  {const rb=ST.trainers.find(x=>x.id==='rob-baan');ok(rb.laatste.d==='1978-04-30'&&!rb.per_type.E&&rb.periodes.length===1,'Rob Baan: Intertoto 1978 telt niet mee (besluit Dave 28-12-2026)')}
  await go(nw,'#/speler/frans-swinkels');ok(new RegExp('\\('+ST.overlijdensleeftijd['frans-swinkels'].jaren+' jaar\\)').test(txt(nw,'.hero')),'overlijdensleeftijd');
  {const pl=(DD.oprichting||{}).plaats;if(pl){await go(nw,'#/vvv');const r=[...nw.document.querySelectorAll('#main dt,#main th')].find(e=>/Plaats van oprichting/.test(e.textContent));const v=r&&norm(r.nextElementSibling.textContent);ok(v&&v.toLowerCase().includes(pl.naam.toLowerCase())&&(!pl.adres||v.includes(pl.adres))&&nw.document.querySelector('#main .refs'),'clubfeiten: plaats van oprichting met bron: '+v)}}
  await go(nw,'#/vvv');ok(new RegExp(WK.club.jaren_sinds_oprichting+'\\s*jaar sinds de oprichting').test(txt(nw,'#main')),'clubfeiten: jaren sinds oprichting');
  // punten uit STATUS voor D (10-12-2026)
  await go(nw,'#/speler/gijs-nass');{const t=txt(nw,'#main');{const ew=ST.spelers['gijs-nass'].eerste_wedstrijd||{};ok(/Eerste wedstrijd/.test(t)&&t.includes(ew.soort==='toernooi'&&ew.toernooi?ew.toernooi:'oefenduel'),'eerste_wedstrijd naast het debuut (soort uit stats.json)')}ok(/1937-1938/.test(txt(nw,'table'))||[...nw.document.querySelectorAll('table')].some(x=>/1937-1938/.test(x.textContent)),'carrière: seizoen met alleen toernooiduels (1937-1938)');{const ov=(ST.spelers['gijs-nass'].carriere.find(c=>c.seizoen==='1937-1938'&&c.overig)||{}).overig;ok(/Niet officieel/.test(t)&&!!ov&&t.includes(ov.wedstrijden+' duels ('+(ov.soort||[]).join(', ')+')'),'carrière: overig apart (aantal uit stats.json)')}}
  {const m=DD.matches.find(x=>x.duur===60);if(m){const wid=Object.entries(n.MID()).find(([k,v])=>v.d===m.d&&v.duur===60)[0];await go(nw,'#/wedstrijd/'+wid);ok(/Speelduur\s*2x30/.test(txt(nw,'dl.info')),'speelduur 2x30 bij '+wid)}}
  await go(nw,'#/seizoen/1958-1959');{const z=ST.seizoenen['1958-1959'];const s=txt(nw,'#sf-res .summary');ok(/^\d+ wedstrijden · \d+-\d+-\d+ · doelpunten \d+-\d+$/.test(s),'filterlijst: zichtbare rijen opgeteld: '+s)}
  // tijdbalk volgt de speelduur
  await go(nw,'#/wedstrijd/1954-08-15');{const t=[...nw.document.querySelectorAll('.track .tick')].map(x=>x.textContent).join(' ');ok(t==="0' 30' 60'",'tijdbalk 2x30: '+t)}
  await go(nw,'#/wedstrijd/2021-02-17');{const t=[...nw.document.querySelectorAll('.track .tick')].map(x=>x.textContent).join(' ');ok(t==="0' 45' 90' 105' 120'",'tijdbalk met verlenging: '+t)}
  await go(nw,'#/wedstrijd/1976-08-07');{const t=[...nw.document.querySelectorAll('.track .tick')].map(x=>x.textContent).join(' ');ok(t==="0' 45' 90'",'tijdbalk 90 min: '+t)}
  // prijzen en trainers op de seizoenspagina
  await go(nw,'#/seizoen/1958-1959');{const b=txt(nw,'.pt-blok');ok(/KNVB-beker/.test(b)&&/Willy Kment/.test(b)&&/20-10-11/.test(b),'seizoen: prijzen en trainer: '+b.slice(0,120))}
  await go(nw,'#/seizoen/1977-1978');ok(/Rob Baan/.test(txt(nw,'.pt-blok'))&&!/Jan Reker/.test(txt(nw,'.pt-blok')),'seizoen 1977-1978: Jan Reker (alleen Intertoto, interim) is geen trainer van het seizoen meer');
  // Intertoto 1961 en 1978 = zomertoernooi, telt nergens mee; UEFA Cup-nacompetitie 1987/1988 (P) wel (besluit Dave 28-12-2026)
  {const zt=DD.matches.filter(m=>m.toernooi==='Zomertoernooi (Intertoto)');ok(zt.length===12&&zt.every(m=>m.c==='V')&&!Object.values(ST.spelers).some(v=>v.betaald&&v.betaald.debuut&&zt.some(m=>m.d===v.betaald.debuut.d)),'Intertoto: 12 oefenduels, geen debuut meer in een Intertoto-duel');
   const uc=DD.matches.filter(m=>m.c==='P'&&/^198[78]-0[56]/.test(m.d));ok(uc.length===12&&uc.every(m=>ST.minuten_per_wedstrijd[m.wid||m.d]),'UEFA Cup-nacompetitie 1987/1988 telt mee');
   await go(nw,'#/wedstrijd/'+(zt[0].wid||zt[0].d));ok(/Zomertoernooi \(Intertoto\)/.test(txt(nw,'#main')),'wedstrijdpagina toont Zomertoernooi (Intertoto)');
   const th=ST.spelers['t-hol'];ok(th&&th.alleen_niet_officieel&&!th.betaald&&th.eerste_wedstrijd.toernooi==='Zomertoernooi (Intertoto)','Twan Hol: alleen niet-officieel (Intertoto 1978)');await go(nw,'#/speler/t-hol');const tt=txt(nw,'#main');ok(tt.length>40&&!/undefined|NaN/.test(tt),'Twan Hol: profiel laadt')}
  // 1944-1945 (geen competitie) onderbreekt een periode niet, alleen als dat het enige ontbrekende seizoen is (besluit Dave 29-12-2026)
  {// vaste invoer: alleen 1944-1945 ontbreekt = doorlopend; een ander of langer gat = gescheiden
   ok(nw.rng(['1942-1943','1943-1944','1945-1946','1946-1947'])==='1942–1947'&&nw.rng(['1943-1944','1945-1946'])==='1943–1946','rng: 1944-1945 als enige gat loopt door');
   ok(nw.rng(['1942-1943','1943-1944','1946-1947'])==='1942–1944, 1946–1947'&&nw.rng(['1943-1944','1944-1945','1946-1947'])==='1943–1945, 1946–1947'&&nw.rng(['1942-1943','1944-1945'])==='1942–1943, 1944–1945'&&nw.rng(['1952-1953','1954-1955'])==='1952–1953, 1954–1955','rng: elk ander gat blijft een gat');
   {const sa=n.sluitAan;ok(sa(1944,1945)&&sa(1950,1950)&&!sa(1943,1945)&&!sa(1944,1946)&&!sa(1950,1951),'sluitAan: alleen 1944-1945 overbrugt')};
   // echte data, onafhankelijk van begin- en eindjaar: de seizoenen van Kliphuis lopen aaneen op 1944-1945 na, dus de pagina toont één periode
   const ks=(ST.spelers.kliphuis||{}).seizoenen_amateur||((ST.spelers.kliphuis||{}).amateur||{}).seizoenen||[];const ky=[...new Set(ks.map(x=>+x.slice(0,4)))].sort((a,b)=>a-b);
   const gaten=ky.slice(1).flatMap((y,k)=>Array.from({length:y-ky[k]-1},(_,q)=>ky[k]+1+q));
   ok(ky.includes(1943)&&ky.includes(1945)&&gaten.length===1&&gaten[0]===1944,'Kliphuis: data met alleen 1944-1945 als gat (voorwaarde voor de volgende controle): gaten '+JSON.stringify(gaten));
   await go(nw,'#/speler/kliphuis');const kt=txt(nw,'#main .kpis');const per=kt.match(/\d{4}–\d{4}/g)||[];
   ok(per.length===1&&per[0]===ky[0]+'–'+(ky[ky.length-1]+1)&&!/\d{4}–\d{4},/.test(kt),'Kliphuis: één doorlopende periode ('+(ky[0]+'–'+(ky[ky.length-1]+1))+'): '+kt)}
  // bijnamen (players[].bijn / staff[].bijn, besluit Dave 29-12-2026): bij de volledige naam of als regel "Bijnaam", en vindbaar
  {const met=[...DD.players,...DD.staff].filter(x=>(x.bijn||[]).length&&x.id);ok(met.length>0,'data heeft personen met een bijnaam');
   const fnM=met.find(x=>x.fn),zonder=met.find(x=>!x.fn&&!DD.players.concat(DD.staff).some(y=>y.id===x.id&&y.fn));
   if(fnM){await go(nw,'#/speler/'+fnM.id);ok(txt(nw,'#main .hero').includes('Volledige naam: '+fnM.fn+' ('+fnM.bijn.map(b=>'"'+b+'"').join(', ')+')'),'bijnaam tussen haakjes bij de volledige naam: '+fnM.id)}
   if(zonder){await go(nw,'#/speler/'+zonder.id);ok(txt(nw,'#main .hero').includes((zonder.bijn.length>1?'Bijnamen: ':'Bijnaam: ')+zonder.bijn.join(', ')),'zonder volledige naam: regel Bijnaam: '+zonder.id)}
   for(const x of met){await go(nw,'#/zoeken/'+encodeURIComponent(x.bijn[0]));const t=txt(nw,'#main');ok(t.includes(x.n)&&t.includes('"'+x.bijn[0]+'"'),'zoeken op bijnaam '+x.bijn[0]+' vindt '+x.n)}
   const sp=met.find(x=>DD.players.some(p=>p.id===x.id&&ST.spelers[p.id]));if(sp){await go(nw,'#/personen');const q=nw.document.querySelector('#pf input[type=search]');q.value=sp.bijn[0];q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);
     const rows=[...nw.document.querySelectorAll('#pf-res tbody tr')];ok(rows.length>=1&&rows.some(r=>r.textContent.includes(sp.n)&&r.textContent.includes('"'+sp.bijn[0]+'"')),'spelerslijst: filter op bijnaam '+sp.bijn[0]);q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}
   for(const [l,w] of [['de','Spitzname: '],['en','Nickname: ']])if(zonder&&zonder.bijn.length===1){const L=loadNew('#/speler/'+zonder.id,l);await sleep(1500);ok(txt(L.w,'#main .hero').includes(w+zonder.bijn[0]),l+': '+w+zonder.bijn[0])}}
  // onvolledige sterfdatum dj (besluit Dave 29-12-2026): als overleden, maand + jaar of alleen jaar, zonder waarschijnlijk en zonder leeftijd
  {const dj=[...DD.players,...(DD.staff||[])].filter(x=>x.dj&&x.id&&!x.dd);ok(dj.length>0,'data heeft een onvolledige sterfdatum dj');
   const NLM=['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december'];
   const verw=(l,x)=>{const [y,m]=x.dj.split('-');return m?(l==='nl'?NLM[m-1]:new Date(2000,m-1,1).toLocaleDateString({de:'de-DE',en:'en-US'}[l],{month:'long'}))+' '+y:y};
   for(const x of dj.slice(0,3))for(const [l,woord,inw] of [['nl','Overleden',' in '],['de','Gestorben',' in '],['en','Died',' in ']]){
     const L=l==='nl'?{w:nw}:loadNew('#/speler/'+x.id,l);if(l==='nl')await go(nw,'#/speler/'+x.id);else await sleep(1500);
     const h=txt(L.w,'#main .hero'),zin=woord+' '+verw(l,x)+(x.dp?inw+x.dp:'');
     ok(h.includes(zin),l+': '+x.id+' toont "'+zin+'"');ok(!/waarschijnlijk|wahrscheinlich|probably|probable|datum onbekend|Datum unbekannt|date unknown/i.test(txt(L.w,'#main .hero p.sub')),l+': '+x.id+' zonder waarschijnlijk of onbekend');
     ok(!/^ ?\(\d/.test(h.split(zin)[1]||''),l+': '+x.id+' geen leeftijd bij overlijden');ok(/†/.test(txt(L.w,'#main h1')),l+': '+x.id+' kruisje in de titel')}
   const ja=(DD.players.find(x=>x.dj&&/^\d{4}$/.test(x.dj)));if(ja){await go(nw,'#/speler/'+ja.id);ok(txt(nw,'#main .hero').includes('Overleden '+ja.dj),'alleen jaar: Overleden '+ja.dj)}
   const W=JSON.parse(rd('site/week.json'));for(const j of (W.jarigen||[]).filter(j=>dj.some(x=>x.id===j.id)))ok(j.overleden===true,'week.json: '+j.id+' jarig als overleden')}
  // doelpunten zonder stand (bijv. VVV – Kolping SDW 4-6-1944): elke maker staat in het scoreverloop, zonder "undefined" of lege stand
  {const m=DD.matches.find(m=>(m.ev||[]).some(e=>!e.s&&e.i!=null)&&(m.ev||[]).some(e=>e.s));ok(!!m,'data heeft een duel met doelpunten zonder stand');
   if(m){await go(nw,'#/wedstrijd/'+(m.wid||m.d));const L=[...nw.document.querySelectorAll('#main ol.tl li')];const tx=txt(nw,'#main ol.tl');
    ok(L.length===m.ev.length&&m.ev.every(e=>e.i==null||tx.includes(DD.players[e.i].n||DD.players[e.i])),'duel '+m.d+': alle makers in het scoreverloop');
    ok(!/undefined|NaN|null/.test(tx)&&!L.some(li=>/(^|\s)-(\s|$)/.test((li.querySelector('.ts')||{}).textContent||'')),'duel '+m.d+': geen lege stand of undefined')}}
  // clubmens met eigen bron (staff[].src) en zonder functie: de bron staat op de pagina, geen "clubarchief" en geen lege functieregel
  {const x=(DD.staff||[]).find(p=>p.id&&p.f!=='T'&&(p.src||[]).some(b=>b[0]&&b[0]!=='beheer'&&/^https?:/.test(b[1]||''))&&!(p.rollen||[]).length);ok(!!x,'data heeft een clubmens met een eigen bron');
   if(x){await go(nw,'#/speler/'+x.id);const t=txt(nw,'#main');const b=x.src.find(b=>b[0]&&b[0]!=='beheer');ok(t.includes(b[0])&&!t.includes('Bron: VVV-Venlo clubarchief'),x.id+': eigen bron getoond, niet het clubarchief');
    ok(!/undefined|null|NaN/.test(t),x.id+': geen undefined op de pagina')}}
  // tegenstanders: soort club (clubsoort) en oefenduels (oefen_tegenstanders) apart van officieel; clubs met alleen oefenduels hebben een pagina en link
  {const O=ST.oefen_tegenstanders||{},CS=DD.clubsoort||{};const oo=Object.keys(O).find(c=>O[c].alleen_oefen&&O[c].betaald&&!c.includes('/')&&DD.matches.some(m=>m.o===c));ok(!!oo,'stats heeft een club met alleen oefenduels');
   const sel=async(k,v)=>{const e=nw.document.getElementById('of-'+k);e.value=v;e.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(15)};
   await go(nw,'#/tegenstanders');ok(nw.document.getElementById('of-d').value==='o'&&nw.document.getElementById('of-tp').value==='b','tegenstanders: standaard officieel, betaald voetbal');
   const rijN=c=>{const a=nw.document.querySelector('#main a[href="#/club/'+encodeURIComponent(c)+'"]');const tr=a&&a.closest('tr');return tr?tr.querySelectorAll('td.n')[0].textContent.trim():null};
   await sel('d','v');const ov=Object.keys(O).filter(c=>O[c].betaald).sort((a,b)=>O[b].betaald.wedstrijden-O[a].betaald.wedstrijden)[0];
   ok(rijN(ov)===String(O[ov].betaald.wedstrijden),'tegenstanders oefenduels: '+ov+' met het aantal oefenduels uit stats.json');
   await sel('cs','prof');const rs=[...nw.document.querySelectorAll('#main tbody tr[data-href^="#/club/"]')].map(r=>decodeURIComponent(r.dataset.href.slice(7)));ok(rs.length>0&&rs.every(c=>(CS[c]||{}).s==='prof'),'tegenstanders: filter profclubs');
   await sel('cs','');await sel('d','o');
   if(oo){const q=nw.document.querySelector('#main form.filters input[type=search]');q.value=oo;q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(15);
     ok(!!nw.document.getElementById('of-oefalt')&&rijN(oo)===String(O[oo].betaald.wedstrijden),'tegenstanders: '+oo+' (alleen oefenduels) onder officieel geeft de verwijzing naar de oefenduels');
     q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5);
     const m=DD.matches.find(m=>m.o===oo);await go(nw,'#/wedstrijd/'+(m.wid||m.d));ok(!!nw.document.querySelector('#main .mh a[href="#/club/'+encodeURIComponent(oo)+'"]'),'wedstrijd: link naar club met alleen oefenduels');
     await go(nw,'#/club/'+encodeURIComponent(oo));ok(/Oefenduels \(tellen niet mee\)/.test(txt(nw,'#main'))&&!!nw.document.querySelector('.hero .cslab'),'clubpagina '+oo+': blok oefenduels en soort club')}
   const pc=Object.keys(ST.tegenstanders).find(c=>(CS[c]||{}).s==='prof');if(pc){await go(nw,'#/club/'+encodeURIComponent(pc));ok(txt(nw,'.hero .cslab')==='Profclub','clubpagina '+pc+': label profclub')}}
  // oprichters (players/staff .opr): label op de persoonspagina met link naar de oprichters, ster met uitleg in lijsten, legenda alleen bij een ster
  {const OP=[...(DD.players||[]),...(DD.staff||[])].filter(x=>x.opr);ok(OP.length>0,'data heeft een oprichter met opr');
   if(OP.length){const x=OP[0];await go(nw,'#/speler/'+x.id);const lab=nw.document.querySelector('.hero .oprlab a');
     ok(lab&&lab.getAttribute('href')==='#/vvv/oprichting/oprichters'&&lab.textContent.includes('Oprichter 1903'),'persoon '+x.id+': label oprichter met link');
     ok(x.opr!==2||/waarschijnlijk dezelfde persoon/.test(txt(nw,'.hero .oprlab')),'persoon '+x.id+': opr 2 met zichtbare uitleg');
     await go(nw,'#/vvv/oprichting/oprichters');const sec=nw.document.getElementById('sec-oprichters');
     const mp=((DD.oprichting||{}).oprichters||[]).filter(o=>o.persoon);ok(!!sec&&mp.every(o=>sec.querySelector('a[href="#/speler/'+o.persoon+'"]')),'oprichtingspagina: naam linkt naar de persoon');
     const sz=Object.keys(ST.seizoenen||{}).find(s=>(ST.seizoenen[s].selectie||[]).some(r=>OP.some(q=>q.id===r.id)));
     if(sz){await go(nw,'#/seizoen/'+sz+'/selectie');const st=nw.document.querySelector('#main a.sq .oprster');ok(st&&/Oprichter van VVV/.test(st.getAttribute('aria-label')||'')&&!!nw.document.querySelector('#main .oprleg'),'selectie '+sz+': ster met uitleg en legenda')}
     const zonder=Object.keys(ST.seizoenen||{}).find(s=>(ST.seizoenen[s].selectie||[]).length&&!(ST.seizoenen[s].selectie||[]).some(r=>OP.some(q=>q.id===r.id)));
     if(zonder){await go(nw,'#/seizoen/'+zonder+'/selectie');ok(!nw.document.querySelector('#main .oprleg')&&!nw.document.querySelector('#main .oprster'),'selectie zonder oprichter: geen ster en geen legenda')}
     for(const l of ['de','en']){const L=loadNew('#/speler/'+x.id,l);await sleep(1500);const a=L.w.document.querySelector('.hero .oprlab');ok(a&&!/Oprichter|waarschijnlijk/.test(a.textContent),l+': label oprichter vertaald')}}}
  // periode amateurtijd uit spelers[id].seizoenen_amateur (met oefenduels); alleen-oefenspelers herkenbaar met 0 officiële duels
  {const SP=ST.spelers||{};const rngT=ss=>{const w=nw.rng(ss);return w};
   const mix=Object.keys(SP).find(k=>SP[k].amateur&&!SP[k].betaald&&(SP[k].seizoenen_amateur||[]).length>(SP[k].amateur.seizoenen||[]).length);ok(!!mix,'stats heeft een speler met extra oefenseizoenen');
   if(mix){await go(nw,'#/speler/'+mix);ok(txt(nw,'.hero .kpis').includes(rngT(SP[mix].seizoenen_amateur)),'speler '+mix+': seizoensbereik uit seizoenen_amateur')}
   const oe=Object.keys(SP).find(k=>SP[k].alleen_niet_officieel&&!SP[k].amateur&&!SP[k].betaald&&(SP[k].seizoenen_amateur||[]).length);ok(!!oe,'stats heeft een alleen-oefenspeler met periode');
   if(oe){await go(nw,'#/speler/'+oe);const k=txt(nw,'.hero .kpis');ok(k.includes(rngT(SP[oe].seizoenen_amateur))&&k.includes('alleen oefenduels')&&/(^|\D)0(\D|$)/.test(k),'speler '+oe+': periode met alleen oefenduels en 0 officiële duels');
     await go(nw,'#/personen');const r=[...nw.document.querySelectorAll('#main tr[data-href="#/speler/'+oe+'"]')];
     if(r.length)ok(r[0].textContent.includes('alleen oefenduels')&&!r[0].textContent.includes('nog geen duel'),'lijst: alleen-oefenspeler met periode en markering')}}
  // seizoen: oefenspelers (selectie[].alleen_oefen) apart met "alleen oefenduels (n)", niet in de tabel met officiële duels; seizoensnotitie in de gekozen taal met bron
  {const SZ=ST.seizoenen||{};const sOe=Object.keys(SZ).find(s=>(SZ[s].selectie||[]).some(r=>r.alleen_oefen));ok(!!sOe,'stats heeft oefenspelers in een selectie');
   if(sOe){const oe=SZ[sOe].selectie.filter(r=>r.alleen_oefen);await go(nw,'#/seizoen/'+sOe);const blok=nw.document.querySelector('#main .oefenspelers');
     ok(blok&&oe.every(r=>blok.querySelector('a[href="#/speler/'+r.id+'"]')&&blok.textContent.includes('alleen oefenduels ('+r.oefenduels+')')),'seizoen '+sOe+': oefenspelers met aantal');
     ok(!oe.some(r=>nw.document.querySelector('#spl a[href="#/speler/'+r.id+'"]')),'seizoen '+sOe+': oefenspelers niet in de tabel met officiële duels');
     await go(nw,'#/seizoen/'+sOe+'/selectie');ok(oe.every(r=>{const a=nw.document.querySelector('#main a.sq[href="#/speler/'+r.id+'"]');return a&&a.textContent.includes('alleen oefenduels ('+r.oefenduels+')')}),'selectie '+sOe+': oefenspelers gemarkeerd')}
   const sN=Object.keys(SZ).find(s=>SZ[s].notitie);ok(!!sN,'stats heeft een seizoensnotitie');
   if(sN){const n=SZ[sN].notitie;await go(nw,'#/seizoen/'+sN);const e=nw.document.querySelector('.hero .sznnoot');
     ok(e&&e.textContent.includes(n.nl)&&(n.bronnen||[]).every(b=>e.textContent.includes(b.naam)),'seizoen '+sN+': notitie met bronnen');
     for(const l of ['de','en']){const L=loadNew('#/seizoen/'+sN,l);await sleep(1500);const x=L.w.document.querySelector('.hero .sznnoot');ok(x&&x.textContent.includes(n[l]),l+': seizoensnotitie in de gekozen taal')}}}
  // uitslag na toegewezen protest (na_protest): "(x-y)" achter de uitslag in lijsten en op de wedstrijdpagina, met uitleg; de uitslag zelf blijft
  {const NP=(DD.matches||[]).filter(m=>Array.isArray(m.na_protest));ok(NP.length>0,'data heeft een duel met na_protest');
   for(const m of NP){const w=m.wid||m.d;const hs=m.h?m.gf:m.ga,as=m.h?m.ga:m.gf,ns=m.na_protest.join('-');
     await go(nw,'#/wedstrijd/'+w);const big=nw.document.querySelector('.mh .big'),npx=nw.document.querySelector('.mh .npx');
     ok(big&&big.textContent.trim()===hs+'-'+as,'na_protest '+w+': uitslag blijft '+hs+'-'+as);
     ok(npx&&npx.textContent.includes('('+ns+')')&&npx.textContent.includes('telt als '+hs+'-'+as),'na_protest '+w+': (x-y) met zichtbare uitleg');
     await go(nw,'#/seizoen/'+m.s);const a=[...nw.document.querySelectorAll('#main tr[data-href="#/wedstrijd/'+w+'"]')];
     ok(a.length>0&&a.every(r=>{const e=r.querySelector('td.score .np');return e&&e.textContent==='('+ns+')'&&/protest/.test(e.title)}),'na_protest '+w+': (x-y) met uitleg in de wedstrijdlijst')}
   const zonder=(DD.matches||[]).find(m=>!m.na_protest&&m.gf!=null&&m.s===NP[0].s);if(zonder)ok(!nw.document.querySelector('#main tr[data-href="#/wedstrijd/'+(zonder.wid||zonder.d)+'"] .np'),'geen (x-y) zonder na_protest');
   ok(!nw.document.querySelector('#main table.stand .np'),'geen (x-y) in de stand');
   for(const l of ['de','en']){const L=loadNew('#/wedstrijd/'+(NP[0].wid||NP[0].d),l);await sleep(1500);const W=L.w;const x=W.document.querySelector('.mh .npx');
     ok(x&&!/toegewezen|telt als/.test(x.textContent)&&x.textContent.includes(NP[0].na_protest.join('-')),l+': uitleg na protest vertaald')}}
  // berekende stand (tables[s].berekend): kop "Berekende stand (x van y duels)" met uitleg, eindplaats alleen met bron; in DE/EN vertaald
  {const B=Object.entries(DD.tables||{}).filter(([,t])=>t.berekend);ok(B.length>0,'data heeft een berekende stand');
   for(const [sn,t] of B){await go(nw,'#/seizoen/'+sn);const kop='Berekende stand ('+t.berekend.duels+' van '+t.berekend.van+' duels)';
     ok([...nw.document.querySelectorAll('#main h2')].some(h=>h.textContent.includes(kop))&&!!nw.document.querySelector('#main .berekendnoot'),'stand '+sn+': kop berekende stand met uitleg');
     ok(!t.eindplaats||!!nw.document.querySelector('#main .eindplaats'),'stand '+sn+': eindplaats met bron');
     ok(![...nw.document.querySelectorAll('#main h2')].some(h=>/^Eindstand/.test(h.textContent.trim())&&h.closest('section').querySelector('.berekendnoot')),'stand '+sn+': niet als eindstand')}
   for(const l of ['de','en']){const [sn,t]=B[0];const L=loadNew('#/seizoen/'+sn,l);await sleep(1500);const W=L.w;const kop=W.$t("Berekende stand ({0} van {1} duels)",[t.berekend.duels,t.berekend.van]);
     ok(!kop.startsWith('Berekende')&&[...W.document.querySelectorAll('#main h2')].some(h=>h.textContent.includes(kop))&&!/Door ons berekend/.test(txt(W,'#main')),l+': berekende stand vertaald')}}
  // soortfilter: een type staat er alleen in als er duels van dat type zijn (type O "onbekend" verdwijnt vanzelf; 'O' zelf = alle officiële)
  {await go(nw,'#/wedstrijden');const O=[...nw.document.querySelectorAll('#mf-c option')];const T=DD.types||{};
   for(const k of Object.keys(T)){const bet=DD.matches.some(m=>m.c===k&&m.tp!=='A'&&!m.toernooi),am=DD.matches.some(m=>m.c===k&&m.tp==='A'&&!m.toernooi);
     const ob=O.some(o=>o.textContent.startsWith('Betaald voetbal – '+T[k]+' (')||o.textContent==='Betaald voetbal – '+T[k]),oa=O.some(o=>o.textContent.startsWith('Amateurtijd – '+T[k]+' (')||o.textContent==='Amateurtijd – '+T[k]);
     if(!bet)ok(!ob,'soortfilter: geen keuze "Betaald voetbal – '+T[k]+'" zonder duels');if(!am)ok(!oa,'soortfilter: geen keuze "Amateurtijd – '+T[k]+'" zonder duels')}
   ok(O.some(o=>o.value==='O'),'soortfilter: "alle officiële" blijft')}
  // tijdlijn in DE/EN: elke regel (tekst en notitie) van de clubtijdlijn en de oprichtingspagina heeft een vertaling (vaste zin via patroon of
  // losse vertaling). Handgeschreven regels (tijdlijn.json, oprichting.json, jubilea, notities) zonder vertaling: fout. Regels die build_stats.py
  // zelf maakt (ook na de automatische wedstrijdinvoer): alleen een waarschuwing, zodat die invoer er niet op stukloopt.
  {const HJ=JSON.parse(rd('pipeline/tijdlijn.json'));const hand=new Set([...(Array.isArray(HJ)?HJ:(HJ.gebeurtenissen||Object.values(HJ).find(Array.isArray)||[])).map(x=>x&&x.tekst),
     ...(DD.oprichting.tijdlijn||[]).map(x=>x.tekst)]);
   const R=[...ST.tijdlijn.map(x=>({t:x.tekst,h:hand.has(x.tekst)||x.soort==='jubileum'})),...ST.tijdlijn.filter(x=>x.notitie).map(x=>({t:x.notitie,h:true,n:1})),...(DD.oprichting.tijdlijn||[]).map(x=>({t:x.tekst,h:true}))];
   ok(R.length>0&&R.some(r=>r.h)&&R.some(r=>!r.h),'tijdlijn heeft handgeschreven en afgeleide regels');
   for(const l of ['de','en']){const L=loadNew('#/vvv/tijdlijn',l);await sleep(1500);const W=L.w;
     const vert=r=>W.tlVert(r.t)!=null;const fout=R.filter(r=>r.h&&!vert(r)),waarsch=R.filter(r=>!r.h&&!vert(r));
     ok(!fout.length,l+': elke handgeschreven tijdlijnregel vertaald'+(fout.length?': ontbreekt bij '+fout.slice(0,5).map(r=>r.t.slice(0,60)).join(' | '):''));
     if(waarsch.length)console.log('  LET OP ('+l+'): afgeleide tijdlijnregel zonder vertaling (patroon in app.js, TLPAT): '+waarsch.slice(0,5).map(r=>r.t.slice(0,60)).join(' | '));
     const tx=txt(W,'#tl');const nl=ST.tijdlijn.filter(x=>W.tlVert(x.tekst)&&W.tlVert(x.tekst)!==x.tekst&&!tx.includes(W.tlVert(x.tekst)));ok(!nl.length,l+': clubtijdlijn toont de vertaalde regels'+(nl.length?' (niet: '+nl[0].tekst.slice(0,50)+')':''));
     ok(!/\{\d\}/.test(tx),l+': geen lege plekhouders in de tijdlijn')}}
  // tijdlijn: regels met alleen een maand (1905-1906) uit oprichting.json zijn vertaald, staan op volgorde en tonen in DE/EN de vertaling
  {const I={de:rd('site/assets/i18n/de.js'),en:rd('site/assets/i18n/en.js')};const has=(l,t)=>I[l].includes(JSON.stringify(t)+':');
   const OT=(DD.oprichting.tijdlijn||[]).filter(x=>/^190[56]-\d\d$/.test(x.datum));ok(OT.length>0,'oprichting heeft tijdlijnregels met een maand in 1905-1906');
   ok(OT.every(x=>has('de',x.tekst)&&has('en',x.tekst)),'tijdlijnregels 1905-1906 (maand) vertaald (DE/EN)');
   const D0=DD.oprichting.tijdlijn.map(x=>x.datum);ok(D0.every((d,i)=>!i||D0[i-1].slice(0,7)<=d.slice(0,7)),'oprichting: tijdlijn op datum');
   const SI=OT.map(x=>ST.tijdlijn.findIndex(y=>y.tekst===x.tekst));ok(SI.every(i=>i>=0)&&SI.every((v,i)=>!i||SI[i-1]<v),'clubtijdlijn: regels 1905-1906 aanwezig en op volgorde');
   for(const l of ['de','en']){const L=loadNew('#/vvv/tijdlijn',l);await sleep(1500);const tx=txt(L.w,'#tl');const tr=L.w.$tv(OT[0].tekst);ok(tr!==OT[0].tekst&&tx.includes(tr)&&!tx.includes(OT[0].tekst),l+': tijdlijnregel vertaald op de clubtijdlijn');
     L.w.location.hash='#/vvv/oprichting';await sleep(400);ok(txt(L.w,'#main .tlijn').includes(tr),l+': tijdlijnregel vertaald op de oprichtingspagina')}}
  // toernooien in het soortfilter (wens Dave 30-12-2026): Memorial = oefenduel betaald voetbal, direct na Oefenduel; Intertoto apart; amateurtoernooien bij de amateurtijd
  {const MEM=DD.matches.filter(m=>m.toernooi&&m.tp!=='A'&&m.c==='V'&&m.toernooi!=='Zomertoernooi (Intertoto)');const IT=DD.matches.filter(m=>m.toernooi==='Zomertoernooi (Intertoto)');ok(MEM.length>0,'data heeft een toernooi in het betaald voetbal (Memorial)');
   await go(nw,'#/wedstrijden');const sel=nw.document.querySelector('#mf-c');const O=[...sel.options];const iV=O.findIndex(o=>o.value==='V');const memT=[...new Set(MEM.map(m=>m.toernooi))];
   ok(iV>=0&&memT.every((t,j)=>O.slice(iV+1,iV+1+O.length).some(o=>o.value==='t:'+t))&&O[iV+1]&&O[iV+1].value.startsWith('t:')&&/^Betaald voetbal – /.test(O[iV+1].textContent),'soortfilter: Memorial direct na Oefenduel in de groep betaald voetbal');
   ok(memT.every(t=>O.some(o=>o.value==='t:'+t&&o.textContent.startsWith('Betaald voetbal – '+t))),'label "Betaald voetbal – <toernooi>"');
   if(IT.length)ok(O.some(o=>o.value==='t:Zomertoernooi (Intertoto)'&&o.textContent.startsWith('Betaald voetbal – Zomertoernooi (Intertoto)')),'Intertoto in de groep betaald voetbal');
   const am=[...new Set(DD.matches.filter(m=>m.toernooi&&m.tp==='A').map(m=>m.toernooi))];ok(am.every(t=>O.some(o=>o.value==='t:'+t&&o.textContent.startsWith('Amateurtijd – toernooi '+t))),'amateurtoernooien als "Amateurtijd – toernooi …"');
   ok(!O.some(o=>/^Toernooi – /.test(o.textContent)),'geen losse "Toernooi – …" meer onderaan');
   const verw=DD.matches.filter(m=>m.c==='V'&&m.tp!=='A'&&!m.gestaakt&&!m.geschrapt&&(!m.toernooi||m.toernooi!=='Zomertoernooi (Intertoto)')).length;ok(O[iV].textContent.includes('('+verw+')'),'Oefenduel telt de Memorial mee en de Intertoto niet ('+verw+')');
   sel.value='V';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(15);ok(+((nw.document.querySelector('#mf-res .summary b')||{}).textContent||'').replace(/\D/g,'')===verw,'lijst Oefenduel = aantal in de keuzelijst');
   sel.value='t:'+memT[0];sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(15);ok(nw.document.querySelectorAll('#mf-res tbody tr').length===Math.min(300,MEM.filter(m=>m.toernooi===memT[0]).length),'oude filterwaarde t:'+memT[0]+' werkt');sel.value='';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(10);
   const m0=MEM[0];for(const l of ['nl','de','en']){const W=l==='nl'?nw:loadNew('#/wedstrijd/'+(m0.wid||m0.d),l).w;if(l==='nl')await go(nw,'#/wedstrijd/'+(m0.wid||m0.d));else await sleep(1500);const inf=txt(W,'#main dl.info');
     ok(inf.includes(W.$tv('Oefenduel')+' · '+W.$tv(m0.toernooi)),l+': Memorial-duel als oefenduel met de Memorial als label')}}
  // standnotities vertaald: 1915-16 en 1921-22 moeten DE/EN hebben; andere standnotities zonder vertaling geven een waarschuwing (geen fout)
  {const I={de:rd('site/assets/i18n/de.js'),en:rd('site/assets/i18n/en.js')};const has=(l,t)=>I[l].includes(JSON.stringify(t)+':');
   const N=[...Object.entries(DD.tables||{}).filter(([,t])=>t.notitie).map(([k,t])=>['stand '+k,t.notitie]),
     ...Object.entries(DD.nacompetitie||{}).flatMap(([k,n])=>(n.groepen||[]).filter(g=>g.stand&&g.stand.notitie).map(g=>['nacompetitie '+k,g.stand.notitie])),
     ...Object.entries(DD.seizoen_delen||{}).flatMap(([k,L])=>L.filter(x=>x.stand&&typeof x.stand==='object'&&x.stand.notitie).map(x=>['deel '+k+' '+x.deel,x.stand.notitie]))];
   ok(N.length>0,'data heeft standnotities');const mist=N.filter(([,t])=>!has('de',t)||!has('en',t)).map(([w])=>w);
   ok(!mist.length,'elke standnotitie vertaald (DE/EN)'+(mist.length?': ontbreekt bij '+mist.join(', '):''));
   // competitienamen van amateurduels met een vertaling: in DE/EN in de soort van het duel en als niveau van het seizoen
   {const cm=DD.matches.find(m=>m.tp==='A'&&m.competitie==='Noodcompetitie NVB, Zuidelijke afdeling D');ok(!!cm&&has('de',cm.competitie)&&has('en',cm.competitie),'competitienaam noodcompetitie 1914 vertaald (DE/EN)');
    if(cm){for(const l of ['de','en']){const L=loadNew('#/seizoen/'+cm.s,l);await sleep(1500);const w=L.w;const tr=w.$tv(cm.competitie);ok(tr!==cm.competitie&&txt(w,'#main').includes(tr)&&!txt(w,'#main').includes(cm.competitie),'seizoen '+cm.s+' ('+l+'): competitienaam vertaald')}}}
   await go(nw,'#/seizoen/1915-1916');const sn=nw.document.querySelector('#main .standnoot');ok(sn&&!sn.classList.contains('small'),'lange standnotitie als gewone alinea')}
  // samengevoegde clubs: oude namen sturen door, zoeken vindt de club, duels met ot tonen de naam van toen en linken naar de huidige club
  {const AL=Object.entries(DD.clubaliassen||{}).filter(([a,t])=>ST.tegenstanders[t]&&!ST.tegenstanders[a]&&!DD.matches.some(m=>m.o===a));ok(AL.length>0,'data heeft clubaliassen naar tegenstanders');
   const OT=DD.matches.filter(m=>m.ot);ok(OT.length>0,'data heeft duels met naam van toen (ot)');
   for(const [a,t] of AL.slice(0,40)){await go(nw,'#/');const h0=nw.history.length;await go(nw,'#/club/'+encodeURIComponent(a));
     ok(nw.location.hash==='#/club/'+encodeURIComponent(t)&&txt(nw,'#main h1').includes(t)&&nw.history.length===h0+1,'clubalias '+a+' → '+t)}
   const otN=[...new Set(OT.map(m=>m.ot))];for(const n of otN){const c=OT.find(m=>m.ot===n).o;
     await go(nw,'#/zoeken/'+encodeURIComponent(n));ok(!!nw.document.querySelector('#main a[href="#/club/'+encodeURIComponent(c)+'"]'),'zoeken op '+n+' vindt '+c);
     await go(nw,'#/club/'+encodeURIComponent(c));ok(txt(nw,'#main .hero').includes('Eerder ook: ')&&txt(nw,'#main .hero').includes(n),c+': "Eerder ook: '+n+'"');
     await go(nw,'#/tegenstanders');const q=nw.document.querySelector('#main form.filters input[type=search]');if(q){q.value=n;q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);ok(!!nw.document.querySelector('#main a[href="#/club/'+encodeURIComponent(c)+'"]'),'tegenstandersfilter: '+n+' vindt '+c);q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}}
   // een (oude) clubnaam van een club met alleen amateurduels: de tegenstanderslijst (standaard betaald voetbal) toont de club toch, met uitleg
   {const am=[...AL,...otN.map(n=>[n,OT.find(m=>m.ot===n).o])].find(([,t])=>ST.tegenstanders[t]&&!ST.tegenstanders[t].betaald&&ST.tegenstanders[t].amateur);ok(!!am,'data heeft een oude clubnaam van een club met alleen amateurduels');
    if(am){await go(nw,'#/tegenstanders');const q=nw.document.querySelector('#main form.filters input[type=search]');q.value=am[0];q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);
     const r=nw.document.querySelector('#main a[href="#/club/'+encodeURIComponent(am[1])+'"]');ok(!!r&&!!nw.document.getElementById('of-amalt'),'tegenstanders: '+am[0]+' toont '+am[1]+' met de melding amateurduels');
     const tr=r&&r.closest('tr');ok(!!tr&&tr.querySelector('td.n').textContent.trim()===String(ST.tegenstanders[am[1]].amateur.wedstrijden),'tegenstanders: '+am[1]+' toont het aantal amateurduels uit stats.json');
     ok(nw.document.getElementById('of-tp').value==='b','tegenstanders: het standaardfilter blijft betaald voetbal');
     q.value='zzqqxx';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);ok(!nw.document.getElementById('of-amalt')&&!!nw.document.querySelector('#main .empty'),'tegenstanders: onbekende naam geeft geen melding amateurduels');
     q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}}
   // zoeken op een kale clubnaam (bijv. TSV) toont zowel de amateurclub "TSV (Tegelen)" als de club met alleen een oefenduel; de kale clublink blijft bij die club
   {const opp=[...new Set(DD.matches.map(m=>m.o))];const pr=opp.map(n=>[n,Object.keys(ST.tegenstanders).find(k=>k.startsWith(n+' (')&&k!==n)]).find(([n,k])=>k&&!ST.tegenstanders[n]);
    ok(!!pr,'data heeft een clubnaam met alleen oefenduels naast een tegenstander "naam (plaats)"');
    if(pr){await go(nw,'#/zoeken/'+encodeURIComponent(pr[0]));ok(!!nw.document.querySelector('#main a[href="#/club/'+encodeURIComponent(pr[0])+'"]')&&!!nw.document.querySelector('#main a[href="#/club/'+encodeURIComponent(pr[1])+'"]'),'zoeken op '+pr[0]+' toont '+pr[0]+' en '+pr[1]);
     await go(nw,'#/club/'+encodeURIComponent(pr[0]));ok(nw.location.hash==='#/club/'+encodeURIComponent(pr[0])&&txt(nw,'#main h1').includes(pr[0])&&!txt(nw,'#main h1').includes(pr[1]),'clublink '+pr[0]+' blijft bij '+pr[0])}}
   const zonderOt=Object.keys(ST.tegenstanders).find(c=>!OT.some(m=>m.o===c)&&AL.some(([,t])=>t===c));if(zonderOt){await go(nw,'#/club/'+encodeURIComponent(zonderOt));ok(!/Eerder ook/.test(txt(nw,'#main .hero')),zonderOt+': geen "Eerder ook" bij alleen spellingsvarianten')}
   for(const m of OT.filter((m,i,A)=>A.findIndex(x=>x.ot===m.ot)===i)){await go(nw,'#/wedstrijd/'+(m.wid||m.d));const tn=[...nw.document.querySelectorAll('#main .mh .tn')].map(e=>e)
     .find(e=>e.textContent.includes(m.ot));ok(tn&&tn.querySelector('a[href="#/club/'+encodeURIComponent(m.o)+'"]')&&tn.textContent.trim()===m.ot,'duel '+(m.wid||m.d)+': naam van toen '+m.ot+', link naar '+m.o);
     await go(nw,'#/seizoen/'+m.s);const tr=nw.document.querySelector('#main tr[data-href="#/wedstrijd/'+(m.wid||m.d)+'"]');ok(!tr||tr.textContent.includes(m.ot),'seizoenslijst '+m.s+': '+m.ot)}
   for(const [l,w] of [['de','Früher auch: '],['en','Formerly also: ']]){const c=OT[0].o;const L=loadNew('#/club/'+encodeURIComponent(OT[0].ot),l);await sleep(1500);ok(L.w.location.hash==='#/club/'+encodeURIComponent(c)&&txt(L.w,'#main .hero').includes(w),l+': '+w+'bij '+c)}}
  // nacompetitieduels in de gewone lijst van elk seizoen (besluit Dave 30-12-2026): alle P-duels, soort = naam van de nacompetitie, kop = stats.json
  {const kies=async v=>{const e=nw.document.querySelector('#sf-c');if(!e)return false;e.value=v;e.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(15);return true};
   const nb=()=>+((nw.document.querySelector('#sf-res .summary b')||{}).textContent||'').replace(/\D/g,'');
   for(const [sn,NC] of Object.entries(DD.nacompetitie||{})){await go(nw,'#/seizoen/'+sn);const P=DD.matches.filter(m=>m.c==='P'&&(NC.wedstrijden||[]).includes(m.wid||m.d));
     const rows=[...nw.document.querySelectorAll('#sf-res tbody tr')];const zicht=P.filter(m=>rows.some(r=>r.getAttribute('data-href')==='#/wedstrijd/'+(m.wid||m.d)));
     ok(zicht.length===P.length&&zicht.every(m=>rows.find(r=>r.getAttribute('data-href')==='#/wedstrijd/'+(m.wid||m.d)).textContent.includes(NC.naam.replace(/^(.*\D) (\d{4})$/,'$1'))),sn+': alle P-duels van de nacompetitie in de lijst, met de naam als soort');
     ok(!!nw.document.querySelector('#main a[href="#/seizoen/'+sn+'/nacompetitie"]'),sn+': verwijzing naar de eindstand');
     const z=ST.seizoenen[sn]||{};for(const [v,blk] of [['O',z.betaald],['AO',z.amateur]])if(blk&&blk.wedstrijden&&await kies(v))ok(nb()===blk.wedstrijden,sn+': officiële duels in de lijst ('+v+') = stats.json ('+blk.wedstrijden+')');
     await kies('');const pv=[...nw.document.querySelectorAll('#sf-c option')].some(o=>o.value==='P'||o.value==='a:P');ok(pv,sn+': nacompetitie als eigen keuze in het soortfilter')}
   for(const [l,w] of [['de','der Endstand steht unter'],['en','the final table is under']]){const L=loadNew('#/seizoen/1990-1991',l);await sleep(1500);ok(txt(L.w,'#main').includes(w),l+': verwijzing naar de eindstand vertaald');const pl=[...L.w.document.querySelectorAll('#main .res [aria-hidden]')].map(e=>e.textContent);ok(pl.length>0&&pl.every(x=>(l==='de'?/^[SUN]$/:/^[WDL]$/).test(x)),l+': resultaatletters vertaald')}}
  // kolomkoppen van standtabellen en andere afkortingen: vertaald in DE/EN met uitleg (abbr title), NL ongewijzigd
  {const sn=Object.keys(DD.tables||{}).find(k=>(DD.tables[k].rows||[]).length);const ncS=Object.keys(DD.nacompetitie||{}).find(k=>(DD.nacompetitie[k].groepen||[]).some(g=>g.stand));
   const V={nl:['Gs','W','G','V','Ptn'],de:['Sp.','S','U','N','Pkt.'],en:['P','W','D','L','Pts']};
   for(const l of ['nl','de','en']){const W=l==='nl'?nw:loadNew('#/',l).w;if(l!=='nl')await sleep(1500);
     for(const h of ['#/seizoen/'+sn,...(ncS?['#/seizoen/'+ncS+'/nacompetitie']:[])]){await go(W,h);const T=[...W.document.querySelectorAll('#main table.stand')];ok(T.length>0,l+': standtabel op '+h);
       for(const t of T){const ab=[...t.querySelectorAll('thead abbr')];const tx=ab.map(a=>a.textContent.trim());ok(V[l].every(v=>tx.includes(v))&&ab.every(a=>a.title&&a.title.length>2),l+': kolomkoppen '+V[l].join(' ')+' met uitleg op '+h)}}
     await go(W,'#/personen');const ths=[...W.document.querySelectorAll('#pf-res thead abbr')];ok(ths.length>=3&&ths.every(a=>a.title),l+': afkortingen in de spelerslijst met uitleg');
     if(l!=='nl')ok(![...W.document.querySelectorAll('#main th')].some(t=>/^(Gs|Ptn|W-G-V)$/.test(t.textContent.trim())),l+': geen Nederlandse afkorting in de kolomkoppen')}}
  // type R (regionale beker): officieel, eigen soort, nooit KNVB-beker; sitetotaal amateur officieel = stats.json; stand.notitie bij een nacompetitie
  {const RM=DD.matches.filter(m=>m.c==='R');ok(RM.length>0,'data heeft een regionale beker (R)');const hr=m=>'#/wedstrijd/'+(m.wid||m.d);
   const kies=async v=>{const e=nw.document.querySelector('#mf-c');e.value=v;e.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(15)};
   const links=()=>[...nw.document.querySelectorAll('#mf-res tbody tr')].map(t=>t.getAttribute('data-href'));
   await go(nw,'#/wedstrijden');const opts=[...nw.document.querySelectorAll('#mf-c option')];ok(opts.some(o=>o.value==='a:R'&&/Regionale beker/.test(o.textContent)),'soortfilter: Amateurtijd – Regionale beker');
   await kies('a:R');ok(RM.every(m=>links().includes(hr(m)))&&links().length===RM.filter(m=>!m.gestaakt&&!m.geschrapt&&!m.toernooi).length,'filter a:R toont precies de R-duels');
   for(const v of ['B','a:B'])if(opts.some(o=>o.value===v)){await kies(v);ok(!RM.some(m=>links().includes(hr(m))),'filter '+v+' (KNVB-beker) zonder R')}
   await kies('AO');const nAO=+((nw.document.querySelector('#mf-res .summary b')||{}).textContent||'').replace(/\D/g,'');ok(nAO===ST.totalen.amateur.wedstrijden,'amateur officieel op de site ('+nAO+') = stats.json ('+ST.totalen.amateur.wedstrijden+'), met R');
   await go(nw,'#/palmares');ok(!RM.some(m=>nw.document.querySelector('#main a[href="'+hr(m)+'"]')),'KNVB-bekerkaart zonder R');
   for(const [l,w] of [['nl','Limburgse beker (LVB)'],['de','Limburgischer Pokal (LVB)'],['en','Limburg Cup (LVB)']]){const m=RM.find(x=>x.competitie==='Limburgse beker (LVB)');if(!m)continue;
     const W=l==='nl'?nw:loadNew(hr(m),l).w;if(l==='nl')await go(nw,hr(m));else await sleep(1500);ok(txt(W,'#main dl.info').includes(w)&&!/telt niet/.test(txt(W,'#main dl.info')),l+': R-duel heet "'+w+'" en telt mee')}
   for(const [sn,NC] of Object.entries(DD.nacompetitie||{}))for(const g of NC.groepen||[])if(g.stand&&g.stand.notitie){await go(nw,'#/seizoen/'+sn+'/nacompetitie');const t=txt(nw,'#main');ok(t.includes(g.stand.notitie.replace(/\s+/g,' '))&&g.stand.rows.every(r=>t.includes(r[1])),'nacompetitie '+sn+': stand met notitie')}}
  // toelichting (toel) en de vaste regel bij kop (besluit Dave 30-12-2026): zichtbaar, precies één keer, in elke taal; anderen krijgen niets
  {const alle=[...DD.players,...(DD.staff||[])].filter(x=>x.id);const per={};for(const x of alle){const o=per[x.id]=per[x.id]||{id:x.id,speler:false};if(DD.players.includes(x))o.speler=true;if(x.toel)o.toel=x.toel;if(x.kop)o.kop=x.kop}
   const M=Object.values(per).filter(o=>o.toel||o.kop);ok(M.some(o=>o.toel)&&M.some(o=>o.kop),'data heeft toel en kop');
   const R={nl:['Levensdata waarschijnlijk','de speler','de persoon'],de:['Lebensdaten wahrscheinlich','den Spieler','die Person'],en:['Life dates probable','the player','this person']};
   const tel=(t,w)=>t.split(w).length-1;const kies=[...M.filter(o=>o.toel),...M.filter(o=>o.kop&&!o.speler).slice(0,2),...M.filter(o=>o.kop&&o.speler&&!o.toel).slice(0,2)];
   const zonder=Object.values(per).filter(o=>!o.toel&&!o.kop).slice(0,3);
   for(const l of ['nl','de','en']){const W=l==='nl'?nw:loadNew('#/',l).w;if(l!=='nl')await sleep(1500);
     for(const o of (l==='nl'?M:kies)){await go(W,'#/speler/'+o.id);const t=W.document.querySelector('#main').textContent;
       if(o.toel)ok(tel(t,o.toel[l])===1,l+': toel van '+o.id+' precies één keer');
       ok(tel(t,R[l][0])===(o.kop?1:0),l+': regel levensdata bij '+o.id+(o.kop?' precies één keer':' niet'));if(o.kop)ok(t.includes(R[l][0])&&W.document.querySelector('#main .toel').textContent.includes(o.speler?R[l][1]:R[l][2]),l+': '+o.id+' als '+(o.speler?'speler':'persoon'))}
     for(const o of zonder){await go(W,'#/speler/'+o.id);ok(!W.document.querySelector('#main .toel')&&!W.document.querySelector('#main').textContent.includes(R[l][0]),l+': '+o.id+' zonder toel/kop krijgt niets')}}
   ok(rd('site/assets/i18n/de.js').includes('"erelid":')&&rd('site/assets/i18n/en.js').includes('"erelid":'),'functie erelid vertaald')}
  // spelers zonder bekend duel op de spelerslijst (besluit Dave 29-12-2026): streepje, "geen duel bekend", onderaan bij sorteren op aantallen, filters
  {const Z=DD.players.filter(x=>x.zonder_duel&&x.id&&!ST.spelers[x.id]);ok(Z.length>0,'data heeft spelers zonder duel');
   const zsz=id=>Object.entries(ST.seizoenen).map(([sn,z])=>{const q=(z.selectie||[]).find(q=>q.id===id&&q.zonder_duel);if(!q)return null;const dl=q.deel&&(z.delen||[]).find(d=>d.deel===q.deel);return [sn,dl?dl.tijdperk:(z.betaald?'B':'A')]}).filter(Boolean);
   const sel=async(k,v)=>{const e=nw.document.getElementById('pf-'+k);e.value=v;e.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(10)};
   const zoek=async v=>{const q=nw.document.querySelector('#pf input[type=search]');q.value=v;q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10)};
   const rows=()=>[...nw.document.querySelectorAll('#pf-res tbody tr')];const isZ=tr=>Z.some(x=>tr.getAttribute('data-href')==='#/speler/'+x.id);
   await go(nw,'#/personen');for(const x of Z){await zoek(x.n);const tr=rows().find(t=>t.getAttribute('data-href')==='#/speler/'+x.id);const ss=zsz(x.id).map(y=>+y[0].slice(0,4));
     ok(tr&&/geen duel bekend/.test(tr.textContent)&&tr.querySelectorAll('td.n')[0].textContent.trim()==='–'&&tr.querySelectorAll('td.n')[1].textContent.trim()==='–'&&(!ss.length||tr.lastElementChild.textContent.includes(String(Math.min(...ss)))),'spelerslijst: '+x.id+' met streepje, "geen duel bekend" en periode')}
   await zoek('');
   const more=async()=>{const b=nw.document.querySelector('#pf-res [data-more]');if(b){b.click();await sleep(20)}};
   for(const k of ['apps','g']){for(let i=0;i<2;i++){nw.document.querySelector(`#pf-res [data-sort="${k}"]`).click();await sleep(20);await more();const R=rows();const f=R.findIndex(isZ);ok(f>0&&R.slice(f).every(isZ),'sorteren op '+k+' ('+(i?'tweede':'eerste')+' richting): spelers zonder duel onderaan')}}
   for(const [v,t] of [['a','A'],['b','B']]){await sel('tp',v);await more();const R=rows(),opt=[...nw.document.querySelectorAll('#pf-tp option')].find(o=>o.value===v),n=+(txt(nw,'#pf-res .summary').replace(/\D/g,''));
     const verw=Z.filter(x=>zsz(x.id).some(y=>y[1]===t)).map(x=>x.id),zicht=R.filter(isZ).map(tr=>tr.getAttribute('data-href').split('/').pop());
     ok(verw.every(id=>zicht.includes(id))&&zicht.every(id=>verw.includes(id)),'tijdperk '+v+': de juiste spelers zonder duel');ok(opt&&opt.textContent.includes('('+n+')')&&R.length===n,'tijdperk '+v+': aantal in de keuzelijst klopt met de lijst')}
   await sel('tp','');const P1=Z.find(x=>x.pos);if(P1){await sel('pos',P1.pos);await more();ok(rows().some(tr=>tr.getAttribute('data-href')==='#/speler/'+P1.id),'positiefilter neemt '+P1.id+' mee');await sel('pos','')}
   const PE=Z.find(x=>zsz(x.id).length);if(PE){const d=Math.floor(+zsz(PE.id)[0][0].slice(0,4)/10)*10;await sel('dec',String(d));await more();ok(rows().some(tr=>tr.getAttribute('data-href')==='#/speler/'+PE.id),'periodefilter jaren '+d+' neemt '+PE.id+' mee');await sel('dec','')}
   }
  // oude links naar samengevoegde personen sturen door naar het huidige ID (data.json → id_samengevoegd), zonder reden en zonder extra geschiedenisstap
  {const Z=Object.entries(DD.id_samengevoegd||{});ok(Z.length>0,'data heeft samengevoegde ID\'s');const alle=[...DD.players,...(DD.staff||[])];
   for(const [oud,z] of Z){await go(nw,'#/');const h0=nw.history.length;await go(nw,'#/speler/'+oud);const naam=(alle.find(x=>x.id===z.id)||{}).n;
     ok(nw.location.hash==='#/speler/'+z.id&&naam&&txt(nw,'#main h1').includes(naam.replace(/\s+/g,' ').trim())&&!txt(nw,'#main').includes(z.reden)&&nw.history.length===h0+1,'oud ID '+oud+' → '+z.id)}
   const L=loadNew('#/speler/'+Z[0][0],'de');await sleep(1500);ok(L.w.location.hash==='#/speler/'+Z[0][1].id&&!/Nicht gefunden|nicht gefunden/.test(txt(L.w,'#main')),'de: oud ID '+Z[0][0]+' direct geopend → '+Z[0][1].id)}
  // overleden zonder sterfdatum: ovl (110+, besluit Dave 29-12-2026) en dd "" (bron: overleden, datum onbekend): kruisje overal, geen leeftijd
  {const O=[...DD.players,...(DD.staff||[]).filter(x=>x.id)].filter(x=>x.ovl&&x.id);ok(O.length>0,'data heeft personen met ovl');const L0=DD.players.filter(x=>x.dd===''&&x.id);
   for(const x of [...O.slice(0,3),...L0.slice(0,2)])for(const [l,zin] of [['nl','Overleden, datum onbekend'],['de','Gestorben, Datum unbekannt'],['en','Died, date unknown']]){
     const L=l==='nl'?{w:nw}:loadNew('#/speler/'+x.id,l);if(l==='nl')await go(nw,'#/speler/'+x.id);else await sleep(1500);const h=txt(L.w,'#main .hero');
     ok(h.includes(zin)&&/†/.test(txt(L.w,'#main h1')),l+': '+x.id+' "'+zin+'" met kruisje');ok(!/\(\d+ (jaar|Jahre|years)\)/.test(h),l+': '+x.id+' geen leeftijd')}
   for(const x of O.slice(0,3)){await go(nw,'#/zoeken/'+encodeURIComponent(x.n));const li=[...nw.document.querySelectorAll('#main li')].find(e=>e.textContent.includes(x.n));ok(li&&li.querySelector('.cross'),'zoeken: kruisje bij '+x.id)}
   const sz=O.map(x=>[x,Object.entries(ST.seizoenen).find(([,z])=>(z.selectie||[]).some(q=>q.id===x.id))]).find(y=>y[1]);
   if(sz){const [x,[sn,z]]=sz;const q=z.selectie.find(q=>q.id===x.id);await go(nw,'#/seizoen/'+sn+(q.deel?'/'+q.deel.toLowerCase():'')+'/selectie');const c=nw.document.querySelector(`#main a.sq[href="#/speler/${x.id}"]`);ok(!c||/†/.test(c.textContent),'selectiekaart: kruisje bij '+x.id+' ('+sn+')')}
   const W=JSON.parse(rd('site/week.json'));for(const j of (W.jarigen||[]).filter(j=>O.some(x=>x.id===j.id)))ok(j.overleden===true,'week.json: '+j.id+' als overleden')}
  // alle spelers zonder duel in alle seizoenen (ook seizoenen met delen) staan als kaart "volgens een bron" in de selectie
  {const Z=Object.entries(ST.seizoenen).flatMap(([sn,z])=>(z.selectie||[]).filter(r=>r.zonder_duel).map(r=>[sn,r]));ok(Z.length>0,'stats.json heeft spelers zonder duel');const mis=[];
   for(const [sn,r] of Z){await go(nw,'#/seizoen/'+sn+(r.deel?'/'+r.deel.toLowerCase():'')+'/selectie');
     {const c=nw.document.querySelector(`#main a.sq[href="#/speler/${r.id}"]`);if(!(c&&/volgens een bron/.test(c.textContent)&&(!(r.bronnen||[]).length||/Bron:/.test(c.title||''))))mis.push(sn+' '+r.id)}}
   ok(!mis.length,'zonder duel: kaart in de selectie van elk seizoen'+(mis.length?' (mist: '+mis.slice(0,5).join(', ')+')':''));
   const DL=Object.keys(DD.seizoen_delen||{}).filter(sn=>Z.some(x=>x[0]===sn));for(const sn of DL)for(const y of DD.seizoen_delen[sn]){await go(nw,'#/seizoen/'+sn+'/'+y.deel.toLowerCase()+'/selectie');
     const ids=new Set(y.wedstrijden||[]),ms=DD.matches.filter(m=>ids.has(m.wid||m.d)),vvv=!ms.length||ms.some(m=>!m.ploeg);
     const R=Z.filter(x=>x[0]===sn&&(x[1].deel?x[1].deel===y.deel:vvv)&&!(y.selectie||[]).some(q=>(q.i!=null&&DD.players[q.i]&&DD.players[q.i].id===x[1].id)||q.id===x[1].id));
     ok(R.every(([,r])=>nw.document.querySelector(`#main a.sq[href="#/speler/${r.id}"]`))&&Z.filter(x=>x[0]===sn&&!R.includes(x)&&!(y.selectie||[]).some(q=>q.id===x[1].id||(q.i!=null&&DD.players[q.i]&&DD.players[q.i].id===x[1].id))).every(([,r])=>!nw.document.querySelector(`#main a.sq[href="#/speler/${r.id}"]`)),sn+' deel '+y.deel+': spelers zonder duel in de juiste delen')}}
  // andere schrijfwijzen (sw): vinden in archiefzoeken en lijstfilters, nooit tonen
  {const sw=[...DD.players,...(DD.staff||[]).filter(x=>x.id)].filter(x=>x.sw&&x.sw.length&&x.id);ok(sw.length>0,'data heeft andere schrijfwijzen (sw)');
   const fl=async(route,box,w,naam)=>{await go(nw,route);const q=nw.document.querySelector(box+' input[type=search]');if(!q)return null;q.value=w;q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);
     const r=[...nw.document.querySelectorAll(box+'-res tbody tr')].filter(r=>r.textContent.includes(naam));q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5);return r};
   for(const x of sw){const w=x.sw[0];await go(nw,'#/zoeken/'+encodeURIComponent(w));const li=[...nw.document.querySelectorAll('#main li')].filter(l=>l.textContent.includes(x.n));
     ok(li.length>0&&li.every(l=>!l.textContent.includes(w)),'zoeken op schrijfwijze "'+w+'" vindt '+x.n+' en toont de schrijfwijze niet');
     await go(nw,'#/speler/'+x.id);ok(!x.sw.some(v=>txt(nw,'#main .hero').includes(v)),x.id+': schrijfwijze niet op de personenpagina');
     if(DD.players.includes(x)&&ST.spelers[x.id]){const r=await fl('#/personen','#pf',w,x.n);ok(r&&r.length>0&&r.every(t=>!t.textContent.includes(w)),'spelerslijst: filter "'+w+'" vindt '+x.n)}
     if(DD.staff.includes(x)&&['Z','B'].includes(x.f)){const r=await fl('#/personen/bestuur','#bf',w,x.n);ok(r&&r.length>0,'clubmensen: filter "'+w+'" vindt '+x.n)}}}
  // functienamen erevoorzitter, 2e penningmeester, 2e secretaris, commissaris vertaald
  {const I={de:rd('site/assets/i18n/de.js'),en:rd('site/assets/i18n/en.js')};for(const l of ['de','en'])for(const k of ['erevoorzitter','2e penningmeester','2e secretaris','tweede secretaris','commissaris'])ok(I[l].includes('"'+k+'":'),l+': functie "'+k+'" vertaald')}
  // zoeken: ij en y gelijk, in beide richtingen (Bakhuys/Bakhuijs); NRM zelf (sleutels, sorteren) blijft ongewijzigd
  {ok(n.NRM('Bakhuijs')==='bakhuijs'&&n.ZNRM('Bakhuijs')===n.ZNRM('Bakhuys')&&n.ZNRM('Holthuÿsen')===n.ZNRM('Holthuijsen')&&n.ZNRM('Kliphuis')!==n.ZNRM('Kliphuys'),'ZNRM: ij = y (ook ÿ), NRM ongewijzigd, ui ≠ uy');
   const ps=DD.players.filter(p=>p.id&&ST.spelers[p.id]&&/\S{3,}/.test(p.n));const mIj=ps.find(p=>/ij/i.test(p.n.split(' ').pop())),mY=ps.find(p=>/[^i]y/i.test(p.n.split(' ').pop())&&!/ij/i.test(p.n));
   for(const [p,van,naar] of [[mIj,/ij/i,'y'],[mY,/([^i])y/i,'$1ij']])if(p){const w=p.n.split(' ').pop().replace(van,naar);
     await go(nw,'#/zoeken/'+encodeURIComponent(w));ok(txt(nw,'#main').includes(p.n),'zoeken op "'+w+'" vindt '+p.n);
     await go(nw,'#/personen');const q=nw.document.querySelector('#pf input[type=search]');q.value=w;q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);
     ok([...nw.document.querySelectorAll('#pf-res tbody tr')].some(r=>r.textContent.includes(p.n)),'spelerslijst: filter "'+w+'" vindt '+p.n);q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}
   ok(mIj&&mY,'data heeft namen met ij en met y')}
  // Intertoto in de site (D, 28-12-2026): geen type E meer in OFF of het soortfilter, wel het zomertoernooi; geen Europees meer in teksten en kolommen
  {ok(!n.M.some(m=>m.cnt&&m.toernooi==='Zomertoernooi (Intertoto)'),'Intertoto telt niet als officieel (OFF zonder E)');
   await go(nw,'#/wedstrijden');const sel=nw.document.querySelector('select[data-k="c"]');const ov=sel?[...sel.options].map(o=>o.value+'='+o.textContent):[];
   ok(sel&&!ov.some(x=>/^E=|Europ/.test(x))&&ov.some(x=>x.startsWith('t:Zomertoernooi (Intertoto)=')),'soortfilter: geen Europees, wel het zomertoernooi');
   await go(nw,'#/zoeken/intertoto');ok(/Ferencv/.test(txt(nw,'#main')),'zoeken op intertoto vindt het zomertoernooi');
   const fout=[];for(const r of ['#/speler/frans-swinkels','#/speler/mikan-jovanovic','#/speler/rob-baan','#/club/'+encodeURIComponent('Ferencváros'),'#/seizoen/1977-1978','#/seizoen/1960-1961','#/records','#/palmares','#/vvv']){await go(nw,r);const t=txt(nw,'#main');if(/Europe|undefined|NaN/.test(t))fout.push(r+': '+(t.match(/.{0,30}(Europe|undefined|NaN).{0,30}/)||[''])[0])}
   ok(!fout.length,'geen "Europees" of lege waarden op speler-, trainer-, club-, seizoens- en recordpagina\'s: '+fout.join('; '));
   await go(nw,'#/seizoen/1977-1978');const zr=[...nw.document.querySelectorAll('#main table.mt tbody tr')].filter(r=>/Zomertoernooi \(Intertoto\)/.test(r.textContent));
   ok(zr.length===6&&zr.every(r=>r.classList.contains('fr')),'seizoen 1977-1978: 6 duels Zomertoernooi (Intertoto), grijs: '+zr.length);
   for(const [l,w] of [['de','Sommerturnier (Intertoto)'],['en','Summer tournament (Intertoto)']]){const L=loadNew('#/wedstrijd/'+(DD.matches.find(m=>m.toernooi==='Zomertoernooi (Intertoto)').wid||'1961-06-17'),l);await sleep(1500);ok(txt(L.w,'#main').includes(w),l+': zomertoernooi heet "'+w+'"')}
   await go(nw,'#/speler/t-hol');{const t=txt(nw,'#main');ok(/Speelde alleen niet-officiële duels/.test(t)&&/Eerste wedstrijd/.test(t)&&/Carrière per seizoen/.test(t)&&/Zomertoernooi \(Intertoto\)/.test(t),'Twan Hol: profiel toont zijn niet-officiële duels')}
   {const L=loadNew('#/speler/mikan-jovanovic','en');await sleep(1500);const t=txt(L.w,'#main dl.mijl');ok(/ on /.test(t)&&!/ op /.test(t),'en: mijlpalen zonder Nederlands "op": '+t.slice(0,120))}}
  // nacompetitie in de amateurtijd (promotiecompetitie 1923)
  await go(nw,'#/seizoen/1922-1923/nacompetitie');{const t=txt(nw,'#main');ok(/Promotiecompetitie 1923/.test(t)&&/Tweepuntensysteem/.test(t)&&/Amateurtijd: deze duels tellen apart/.test(t),'nacompetitie 1922-1923: stand en uitleg');
   ok(nw.document.querySelectorAll('#sfnc-res tbody tr').length===4&&/telt niet mee/.test(txt(nw,'#sfnc-res')),'nacompetitie 1922-1923: ook het ongeldig verklaarde duel (X)')}
  await go(nw,'#/seizoen/1922-1923');ok([...nw.document.querySelectorAll('#sf-res tbody tr')].some(r=>/1923/.test(r.textContent)&&/Alliance/.test(r.textContent)&&/21 mei/.test(r.textContent)&&/telt niet mee/.test(r.textContent)),'1922-1923: ongeldig duel uit de promotiecompetitie in de lijst, met "telt niet mee" (besluit Dave 30-12-2026)');
  // beelden bij een tegenstander en bij de volgende tegenstander
  {const BJ2=JSON.parse(files['beelden.json']);const want=o=>{const ws=new Set(DD.matches.filter(m=>m.o===o).map(m=>m.d));return BJ2.beelden.filter(b=>b.soort!=='logo'&&(b.koppelingen||[]).some(k=>(k.type==='wedstrijd'&&ws.has(String(k.id).slice(0,10)))||(k.type==='club'&&k.id===o))).length};
   for(const o of ['Ajax','FC Barcelona']){await go(nw,'#/club/'+encodeURIComponent(o));const g=[...nw.document.querySelectorAll('#main .sec')].pop();const n2=g&&/Beeld/.test(g.querySelector('h2').textContent)?g.querySelectorAll('figure').length:0;ok(n2===want(o),'beelden bij '+o+': '+n2+' (verwacht '+want(o)+')')}
   const vo=WK.volgende_wedstrijd&&WK.volgende_wedstrijd.o;if(vo){await go(nw,'#/');const sec=[...nw.document.querySelectorAll('.ux-band h2')].find(h=>/Eerder tegen/.test(h.textContent));ok(want(vo)?!!sec:!sec,'ontdek: beelden van de volgende tegenstander ('+vo+', '+want(vo)+')')}}
  // wedstrijden: zoeken op toernooi en soort per tijdperk
  await go(nw,'#/wedstrijden');{const sel=nw.document.querySelector('#mf-c');const vals=[...sel.options].map(o=>o.value);ok(vals.includes('t:Zilveren Bal')&&vals.includes('t:LVB-wisselschild')&&vals.includes('a:C')&&vals.includes('a:V'),'soortfilter: toernooien en amateursoorten');{const am=DD.matches.filter(m=>m.tp==='A'&&m.c==='V'&&!m.toernooi).length;const o=[...sel.options].find(x=>x.value==='a:V');ok(o&&o.textContent.includes('('+am+')')&&!/toernooi/i.test(o.textContent),'amateur-oefenduel zonder toernooien: '+(o&&o.textContent))}
   sel.value='t:Zilveren Bal';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(10);{const zb=DD.matches.filter(m=>m.toernooi==='Zilveren Bal').length;ok(nw.document.querySelectorAll('#mf-res tbody tr').length===zb,'filter Zilveren Bal: '+zb+' duels')}
   // Zilveren Bal (regionaal, 1924) is een apart toernooi (besluit Dave 31-12-2026): niet in het filter "Zilveren Bal", niet op de erelijst
   {const reg=DD.matches.filter(m=>m.toernooi&&m.toernooi!=='Zilveren Bal'&&m.toernooi.startsWith('Zilveren Bal'));ok(reg.length>0,'data heeft duels van een aparte Zilveren Bal');
    const res=nw.document.querySelector('#mf-res');ok(reg.every(m=>!res.querySelector('a[href="#/wedstrijd/'+(m.wid||m.d)+'"]')),'filter Zilveren Bal telt de regionale duels niet mee');
    ok(!(ST.erelijst||[]).some(e=>/Zilveren Bal/.test(e.prijs||'')&&reg.some(m=>m.s===e.seizoen)),'erelijst: geen Zilveren Bal in het seizoen van de regionale duels');
    const o=[...sel.options].find(x=>x.value==='t:'+reg[0].toernooi);ok(!!o&&/^Amateurtijd – toernooi /.test(o.textContent),'soortfilter: regionale Zilveren Bal als eigen amateurtoernooi')}
   sel.value='a:C';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(10);ok(nw.document.querySelectorAll('#mf-res tbody tr').length===Math.min(300,DD.matches.filter(m=>m.tp==='A'&&m.c==='C').length),'filter amateurcompetitie');
   sel.value='';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));const q=nw.document.querySelector('#mf input[type=search]');for(const [s,n2] of [['LVB wisselbeker',DD.matches.filter(m=>m.toernooi==='LVB-wisselschild').length],['zilveren bal',DD.matches.filter(m=>(m.toernooi||'').startsWith('Zilveren Bal')).length]]){q.value=s;q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);ok(nw.document.querySelectorAll('#mf-res tbody tr').length===n2,'zoeken "'+s+'": '+nw.document.querySelectorAll('#mf-res tbody tr').length)}
   q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}
  // BUILD in index.html moet mee veranderen met assets/ (anders houden browsers een oude versie)
  {const {execSync}=require('child_process');try{const last=s=>execSync('git -C "'+ROOT+'" log -1 --format=%ct -- '+s).toString().trim();const a=+last('site/assets'),i=+execSync('git -C "'+ROOT+'" log -1 --format=%ct -G"var BUILD" -- site/index.html').toString().trim();const dirty=execSync('git -C "'+ROOT+'" status --porcelain site/assets').toString().trim();const bdirty=/var BUILD/.test(execSync('git -C "'+ROOT+'" diff site/index.html').toString());ok((!dirty||bdirty)&&(a<=i||bdirty),'BUILD in site/index.html verhogen na wijziging in assets/')}catch(e){}}
  // seizoensoverzicht: VVV-logo per seizoen, rood-wit bij FC VVV
  await go(nw,'#/seizoenen');{const r=[...nw.document.querySelectorAll('#main tbody tr')];const r77=r.find(x=>/1976-1977/.test(x.textContent));ok(r77&&r77.classList.contains('k-rw')&&r77.querySelector('img.badge'),'1976-1977: rood-wit en logo');const r03=r.find(x=>/2003-2004/.test(x.textContent));ok(r03&&r03.classList.contains('k-gz'),'2003-2004 geel-zwart');
   const lg=r.find(x=>/1983-1984/.test(x.textContent)).querySelector('img.badge');ok(lg&&lg.src.endsWith(ST.logo_per_seizoen['1983-1984']['VVV-Venlo']),'logo 1983-1984 uit logo_per_seizoen')}
  await go(nw,'#/seizoen/1976-1977');ok(nw.document.querySelector('section.hero.rw'),'seizoenspagina 1976-1977 in rood');
  // clubkleuren per periode en degradatiecompetitie 1914
  await go(nw,'#/seizoenen');{const r=[...nw.document.querySelectorAll('#main tbody tr')];const kl=s=>(r.find(x=>new RegExp(s).test(x.textContent))||{classList:{contains:()=>false}}).classList;const RW=new Set((DD.clubkleuren||[]).filter(x=>/rood/.test(x.tekst)&&/wit/.test(x.tekst)&&!x.deel).flatMap(x=>x.seizoenen));/* periodes met deel (1954-55) gelden per deel; de rij volgt de periode zonder deel */
   ok([...RW].every(s=>kl(s).contains('k-rw')),'rood-wit volgens clubkleuren');ok(kl('1966-1967').contains('k-gz')&&kl('1982-1983').contains('k-gz'),'1966-67 en 1982-83 niet rood')}
  await go(nw,'#/seizoen/1913-1914');ok([...nw.document.querySelectorAll('.tabs a')].some(a=>/Degradatiecompetitie/.test(a.textContent)),'1913-1914: tab Degradatiecompetitie');
  await go(nw,'#/seizoen/1913-1914/nacompetitie');{const t=txt(nw,'#main');ok(/Degradatiecompetitie 1914/.test(t)&&!/Promotiecompetitie/.test(t)&&nw.document.querySelectorAll('#sfnc-res tbody tr').length===4,'1913-1914: degradatiecompetitie met 4 duels van VVV')}
  await go(nw,'#/seizoen/1922-1923');ok([...nw.document.querySelectorAll('.tabs a')].some(a=>/Promotiecompetitie/.test(a.textContent)),'1922-1923: tab Promotiecompetitie');
  // bestuur: zoeken en filteren zoals bij spelers en trainers
  await go(nw,'#/personen/bestuur');{const q=nw.document.querySelector('#bf input[type=search]');ok(q&&nw.document.querySelector('#bf-dec'),'bestuur: zoekveld en periodefilter');const nB=DD.staff.filter(x=>x.f==='Z'||x.f==='B').length;ok(nw.document.querySelectorAll('#bf-res tbody tr').length===nB,'bestuur: alle '+nB);
   q.value='van aken';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(10);ok(/Huub van Aken/.test(txt(nw,'#bf-res'))&&nw.document.querySelectorAll('#bf-res tbody tr').length<5,'bestuur: zoeken op naam')}
  // meerdere functies per persoon (staff[].rollen) en de tijdlijn Loopbaan bij VVV
  {const vA=DD.staff.find(x=>x.n==='Huub van Aken');const D2=JSON.parse(files['data.json']);const h2=D2.staff.find(x=>x.id===vA.id);
   h2.rollen=[{rol:'Secretaris',f:'B',s:['1974-1975','1975-1976']},{rol:'Voorzitter',f:'Z',s:['1976-1977','1977-1978','1978-1979']}];
   const keep=files['data.json'];files['data.json']=JSON.stringify(D2);const R=loadNew('#/');await sleep(1500);files['data.json']=keep;
   await go(R.w,'#/personen/bestuur');const rij=[...R.w.document.querySelectorAll('#bf-res tbody tr')].filter(r=>/Huub van Aken/.test(r.textContent));
   ok(rij.length===1&&/Secretaris/.test(rij[0].textContent)&&/Voorzitter/.test(rij[0].textContent),'rollen: één rij met alle functies');
   const sel=R.w.document.querySelector('#bf-rol');ok(sel&&[...sel.options].some(o=>o.value==='Secretaris'),'rollen: functiefilter kent Secretaris');
   await go(R.w,'#/speler/'+vA.id);const lb=txt(R.w,'.tijdpad');ok(/1974-1975 t\/m 1975-1976 Secretaris ?1976-1977 t\/m 1978-1979 Voorzitter/.test(lb),'rollen: tijdpad op persoonspagina: '+lb);
   ok(!R.errs.length,'rollen: geen scriptfouten '+R.errs.join(';'))}
  await go(nw,'#/speler/'+DD.staff.find(x=>x.n==='Huub van Aken').id);ok(/1974-1975 t\/m 1980-1981 Bestuur en management/.test(txt(nw,'.tijdpad')),'tijdpad zonder rollen');
  // levensloop (data.json → staff/players[].levensloop) en positie op teamfoto's
  {const jd=[...DD.staff,...DD.players].find(x=>x.levensloop&&x.levensloop.length);
   if(jd){await go(nw,'#/speler/'+jd.id);const L=nw.document.querySelectorAll('.tijdpad.ll li');ok(L.length===jd.levensloop.length,'levensloop: alle '+jd.levensloop.length+' gebeurtenissen');
    ok(/Bron/.test(txt(nw,'.tijdpad.ll'))&&(!jd.levensloop.some(e=>e.een_bron)||nw.document.querySelector('.tijdpad.ll .eenbron')),'levensloop: bronnen en één bron zichtbaar')}
   const BBj=JSON.parse(files['beelden.json']);const bk=BBj.beelden.find(b=>(b.koppelingen||[]).some(k=>k.type==='persoon'&&k.positie));
   if(bk){const kk=bk.koppelingen.find(k=>k.type==='persoon'&&k.positie);await go(nw,'#/speler/'+kk.id);ok(txt(nw,'#main').includes('Op de foto: '+kk.positie),'positie op teamfoto bij '+kk.id)}}
  // verhaal met veel bronnen: voetnoten en een dichtgeklapte, gegroepeerde bronnenlijst
  {const VJ=JSON.parse(files['verhalen.json']||rd('site/verhalen/verhalen.json'));const vl=(VJ.verhalen||VJ).find(v=>(v.bronnen||[]).some(b=>/^\[\d+\]/.test(b)));
   if(vl){await go(nw,'#/verhaal/'+vl.id);const d=nw.document.querySelector('details.vbron');ok(d&&!d.open,'verhaal: bronnen dichtgeklapt');
    ok(!/\[\d+\]/.test(txt(nw,'#main').replace(txt(nw,'details.vbron'),'')),'verhaal: geen losse [n] in de tekst');
    const s=nw.document.querySelector('[data-vb]');ok(s,'verhaal: voetnoot');if(s){s.click();ok(d.open,'verhaal: voetnoot opent de bronnen')}}}
  // luisterverhaal: speler boven de tekst met een knop per hoofdstuk; het geluidsbestand bestaat
  {const VJ=JSON.parse(files['verhalen.json']);const va=(VJ.verhalen||VJ).find(v=>v.audio&&v.audio.bestand);
   if(va){await go(nw,'#/verhaal/'+va.id);const au=nw.document.querySelector('.vh-tekst .vluister audio');ok(au&&au.getAttribute('src')===va.audio.bestand,'luisterverhaal: speler bij '+va.id);
    ok(nw.document.querySelectorAll('.vluister [data-vt]').length===(va.audio.hoofdstukken||[]).length,'luisterverhaal: knop per hoofdstuk');
    ok(/^https?:/.test(va.audio.bestand)||fs.existsSync(path.join(ROOT,'site',va.audio.bestand)),'luisterverhaal: bestand '+va.audio.bestand+' bestaat')}}
  // beelden uit een seizoen op datum (eigen datum of die van de wedstrijd), zonder datum achteraan
  {await go(nw,'#/seizoen/1975-1976');const S=[...nw.document.querySelectorAll('#main section')].find(s=>/Beelden uit dit seizoen/.test(s.textContent));
   const BBj=JSON.parse(files['beelden.json']);const bd=b=>{const d=String(b.datum||'');if(/^\d{4}/.test(d))return d;const w=(b.koppelingen||[]).find(k=>k.type==='wedstrijd'&&/^\d{4}-\d{2}-\d{2}/.test(k.id));return w?w.id:''};
   const L=BBj.beelden.filter(b=>(b.koppelingen||[]).some(k=>k.type==='seizoen'&&k.id==='1975-1976')).map(bd).filter(Boolean);
   ok(S&&L.length>1,'seizoensbeelden 1975-1976 aanwezig');
   if(S){const ds=[...S.querySelectorAll('figcaption')].map(f=>f.textContent);ok(ds.length>1,'seizoensbeelden: bijschriften')}}
  // records
  await go(nw,'#/records');const R=ST.ranglijsten.alle;const rt=txt(nw,'#main');
  ok(rt.includes(R.topscorers[0].naam)&&rt.includes(String(R.topscorers[0].goals)),'records: topscorer '+R.topscorers[0].naam+' '+R.topscorers[0].goals);
  ok(rt.includes(R.meeste_minuten[0].minuten.toLocaleString('nl-NL')),'records: meeste minuten '+R.meeste_minuten[0].minuten);
  ok(rt.includes(R.reeksen.zonder_nederlaag.wedstrijden+''),'records: reeks zonder nederlaag');
  ok(/Oudste debutanten/.test(rt)&&/Jongste doelpuntenmakers/.test(rt),'records: lijsten uit stats.json → records (verzoek 13)');
  await go(nw,'#/records/eredivisie');ok(txt(nw,'#main').includes(ST.ranglijsten.Eredivisie.topscorers[0].naam),'records Eredivisie uit ranglijsten');
  // seizoen
  await go(nw,'#/seizoen/1958-1959');const z=ST.seizoenen['1958-1959'];const kN=[...nw.document.querySelectorAll('.hero .kpi b')].map(b=>b.textContent);
  ok(kN[0]===String(z.betaald.wedstrijden)&&kN[1]===`${z.betaald.W}-${z.betaald.G}-${z.betaald.V}`&&kN[2]===`${z.betaald.voor}-${z.betaald.tegen}`,'seizoen 1958-1959: kerncijfers uit stats.json: '+kN);
  // speler
  await go(nw,'#/speler/frans-swinkels');const fs_=ST.spelers['frans-swinkels'].betaald;ok(txt(nw,'.hero .kpis').includes(fs_.minuten.toLocaleString('nl-NL'))&&txt(nw,'.hero .kpis').includes(String(fs_.wedstrijden)),'Frans Swinkels: duels en minuten uit stats.json');
  ok(/Debuut/.test(txt(nw,'#main'))&&/22 jaar en 314 dagen/.test(txt(nw,'#main')),'debuut met leeftijd (verzoek 13)');
  ok(/Eerste bekerduel/.test(txt(nw,'#main'))&&!/Eerste Europese duel/.test(txt(nw,'#main')),'eerste_per_type (Intertoto telt niet mee, besluit Dave 28-12-2026)');
  {const p=Object.entries(ST.spelers).find(([k,v])=>v.betaald&&v.betaald.debuut&&v.betaald.debuut.rol==='invaller'&&v.betaald.debuut.erin&&v.betaald.debuut.erin!=='?');
   if(p){await go(nw,'#/speler/'+p[0]);ok(new RegExp("als invaller \\("+p[1].betaald.debuut.erin.replace('+','\\+')+"'\\)").test(txt(nw,'#main')),'debuut als invaller met minuut: '+p[0])}}
  // tegenstander
  await go(nw,'#/club/Ajax');const aj=ST.tegenstanders.Ajax.betaald;ok(txt(nw,'.hero').includes(String(aj.wedstrijden))&&txt(nw,'.hero').includes(`${aj.W}-${aj.G}-${aj.V}`),'Ajax uit stats.json → tegenstanders');
  // trainer
  await go(nw,'#/speler/rob-baan');const rb=ST.trainers.find(t=>t.id==='rob-baan');ok(txt(nw,'#main').includes(`${rb.W}-${rb.G}-${rb.V}`)&&txt(nw,'#main').includes(String(rb.wedstrijden)),'Rob Baan uit stats.json → trainers');
  // wedstrijd: minuten uit minuten_per_wedstrijd
  {const wid=Object.keys(ST.minuten_per_wedstrijd).pop();await go(nw,'#/wedstrijd/'+wid);const mn=ST.minuten_per_wedstrijd[wid];const lu=n.MID()[wid].lu;
   const st=lu.map((l,i)=>[l,mn[i]]).filter(x=>x[0][1]);const td=[...nw.document.querySelectorAll('table.lu')][0].querySelectorAll('tbody tr td.n');
   ok(st.every((x,i)=>td[i].textContent===(x[1]==null?'':x[1]+"'")),'opstelling '+wid+': minuten uit stats.json')}

  console.log('4. Verzoeken 11-15 en prijzenkast');
  // 12 stadion
  {const [wid,x]=Object.entries(ST.stadion_per_wedstrijd).find(([w,x])=>x.naam&&x.afgeleid);await go(nw,'#/wedstrijd/'+wid);const inf=txt(nw,'dl.info');ok(inf.includes(x.naam)&&/vermoedelijk/.test(inf),'#12 stadion bij '+wid+': '+inf.slice(0,120));
   ok(nw.document.querySelector('dl.info a[href="#/stadion/'+x.st+'"]'),'#12 link naar stadionpagina');
   await go(nw,'#/stadion/'+x.st);const sp=txt(nw,'#main');const s=ST.stadions[x.st];ok(sp.includes(s.naam)&&(!s.betaald||sp.includes(`${s.betaald.W}-${s.betaald.G}-${s.betaald.V}`))&&(!(s.namen||[]).length||sp.includes(s.namen[0].naam)),'#12 stadionpagina '+x.st)}
  {const wid=Object.keys(ST.stadion_per_wedstrijd);const zonder=n.M.find(m=>!ST.stadion_per_wedstrijd[m.wid]&&!m.plaats);if(zonder){await go(nw,'#/wedstrijd/'+zonder.wid);ok(!/Stadion/.test(txt(nw,'dl.info')),'geen stadionregel als het onbekend is')}}
  // 14 tijdlijn
  await go(nw,'#/vvv/tijdlijn');ok(nw.document.querySelectorAll('#tl li').length===ST.tijdlijn.length,'#14 tijdlijn: alle '+ST.tijdlijn.length+' momenten');
  {const sel=nw.document.querySelector('#tlf-tp');sel.value='A';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(10);const li=[...nw.document.querySelectorAll('#tl li')];ok(li.length===ST.tijdlijn.filter(x=>x.tijdperk==='A').length&&li.every(l=>l.dataset.tp==='A'),'#14 filter tijdperk A: '+li.length)}
  ok(/Bron:/.test(txt(nw,'#tl')),'#14 bronnen zichtbaar in de tijdlijn');
  await go(nw,'#/personen/amateur-prof');ok(nw.document.querySelectorAll('#main tbody tr').length===ST.amateur_en_betaald.length,'#14 van amateur naar prof: '+ST.amateur_en_betaald.length);
  {const ab=ST.amateur_en_betaald[0];await go(nw,'#/speler/'+ab.id);const tb=nw.document.querySelector('table.split');ok(tb&&new RegExp('Totaal\\s*'+ab.totaal.wedstrijden).test(norm(tb.textContent)),'#14 '+ab.id+': amateur, betaald en totaal')}
  // 15 logo per seizoen
  await go(nw,'#/wedstrijd/1992-10-28');ok([...nw.document.querySelectorAll('.mh img.badge')].some(i=>i.src.endsWith(ST.logo_per_seizoen['1992-1993'].Ajax)),'#15 Ajax 1992-93: logo uit logo_per_seizoen');
  await go(nw,'#/wedstrijd/1989-05-13');ok([...nw.document.querySelectorAll('.mh img.badge')].some(i=>i.src.endsWith(ST.logo_per_seizoen['1988-1989'].Ajax)),'#15 Ajax 1988-89');
  await go(nw,'#/club/Ajax');ok(/logos\/ajax\.svg/.test(nw.document.querySelector('h1 img.badge').src),'clubpagina Ajax: huidig logo');
  await go(nw,'#/club/RBC%20Roosendaal');ok((nw.document.querySelector('h1 img.badge')||{}).src?.includes('rbc-roosendaal.png'),'RBC Roosendaal met logo');
  await go(nw,'#/seizoen/1976-1977');ok(nw.document.querySelectorAll('table.stand img.badge').length>=10,'stand 1976-1977 toont clublogo\'s');
  // prijzenkast
  await go(nw,'#/palmares');const pm=txt(nw,'#main');const A=ST.erelijst.filter(e=>e.tijdperk==='A');
  ok(/Amateurtijd/.test(pm)&&A.every(e=>pm.includes(e.prijs)),'prijzenkast: amateurprijzen ('+A.length+')');ok(/Weg naar de beker/.test(pm),'prijzenkast: weg naar de beker');
  ok(nw.document.querySelectorAll('.am-prijzen tbody tr').length===A.filter(e=>!/^Zilveren Bal/.test(e.prijs)).length,'prijzenkast: tabel amateurtijd zonder de Zilveren Bal');ok(/Zilveren Bal/.test(txt(nw,'.palm .band:nth-of-type(2)'))||/Zilveren Bal/.test([...nw.document.querySelectorAll('.palm .band')][1].textContent),'Zilveren Bal bij de hoofdprijzen');

  console.log('5. Steekproeven');
  await go(nw,'#/wedstrijd/1976-08-07');const bar=nw.document.querySelector('.mk.mp');ok(bar&&/gemist/.test(bar.textContent),'tijdbalk Barcelona: gemiste strafschop');
  ok(nw.document.querySelectorAll('.gal figure').length>=1,'wedstrijd Barcelona toont gekoppelde beelden');
  await go(nw,'#/seizoen/2026-2027');ok(/Tussenstand na speelronde/.test(txt(nw,'#main')),'tussenstand 2026-2027');ok(nw.document.querySelector('table.stand tr.me'),'VVV gemarkeerd in stand');
  await go(nw,'#/seizoen/2026-2027/selectie');ok(nw.document.querySelectorAll('.sq-nr').length>0,'rugnummers op selectiekaarten');
  await go(nw,'#/seizoen/1976-1977');const firstP=()=>txt(nw,'#spl tbody tr td');const p0=firstP();
  nw.document.querySelector('[data-ssort="g"]').click();const tg=ST.seizoenen['1976-1977'].topscorers[0].naam;ok(firstP()===tg,'sorteren op goals: '+firstP()+' (verwacht '+tg+')');
  nw.document.querySelector('[data-ssort="n"]').click();ok(/^A/.test(firstP()),'sorteren op naam: '+firstP());
  nw.document.querySelector('[data-ssort="a"]').click();ok(firstP()===p0,'terug op duels: '+firstP());
  await go(nw,'#/wedstrijd/2023-06-03');ok(/strafschoppen 2-0/.test(txt(nw,'.mh'))&&/VVV verliest na strafschoppen/.test(txt(nw,'.mh')),'Almere 2023: strafschoppen');
  ok(nw.document.querySelectorAll('ol.tl.pen .pk').length===8,'Almere 2023: verloop serie met 8 nemers');
  await go(nw,'#/seizoen/1954-1955');ok(nw.document.querySelectorAll('.deelkeuze a').length===3&&/na de fusie/.test(txt(nw,'.deelkeuze a[aria-current]')),'1954-1955: drie delen, standaard KNVB na de fusie');
  const knvbN=nw.document.querySelectorAll('#sf-res tbody tr').length;
  await go(nw,'#/seizoen/1954-1955/nbvb');const nb=nw.document.querySelectorAll('#sf-res tbody tr').length;ok(nb===12&&knvbN===29,'wedstrijden NBVB 12 / KNVB 29 (incl. oefenduel PSV 25-5-1955): '+nb+' / '+knvbN);
  await go(nw,'#/seizoen/1954-1955/knvb-najaar');ok(/2-0-7/.test(txt(nw,'.hero .kpis'))&&/12e/.test(txt(nw,'.hero .kpis'))&&/Coy Koopal/.test(txt(nw,'.hero .kpis'))&&/Stand bij het afbreken/.test(txt(nw,'#main')),'KNVB najaar: kerncijfers uit de stand: '+txt(nw,'.hero .kpis'));
  await go(nw,'#/seizoen/1954-1955/nbvb/selectie');ok(nw.document.querySelectorAll('.sq').length===20,'NBVB-selectie 20 spelers');
  await go(nw,'#/seizoen/1976-1977');ok(/Tweepuntensysteem/.test(txt(nw,'#main')),'1976-1977: tweepuntensysteem');
  await go(nw,'#/seizoen/1995-1996');ok(!/Tweepuntensysteem/.test(txt(nw,'#main')),'1995-1996: geen tweepuntensysteem');
  await go(nw,'#/seizoen/1922-1923');ok(/Amateurtijd · 2e klasse Zuid B/.test(txt(nw,'.hero'))&&/Eindstand 2e klasse Zuid B/.test(txt(nw,'#main')),'1922-1923: amateurstand');
  await go(nw,'#/speler/gijs-nass');{const tb=nw.document.querySelector('table.split');const S=ST.spelers['gijs-nass'];ok(tb&&new RegExp('Betaald voetbal\\s*'+S.betaald.wedstrijden).test(norm(tb.textContent))&&new RegExp('Totaal\\s*'+S.totaal.wedstrijden).test(norm(tb.textContent)),'Gijs Nass: betaald, amateur en totaal uit stats.json');
   ok(nw.document.querySelector('tr.am')&&/amateur/.test(txt(nw,'tr.am')),'carrière per seizoen toont amateurseizoenen gemarkeerd')}
  await go(nw,'#/vvv');ok(txt(nw,'#main').includes(ST.totalen.topscorer.naam)&&/De naam van de club/.test(txt(nw,'#main'))&&/Duels per niveau/.test(txt(nw,'#main')),'clubfeiten uit totalen en niveaus');
  await go(nw,'#/vvv/oprichting');const OPR=DD.oprichting;ok(/7 feb 1903/.test(txt(nw,'#main'))&&nw.document.querySelectorAll('.verhaal article').length===OPR.verhaal.length,'oprichting');
  // video's en audio
  const BJ=JSON.parse(files['beelden.json']).beelden;
  const vLink=BJ.find(b=>b.soort==='video'&&b.url&&!b.bestand&&(b.koppelingen||[]).some(k=>k.type==='wedstrijd'));
  if(vLink){const wk=vLink.koppelingen.find(k=>k.type==='wedstrijd');await go(nw,'#/wedstrijd/'+wk.id);const a=nw.document.querySelector('a.vgo[href="'+vLink.url+'"]');ok(a&&a.target==='_blank','video-link opent nieuw tabblad ('+vLink.id+')')}
  await go(nw,'#/beeldbank');const tiles=[...nw.document.querySelectorAll('.gal.bank [data-beeld]')];tiles[0].click();ok(/1 \//.test(txt(nw,'#viewer .vteller')),'vergroting met teller');{const dl=nw.document.querySelector('#viewer');dl.close?dl.close():dl.removeAttribute('open');}
  const BU=BJ.find(b=>b.bron_url&&!['video','audio'].includes(b.soort)&&/Gemeentearchief/.test(b.bron||''));
  if(BU){n.openViewer(BU.id);const vb=nw.document.querySelector('#viewerbody');const a=vb.querySelector('a.orig');ok(/Gemeentearchief Venlo/.test(vb.textContent)&&a&&a.getAttribute('href')===BU.bron_url,'#2 bron + Bekijk origineel bij de bron ('+BU.id+')')}
  // tags uit het beheerscherm: filter en zoeken in de beeldbank
  {const eerste=Object.values(n.BMAP).find(b=>!b.status);eerste.tags=['testtag-xyz'];delete eerste._m;await go(nw,'#/beeldbank');
   ok(/Alle tags/.test(txt(nw,'#main')),'beeldbank: filter Tag als er tags zijn');n.openViewer(eerste.id);ok(/testtag-xyz/.test(nw.document.querySelector('#viewerbody').textContent),'viewer toont tags');delete eerste.tags;delete eerste._m}
  // nacompetitie (verzoek #4): per seizoen tab, per groep stand + uitslagen, VVV-duels gekoppeld
  {const NCD=JSON.parse(files['data.json']).nacompetitie||{};let goed=0;const bad=[];
   for(const [sn,nc] of Object.entries(NCD)){await go(nw,'#/seizoen/'+sn+'/nacompetitie');const main=nw.document.querySelector('#main');
     const tabOk=[...main.querySelectorAll('nav.tabs a')].some(a=>/^(Nacompetitie|Promotiecompetitie|Degradatiecompetitie)$/.test(a.textContent)&&a.getAttribute('aria-current')==='page');
     const ids=nc.groepen.flatMap(g=>g.wedstrijden||[]);const linked=new Set([...main.querySelectorAll('table.ncuit a')].map(a=>a.getAttribute('href').replace('#/wedstrijd/','')));
     const nst=main.querySelectorAll('table.stand').length,want=nc.groepen.filter(g=>g.stand&&!g.finale).length;
     if(tabOk&&ids.every(i=>linked.has(i))&&nst===want&&main.querySelectorAll('table.ncuit').length===nc.groepen.length)goed++;else bad.push(sn+` tab:${tabOk} gekoppeld:${[...linked].length}/${ids.length} standen:${nst}/${want}`)}
   ok(!bad.length&&goed===Object.keys(NCD).length,'nacompetitie: '+goed+' seizoenen met stand, uitslagen en gekoppelde VVV-duels '+bad.join('; '));
   await go(nw,'#/seizoen/1990-1991');const cm=txt(nw,'#main');ok(/Competitie/.test(cm)&&/de eindstand staat onder Nacompetitie/.test(cm)&&nw.document.querySelector('#main a[href="#/seizoen/1990-1991/nacompetitie"]')&&nw.document.querySelector('#sf-res a[href="#/wedstrijd/1991-06-09"]'),'competitietab met nacompetitieduels in de lijst en verwijzing naar de eindstand');
   await go(nw,'#/seizoen/1990-1991/nacompetitie');ok(/Finale/.test(txt(nw,'#main'))&&/Tweepuntensysteem/.test(txt(nw,'#main')),'1990-91: finale en tweepuntennoot');
   await go(nw,'#/seizoen/1988-1989/nacompetitie');ok(!/Nacompetitie/.test([...nw.document.querySelectorAll('nav.tabs a')].map(a=>a.textContent).join()),'seizoen zonder nacompetitie: geen tab')}
  // bronnen per wedstrijd (bronnenlijst / broncontrole)
  {const DM=JSON.parse(files['data.json']).matches;await go(nw,'#/wedstrijd/1976-08-07');const pn=nw.document.querySelector('.panel.bronnen');
   ok(pn&&/Uitslag: 4 bronnen/.test(pn.textContent)&&/Verschillen tussen bronnen/.test(pn.textContent)&&/site: 20\.000/.test(pn.textContent),'wedstrijd 1976-08-07: bronnen, telling en verschillen');
   const kb=pn&&pn.querySelector('button[data-beeld="b1014"]');ok(!!kb,'krantenknipsel als bron opent het beeld');if(kb){kb.click();ok(/b1014|knipsel/i.test(nw.document.querySelector('#viewerbody').innerHTML),'viewer opent knipsel')}
   await go(nw,'#/wedstrijd/2026-12-04');ok(!/Nog alleen uit het clubarchief/.test(txt(nw,'#main'))&&/Transfermarkt/.test(txt(nw,'#main')),'recent duel: uitslag uit Transfermarkt, niet uit het clubarchief');
   const nv=DM.filter(m=>(m.broncontrole||{}).verschillen>0).length;await go(nw,'#/wedstrijden');const sel=[...nw.document.querySelectorAll('select')].find(x=>[...x.options].some(o=>o.value==='v'&&/verschillen/.test(o.textContent)));
   ok(!!sel,'wedstrijdlijst: filter Bronnen');if(sel){sel.value='v';sel.dispatchEvent(new nw.Event('change',{bubbles:true}));await new Promise(r=>setTimeout(r,50));ok(new RegExp('^'+nv.toLocaleString('nl-NL').replace('.','\\.')+' ').test(norm(txt(nw,'#main .summary'))),'filter verschillen: '+nv+' duels ('+norm(txt(nw,'#main .summary'))+')')}}
  // huidige selectie: tussentijds vertrokken spelers (in squads.s via opstelling, niet op de officiële lijst) onder Vertrokken
  {const cur=DD.squads.cur;const off=new Set(DD.squad.p.map(q=>q.i));const weg=DD.squads.s[cur].filter(x=>!off.has(x.i)).map(x=>DD.players[x.i].n);
   await go(nw,'#/seizoen/'+cur+'/selectie');const sec=[...nw.document.querySelectorAll('#main h3')].find(h=>/Vertrokken/.test(h.textContent));const nxt=sec&&sec.nextElementSibling;
   ok(!weg.length||(sec&&weg.every(n=>nxt.textContent.includes(n))),'vertrokken spelers huidige selectie: '+weg.join(', '))}
  // verzoeken 3, 5, 7, 8, 9, 10
  {const SS=ST,BBJ=JSON.parse(files['beelden.json']).beelden;
   for(const ta of SS.trainers_amateur){await go(nw,'#/speler/'+ta.id);const t=txt(nw,'#main');ok(/Trainer in de amateurtijd/.test(t)&&t.includes(String(ta.wedstrijden))&&t.includes(`${ta.W}-${ta.G}-${ta.V}`),'#3 amateurtrainer '+ta.naam+' ('+ta.wedstrijden+')')}
   const ni=BBJ.find(b=>b.insluitbaar===false);if(ni){n.openViewer(ni.id);const vb=nw.document.querySelector('#viewerbody');ok(!vb.querySelector('iframe')&&/Bekijk op YouTube/.test(vb.textContent),'#8 niet-insluitbaar: knop Bekijk op YouTube')}
   const yt=BBJ.find(b=>b.afspeel_url&&/start=/.test(b.afspeel_url))||BBJ.find(b=>b.afspeel_url);n.openViewer(yt.id);const ifr=nw.document.querySelector('#viewerbody iframe');ok(ifr&&ifr.getAttribute('src')===yt.afspeel_url,'#5 speler gebruikt afspeel_url');
   await go(nw,'#/vvv/oprichting');const op=txt(nw,'#main');ok(/Gedrukte bronnen/.test(op)&&/Jubileumboek 75 jaar/.test(op)&&/eerste elftal in de NVB-competitie/i.test(op)&&op.includes('Fr. Paes'),'#7 boeken en eerste NVB-elftal');
   const mb=DD.matches.find(m=>(m.bronnenlijst||[]).some(b=>b.beoordeling));await go(nw,'#/wedstrijd/'+mb.d);ok(/Uitgezochte verschillen/.test(txt(nw,'#main'))&&nw.document.querySelector('.bcbeoordeeld s'),'#9 beoordeelde verschillen doorgestreept ('+mb.d+')');
   await go(nw,'#/seizoen/1982-1983');const c=txt(nw,'#main');ok(/VVV won de derde periode/.test(c)&&/staan onder Extra competitie/.test(c)&&!nw.document.querySelector('#main a[href="#/wedstrijd/1983-01-29"]'),'#10 periodetitel en verwijzing, duels niet dubbel');
   await go(nw,'#/seizoen/1982-1983/extra');const x=txt(nw,'#main');ok(/Telt niet mee/.test(x)&&/Veendam/.test(x)&&nw.document.querySelector('#main a[href="#/wedstrijd/1983-05-03"]')&&nw.document.querySelectorAll('#main table.ncuit tbody tr').length===DD.extra_competitie['1982-1983'].programma.length,'#10 tab extra competitie')}
  // doelpuntenmakers zonder minuten (vervangt de letterlijke tekst raw)
  {const m=DD.matches.find(x=>(x.doelpuntenmakers||[]).length&&!(x.ev||[]).length);if(m){await go(nw,'#/wedstrijd/'+(m.wid||m.d));const t=txt(nw,'#main');const x=m.doelpuntenmakers[0];ok(t.includes(x.i!=null?DD.players[x.i].n:x.p)&&/Minuten en tussenstanden onbekend/.test(t),'doelpuntenmakers op wedstrijdpagina '+m.d)}}
  // data.json met een onbekende (nieuwere) fmt: melding, geen kapotte pagina en geen herlaadlus
  {const org=files['data.json'];files['data.json']=JSON.stringify({...DD,fmt:99});
   const X=loadNew('#/','nl',w=>{w.sessionStorage.setItem('fmt-herlaad','99')});
   await sleep(800);files['data.json']=org;
   ok(/nieuwe versie van de site/.test(X.w.document.querySelector('#main').textContent),'onbekende fmt geeft een melding (na één herlaadpoging)');X.w.close()}
  ok(DD.fmt===4&&!DD.matches.some(m=>'raw' in m||m.c==='E'),'data.json fmt 4 zonder raw en zonder type E');
  // posities uit pos_fix.txt ook voor amateur- en selectiespelers (verzoek B 29-12-2026)
  {const pj=DD.players.find(p=>p.id==='joosten'),pc=DD.players.find(p=>p.id==='carlier');ok(pj&&pj.pos==='M'&&pc&&pc.pos==='A','pos voor amateurspelers zonder betaald duel (Joosten M, Carlier A)');
   await go(nw,'#/speler/joosten');ok(/Middenvelder/i.test(txt(nw,'#main')),'spelerspagina Joosten toont de positie');
   await go(nw,'#/seizoen/1948-1949/selectie');ok(/Joosten/.test(txt(nw,'#main')),'selectie 1948-1949 toont Joosten')}
  // strafschoppenserie bij amateurduels (Zilveren Bal 1948, 1952), in drie talen (chat C 29-12-2026)
  {const sp=DD.matches.find(m=>m.d==='1948-08-22'),he=DD.matches.find(m=>m.d==='1952-08-17');ok(sp&&JSON.stringify(sp.pen)==='[1,2]'&&he&&JSON.stringify(he.pen)==='[0,3]','amateurduels: pen [VVV, tegenstander] uit de brondata');
   for(const [taal,re] of [['nl',/\(strafschoppen 1-2\)/],['de',/\(Elfmeterschießen 1-2\)/],['en',/\(penalties 1-2\)/]]){const L=loadNew('#/wedstrijd/1948-08-22',taal);await sleep(900);ok(re.test(txt(L.w,'#main')),taal+': wedstrijdpagina 1948-08-22 toont de serie');L.w.close()}
   await go(nw,'#/seizoen/1948-1949');ok(/n\.s\. 1-2/.test(txt(nw,'#main')),'seizoenslijst 1948-1949 toont n.s. 1-2')}
  // bijnamen (besluit Dave 29-12-2026): veld bijn, bronnen in pbron
  {const by=Object.fromEntries([...DD.players,...DD.staff].map(p=>[p.id,p]));ok(JSON.stringify(by['s-heger'].bijn)==='["Mondje"]'&&by['s-heger'].pbron.includes('Mooi Limburg 21-8-1937')&&JSON.stringify(by['leen-deckers'].bijn)==='["Leon"]'&&JSON.stringify(by['jozef-theuws'].bijn)==='["Juupke"]'&&JSON.stringify(by['piet-gubbels'].bijn)==='["Pierre"]','bijnamen in data.json');
   ok([...DD.players,...DD.staff].every(p=>!p.bijn||(p.bijn.length&&new Set(p.bijn).size===p.bijn.length&&p.bijn.every(b=>b!==p.n&&b!==p.n.split(' ')[0])&&p.pbron&&new Set(p.pbron).size===p.pbron.length)),'bijnamen: niet de weergavenaam of voornaam, geen dubbele, bronnen zonder dubbele namen')}
  // geen links naar de oude historiesite
  const OUDE=new RegExp(['historie','vvv-venlo','nl'].join('\\.'));
  for(const r of routes){await go(nw,r);ok(!OUDE.test(nw.document.body.innerHTML),'link naar de oude historiesite op '+r)}
  // zonder publiek (coronamaatregelen): tekst in plaats van 0, op de wedstrijdpagina en in de seizoenslijst
  {const zm=DD.matches.find(x=>x.zonder_publiek);if(zm){await go(nw,'#/wedstrijd/'+(zm.wid||zm.d));ok(/Toeschouwers\s*zonder publiek \(coronamaatregelen\)/.test(txt(nw,'dl.info')),'zonder publiek op wedstrijdpagina '+zm.d);
   await go(nw,'#/seizoen/'+(zm.s||((y,mo)=>mo>=7?y+'-'+(y+1):(y-1)+'-'+y)(+zm.d.slice(0,4),+zm.d.slice(5,7))));const zp=nw.document.querySelector('#main table.mt span.zp[title]');ok(zp&&zp.textContent==='zonder publiek'&&/coronamaatregelen/.test(zp.title),'zonder publiek in seizoenslijst '+zm.d)}}
  // trainers en staf: sorteren met de kolomkoppen (duels aflopend, dan oplopend; naam A-Z)
  {await go(nw,'#/personen/staf');const doc=nw.document;const col=(i)=>[...doc.querySelectorAll('#tf-res tbody tr')].map(tr=>tr.children[i].textContent.trim());
   const num=a=>a.filter(x=>x!=='').map(x=>+x.replace(/\D/g,''));const desc=a=>a.every((x,i)=>!i||a[i-1]>=x),asc=a=>a.every((x,i)=>!i||a[i-1]<=x);
   ok(doc.querySelector('#tf-res th[aria-sort="descending"] [data-gsort="tf"][data-sk="van"]'),'trainers: standaard op periode, nieuwste eerst');
   doc.querySelector('[data-gsort="tf"][data-sk="apps"]').click();await sleep(5);const d1=num(col(3));ok(d1.length>10&&desc(d1)&&doc.querySelector('#tf-res th[aria-sort="descending"] [data-gsort="tf"][data-sk="apps"]'),'trainers: sorteren op duels aflopend');
   doc.querySelector('[data-gsort="tf"][data-sk="apps"]').click();await sleep(5);const d2=col(3);const i0=d2.findIndex(x=>x!=='');ok(asc(num(d2))&&i0>=0,'trainers: sorteren op duels oplopend');
   doc.querySelector('[data-gsort="tf"][data-sk="n"]').click();await sleep(5);const nm=col(0).map(x=>x.replace(/\s*amateur$/,''));{const bad=nm.findIndex((x,i)=>i&&nm[i-1].localeCompare(x)>0);ok(bad<0,'trainers: sorteren op naam A-Z'+(bad>0?': '+nm[bad-1]+' / '+nm[bad]:''))}}
  // gedeelde sorteerbare tabellen (besluit Dave 21-12-2026: overal dezelfde sortering): per tabelsoort één kolom twee keer klikken;
  // bekende waarden in volgorde, onbekend (leeg, 'zonder publiek') altijd onderaan
  {const MONS=['jan','feb','mrt','apr','mei','jun','jul','aug','sep','okt','nov','dec'];
   const val=(td,tr,soort)=>{const t=norm(td.textContent);if(soort==='datum'){const h=(tr.getAttribute('data-href')||'').match(/(\d{4}-\d\d-\d\d)/);return h?h[1]:null}
     if(soort==='num'){if(!t||/zonder publiek|onbekend|^–$/.test(t))return null;const m=t.replace(/\./g,'').match(/-?\d+/);return m?+m[0]:null}
     if(soort==='periode'){const m=t.match(/\d{4}/);return m?+m[0]:null}return t||null};
   const cmp=(a,b)=>typeof a==='number'?a-b:a.localeCompare(b,'nl');
   const sortCheck=async(route,sel,soort,naam)=>{await go(nw,route);let doc=nw.document;for(const q of doc.querySelectorAll('#main input[type=search][data-f]'))if(q.value){q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}let btn=doc.querySelector(sel);if(!btn){ok(false,'sorteren '+naam+': knop '+sel+' ontbreekt op '+route);return}
     const id=btn.dataset.gsort,k=btn.dataset.sk;const lees=()=>{const b=doc.querySelector(`[data-gsort="${id}"][data-sk="${k}"]`);const th=b.closest('th');const i=[...th.parentNode.children].indexOf(th);
       return [...doc.querySelectorAll('#st-'+id+' tbody tr')].map(tr=>val(tr.children[i],tr,soort))};
     for(const ronde of [1,2]){doc.querySelector(`[data-gsort="${id}"][data-sk="${k}"]`).click();await sleep(5);const v=lees();const kn=v.filter(x=>x!=null);const eerste=v.findIndex(x=>x==null);
       const b=doc.querySelector(`[data-gsort="${id}"][data-sk="${k}"]`);const dir=b.closest('th').getAttribute('aria-sort');const sgn=dir==='descending'?-1:1;
       const fout=kn.findIndex((x,j)=>j&&cmp(kn[j-1],x)*sgn>0);
       ok(kn.length>1&&fout<0&&(eerste<0||v.slice(eerste).every(x=>x==null))&&dir!=='none'&&doc.activeElement===b,`sorteren ${naam} (${dir}): `+(fout>0?kn[fout-1]+' / '+kn[fout]:kn.length+' waarden'))}};
   await sortCheck('#/wedstrijden','#main [data-gsort][data-sk="a"]','num','wedstrijdlijst op publiek');
   await sortCheck('#/wedstrijden','#main [data-gsort][data-sk="d"]','datum','wedstrijdlijst op datum');
   await sortCheck('#/personen/bestuur','[data-gsort="bf"][data-sk="n"]','txt','bestuur op naam');
   await sortCheck('#/personen/bestuur','[data-gsort="bf"][data-sk="p"]','periode','bestuur op periode');
   await sortCheck('#/personen/amateur-prof','[data-gsort="ap"][data-sk="ag"]','num','amateur-prof op amateurgoals');
   await sortCheck('#/tegenstanders','[data-gsort][data-sk="n"]','num','tegenstanders op duels');
   await sortCheck('#/speler/frans-swinkels','[data-gsort="pvt"][data-sk="n"]','num','speler per tegenstander op duels');
   await sortCheck('#/speler/'+(ST.seizoenen['1976-1977'].topscorers[0].id),'[data-gsort="pgm"][data-sk="g"]','num','speler wedstrijden op goals');
   await sortCheck('#/vvv/stadions','[data-gsort="sta"][data-sk="b"]','num','stadions op duels');
   await sortCheck('#/vvv/stadions','[data-gsort="sta"][data-sk="pl"]','txt','stadions op plaats');
   // doelsaldo sorteert op stats.json → doelsaldo (de site toont voor-tegen en rekent zelf niets)
   const dsCheck=async(route,id,ds,naam)=>{await go(nw,route);for(const q of nw.document.querySelectorAll('#main input[type=search][data-f]'))if(q.value){q.value='';q.dispatchEvent(new nw.Event('input',{bubbles:true}));await sleep(5)}
     for(const ronde of [1,2]){const b=nw.document.querySelector(`[data-gsort="${id}"][data-sk="ds"]`);if(!b){ok(false,naam+': knop doelsaldo ontbreekt');return}b.click();await sleep(5);
       const dir=nw.document.querySelector(`[data-gsort="${id}"][data-sk="ds"]`).closest('th').getAttribute('aria-sort');const sgn=dir==='descending'?-1:1;
       const v=[...nw.document.querySelectorAll('#st-'+id+' tbody tr')].map(tr=>ds(decodeURIComponent((tr.getAttribute('data-href')||'').split('/').pop())));const kn=v.filter(x=>x!=null);const e=v.findIndex(x=>x==null);
       const f=kn.findIndex((x,j)=>j&&(kn[j-1]-x)*sgn>0);ok(kn.length>5&&f<0&&(e<0||v.slice(e).every(x=>x==null)),`sorteren ${naam} op doelsaldo (${dir})`+(f>0?': '+kn[f-1]+' / '+kn[f]:''))}};
   await dsCheck('#/personen/staf','tf',id=>{const t=(ST.trainers||[]).find(x=>x.id===id);return t&&t.doelsaldo!=null?t.doelsaldo:null},'trainers');
   await dsCheck('#/tegenstanders','of',c=>{const b=((ST.tegenstanders||{})[c]||{}).betaald;return b&&b.doelsaldo!=null?b.doelsaldo:null},'tegenstanders');
   // zonder publiek staat onderaan bij sorteren op publiek
   {await go(nw,'#/seizoen/2020-2021');const b=nw.document.querySelector('#main [data-gsort][data-sk="a"]');if(b){b.click();await sleep(5);const tr=[...nw.document.querySelectorAll('#main table.mt tbody tr')];const zi=tr.findIndex(x=>x.querySelector('span.zp'));ok(zi>0&&tr.slice(zi).every(x=>!/\d/.test(x.lastElementChild.textContent)),'zonder publiek onderaan bij sorteren op publiek')}else ok(false,'seizoen 2020-2021: sorteerknop publiek')}}
  // gestaakte duels (besluit Dave 22-12-2026): soort uit c_orig met het oormerk "gestaakt", link naar het overgespeelde duel
  {const G=DD.matches.filter(x=>x.gestaakt);ok(G.length>=4,'gestaakte duels in data.json: '+G.length);
   for(const g of G){const wid=g.wid||g.d;await go(nw,'#/wedstrijd/'+wid);const inf=txt(nw,'dl.info');
     ok(/Soort\s*\S.*· gestaakt/.test(inf)&&!/Niet meegeteld/i.test(inf)&&/gestaakt/.test(txt(nw,'.rl.k')),'gestaakt '+wid+': soort en oormerk');
     if(g.overgespeeld)ok(nw.document.querySelector(`dl.info a[href="#/wedstrijd/${g.overgespeeld}"]`)&&(g.restant?/restant gespeeld op/:/overgespeeld op/).test(inf),'gestaakt '+wid+': link naar '+g.overgespeeld);
     const sn=g.s||((y,mo)=>mo>=7?y+'-'+(y+1):(y-1)+'-'+y)(+g.d.slice(0,4),+g.d.slice(5,7));await go(nw,'#/seizoen/'+sn);
     const tr=nw.document.querySelector(`#main tr[data-href="#/wedstrijd/${wid}"]`);ok(tr&&/gestaakt/.test(tr.textContent)&&!/telt niet mee/.test(tr.textContent.replace(/gestaakt; telt niet mee/,'')),'gestaakt '+wid+' in seizoenslijst')}
   // geen W/G/V-bolletje bij gestaakte duels (besluit Dave 22-12-2026: geen eindstand)
   for(const g of G){const sn=g.s||((y,mo)=>mo>=7?y+'-'+(y+1):(y-1)+'-'+y)(+g.d.slice(0,4),+g.d.slice(5,7));await go(nw,'#/seizoen/'+sn);const tr=nw.document.querySelector(`#main tr[data-href="#/wedstrijd/${g.wid||g.d}"]`);ok(tr&&!tr.querySelector('.res'),'gestaakt '+(g.wid||g.d)+': geen bolletje')}
   // spelers zonder duel (alleen via een bron bij de selectie): nette pagina met seizoen en bron, kaart in de selectie
   {const zd=DD.players.filter(x=>x.zonder_duel),metDeel=zd.filter(x=>Object.values(ST.seizoenen).some(z=>(z.selectie||[]).some(q=>q.id===x.id&&q.deel)));ZDLIJST=[...new Set([...zd.slice(0,2),...metDeel])]}
   for(const zp of ZDLIJST){await go(nw,'#/speler/'+zp.id);const m=txt(nw,'#main');
     ok(/Speler/.test(m)&&/geen officieel duel bekend/.test(m)&&/Bron:/.test(m)&&!N.errs.length,'zonder duel: pagina '+zp.id);
     const sl=nw.document.querySelector('#main .sub a[href^="#/seizoen/"]');const zr=Object.entries(ST.seizoenen).map(([k,z])=>[k,(z.selectie||[]).find(q=>q.id===zp.id&&q.zonder_duel)]).find(x=>x[1]);
     if(zr&&sl)ok(sl.getAttribute('href')==='#/seizoen/'+zr[0]+(zr[1].deel?'/'+zr[1].deel.toLowerCase():'')+'/selectie','zonder duel: link naar de selectie'+(zr[1].deel?' van deel '+zr[1].deel:'')+' '+zp.id);
     if(sl){await go(nw,sl.getAttribute('href'));const c=nw.document.querySelector(`#main a.sq[href="#/speler/${zp.id}"]`);ok(c&&/volgens een bron/.test(c.textContent)&&/Bron:/.test(c.title||''),'zonder duel: selectiekaart '+zp.id)}else ok(false,'zonder duel: link naar selectie '+zp.id)}
   await go(nw,'#/wedstrijden');for(const se of nw.document.querySelectorAll('#main select[data-f]'))if(se.value&&se.dataset.k!=='c'){se.value='';se.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(5)}{const os=[...nw.document.querySelectorAll('#main select option')].map(o=>o.value+'='+o.textContent);ok(os.some(o=>/gestaakt/.test(o)),'filter: soort gestaakt: '+os.filter(o=>/^[A-Z]/.test(o)).join(', '))}}
  // VVV-pagina: logo's door de jaren (clublogos.json → VVV-Venlo) en clubkleuren (data.json → clubkleuren), alleen vastgelegde periodes
  {await go(nw,'#/vvv');const doc=nw.document;const LV=(JSON.parse(files['clublogos.json'])['VVV-Venlo']||{});const fc=[...doc.querySelectorAll('#main .logohist figcaption')].map(x=>x.textContent);
   ok(fc.length>=3&&(LV.periodes||[]).length>=2&&LV.periodes.every(x=>fc.some(t=>t.includes(x.van)&&t.includes(x.tot)))&&fc.filter(t=>/huidig logo/.test(t)).length===1,'VVV-pagina: logo-blok met '+(LV.periodes||[]).length+' periodes en één huidig logo: '+fc.join(' | '));
   const K=DD.clubkleuren||[];const kt=[...doc.querySelectorAll('#main .kleurtegel')];
   ok(kt.length===K.length&&K.every((x,i)=>kt[i].textContent.includes(x.tekst)&&kt[i].textContent.includes(x.van))&&kt.every(t=>t.querySelector('.kstaal span')),'VVV-pagina: clubkleuren ('+K.length+' periodes) met kleurstaal');
   const SZ=Object.keys(ST.seizoenen||{});const open=SZ.filter(sn=>!K.some(x=>(x.seizoenen||[]).includes(sn)));
   ok(/Andere periodes nog niet vastgelegd/.test(txt(nw,'#main'))===(open.length>0),'VVV-pagina: regel "andere periodes" alleen bij seizoenen zonder kleur ('+open.length+')');
   await go(nw,'#/seizoenen');const lg=[...doc.querySelectorAll('#main p')].map(x=>x.textContent).find(t=>/Kleur van het shirt/.test(t))||'';
   ok(K.every(x=>lg.includes(x.tekst))&&/nog niet vastgelegd/.test(lg)===(open.length>0)&&!/geel-zwart of nog niet vastgelegd/.test(lg),'seizoensoverzicht: legenda volgt clubkleuren: '+lg.slice(0,140))}
  // clubkleuren per seizoensdeel (veld deel, 22-12-2026): eigen kleur per deel, stalen in het overzicht, legenda en tegels op #/vvv
  {const KD=(DD.clubkleuren||[]).filter(x=>x.deel);if(KD.length){const sn=KD[0].van;
   await go(nw,'#/seizoenen');const row=nw.document.querySelector(`#main tr[data-href="#/seizoen/${sn}"]`);const km=row&&row.querySelector('.kmulti');
   const tek=[...new Set((DD.clubkleuren||[]).filter(x=>(x.seizoenen||[]).includes(sn)).map(x=>x.tekst))];
   ok(km&&km.querySelectorAll('span').length===(DD.clubkleuren||[]).filter(x=>(x.seizoenen||[]).includes(sn)).length&&tek.every(t=>km.title.includes(t)),'seizoensoverzicht '+sn+': stalen per deel met tooltip');
   const lg=[...nw.document.querySelectorAll('#main p')].map(x=>x.textContent).find(t=>/Kleur van het shirt/.test(t))||'';
   ok(KD.every(x=>new RegExp(x.tekst+' \\(1954-55').test(lg)),'legenda: deelkleuren als eigen kleur: '+lg.slice(0,200));
   for(const x of KD){const dk=(DD.seizoen_delen[sn]||[]).find(y=>y.deel===x.deel);await go(nw,'#/seizoen/'+sn+'/'+x.deel.toLowerCase());const h=nw.document.querySelector('section.hero');
     ok(h&&h.classList.contains('kband')&&(h.querySelector('.rwnoot')||{}).textContent.includes(x.tekst)&&(!dk||!dk.ploeg||h.querySelector('.rwnoot').textContent.includes(dk.ploeg)),'deelpagina '+x.deel+': kleur '+x.tekst)}
   await go(nw,'#/vvv');const tg=[...nw.document.querySelectorAll('#main .kleurtegel')].map(t=>t.textContent);const vans=tg.map(t=>(t.match(/\d{4}-\d{4}/)||[''])[0]);
   ok(KD.every(x=>tg.some(t=>t.includes(x.tekst)&&t.includes('('+x.deel+')')))&&vans.every((v,i)=>!i||vans[i-1]<=v),'#/vvv: deeltegels met ploeg, chronologisch')}}
  // deelpagina's 1954-55: de duels komen uit seizoen_delen[].wedstrijden (los van de ploegnaam), de ploeg staat erbij zoals in de data
  for(const y of (DD.seizoen_delen||{})['1954-1955']||[]){await go(nw,'#/seizoen/1954-1955/'+y.deel.toLowerCase());
    const got=[...nw.document.querySelectorAll('#main tr[data-href^="#/wedstrijd/"]')].map(t=>t.getAttribute('data-href').split('/').pop()).sort();
    const exp=DD.matches.filter(m=>(y.wedstrijden||[]).includes(m.wid)).map(m=>m.wid).sort();
    ok(got.length>0&&got.join()===exp.join()&&txt(nw,'#main').includes(y.ploeg),'deel '+y.deel+': '+got.length+' duels uit wedstrijden, ploeg '+y.ploeg)}
  // teruggetrokken (besluit Dave 22-12-2026): label bij de soort en klein in de lijst; telt als nederlaag (bolletje blijft)
  for(const t of DD.matches.filter(x=>x.teruggetrokken)){const wid=t.wid||t.d;await go(nw,'#/wedstrijd/'+wid);ok(/Soort\s*\S.*· VVV trok zich terug/.test(txt(nw,'dl.info')),'teruggetrokken '+wid+': label bij de soort');
    const sn=t.s||((y,mo)=>mo>=7?y+'-'+(y+1):(y-1)+'-'+y)(+t.d.slice(0,4),+t.d.slice(5,7));await go(nw,'#/seizoen/'+sn);const tr=nw.document.querySelector(`#main tr[data-href="#/wedstrijd/${wid}"]`);
    ok(tr&&/teruggetrokken/.test(tr.textContent)&&(t.gf==null||t.gf>=t.ga||tr.querySelector('.res.V')),'teruggetrokken '+wid+': tag en verliesbolletje in de lijst')}
  // soortfilter en vrij zoeken: teruggetrokken als eigen keuze, maar ook gewoon onder de eigen soort (telt mee)
  {const TT=DD.matches.filter(x=>x.teruggetrokken);if(TT.length){await go(nw,'#/wedstrijden');const doc=nw.document;
    const zet=async(k,v)=>{const el=doc.querySelector(`#main [data-f][data-k="${k}"]`);el.value=v;el.dispatchEvent(new nw.Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));await sleep(5)};
    for(const se of doc.querySelectorAll('#main select[data-f]'))if(se.value){se.value='';se.dispatchEvent(new nw.Event('change',{bubbles:true}));await sleep(5)}
    const q0=doc.querySelector('#main input[type=search][data-f]');if(q0&&q0.value)await zet('q','');
    const rows=()=>[...doc.querySelectorAll('#main table.mt tbody tr')].map(t=>t.getAttribute('data-href').split('/').pop()).sort();
    const am=TT.filter(x=>x.tp==='A'||x.d<'1954-08-01').map(x=>x.wid||x.d).sort();
    ok([...doc.querySelectorAll('#main select[data-k="c"] option')].some(o=>o.value==='a:TT'),'soortfilter: optie teruggetrokken (amateurtijd)');
    await zet('c','a:TT');ok(rows().join()===am.join(),'soortfilter teruggetrokken: '+rows().length+' duels');
    const b=TT.find(x=>x.c==='B');if(b){await zet('c','a:B');ok(rows().includes(b.wid||b.d),'teruggetrokken bekerduel blijft onder KNVB-beker')}
    await zet('c','');await zet('q','teruggetrokken');const r2=rows();ok(TT.every(x=>r2.includes(x.wid||x.d)),'vrij zoeken op teruggetrokken: '+r2.length);await zet('q','')}}
  // terugverwijzing van het overgespeelde duel (of restant) naar het gestaakte duel
  for(const g of DD.matches.filter(x=>x.gestaakt&&x.overgespeeld)){await go(nw,'#/wedstrijd/'+g.overgespeeld);const inf=txt(nw,'dl.info');
    ok(nw.document.querySelector(`dl.info a[href="#/wedstrijd/${g.wid||g.d}"]`)&&(g.restant?/restant van het gestaakte duel/:/overspeling van het gestaakte duel/).test(inf),'terugverwijzing '+g.overgespeeld+' → '+(g.wid||g.d))}
  // tussenstand en eindplaats volgens een bron (tables[s].tussenstand / .eindplaats; stats.json → seizoenen[s].plek.bron)
  {const TS2=Object.entries(DD.tables||{}).filter(([,t])=>t.tussenstand);for(const [sn,t] of TS2){await go(nw,'#/seizoen/'+sn);const h=[...nw.document.querySelectorAll('#main h2')].map(x=>x.textContent).join(' | ');
     const MN=['jan','feb','mrt','apr','mei','jun','jul','aug','sep','okt','nov','dec'];const dt=(+t.tussenstand.slice(8,10))+' '+MN[+t.tussenstand.slice(5,7)-1]+' '+t.tussenstand.slice(0,4);
     ok(h.includes('Tussenstand van '+dt)&&!/Eindstand/.test(h),sn+': kop tussenstand ('+dt+')');
     if(t.eindplaats)ok(new RegExp('Eindplaats VVV: '+t.eindplaats.plaats+'e'+(t.eindplaats.clubs?' van '+t.eindplaats.clubs:'')).test(txt(nw,'#main .eindplaats'))&&txt(nw,'#main .eindplaats').includes(t.eindplaats.bron),sn+': eindplaats met bron')}
   const gewoon=Object.keys(DD.tables||{}).find(sn=>!DD.tables[sn].tussenstand&&!DD.tables[sn].eindplaats&&sn<'2020');if(gewoon){await go(nw,'#/seizoen/'+gewoon);ok([...nw.document.querySelectorAll('#main h2')].some(x=>/^Eindstand/.test(x.textContent))&&!nw.document.querySelector('#main .eindplaats'),gewoon+': gewoon Eindstand')}
   const PB=Object.entries(ST.seizoenen||{}).filter(([,z])=>z.plek&&z.plek.bron);if(PB.length){await go(nw,'#/seizoenen');const [sn,z]=PB[0];const b=nw.document.querySelector(`#main tr[data-href="#/seizoen/${sn}"] b[title]`);ok(b&&b.title.includes(z.plek.bron)&&b.textContent===String(z.plek.plaats),'seizoensoverzicht '+sn+': plek met bron in tooltip')}}
  // bijdragen (besluit Dave 23-12-2026): zonder instellingen alleen uitleg + mailadres; met instellingen het formulier met alle velden
  {const doc=nw.document;const echt={...n.BIJ};ok(echt.url==='https://bijdragen.goodoldvenlo.nl'&&/^0x[0-9A-Za-z_-]+$/.test(echt.sitekey),'bijdragen: instelplek ingevuld (Worker en Turnstile site key)');
   Object.assign(n.BIJ,{url:'',sitekey:''});{const o=doc.getElementById('turnstile-js');if(o)o.remove()}await go(nw,'#/bijdragen');const t=txt(nw,'#main');
   ok(/Wat we zoeken/.test(t)&&/Niets komt zonder controle/.test(t)&&doc.querySelector('#main a[href="mailto:Info@Good-Old.nl"]'),'bijdragen: uitleg en mailadres');
   ok(!doc.querySelector('#bijform')&&!doc.getElementById('turnstile-js'),'bijdragen: zonder instellingen geen formulier en geen Turnstile');
   ok(doc.querySelector('.moremenu a[href="#/contact"]').textContent==='Contact en bijdragen'&&doc.querySelector('footer a[href="#/contact"]')&&/Contact en bijdragen/.test(txt(nw,'footer')),'contact: link in Meer-menu en voettekst');
   {const mn=[...doc.querySelectorAll('.mainnav a')];ok(mn[mn.length-1].textContent==='Contact'&&mn[mn.length-1].getAttribute('href')==='#/contact','contact: laatste item in het hoofdmenu');
    ok(/^Contact en bijdragen/.test(txt(nw,'#main h1'))&&doc.querySelector('#main .bij-contact a[href="mailto:Info@Good-Old.nl"]')&&doc.querySelector('.mainnav a[href="#/contact"]').getAttribute('aria-current')==='page','#/bijdragen: titel, contactblok bovenaan, menu-item actief');
    await go(nw,'#/contact');ok(/^Contact en bijdragen/.test(txt(nw,'#main h1'))&&doc.querySelector('.mainnav a[href="#/contact"]').getAttribute('aria-current')==='page'&&doc.querySelector('.moremenu a[href="#/contact"]').getAttribute('aria-current')==='page','#/contact: zelfde pagina, menu-item actief')}
   await go(nw,'#/beeldbank');ok(doc.querySelector('#main .bij-oproep a[href="#/contact"]'),'beeldbank: oproep naar bijdragen');
   await go(nw,'#/');ok(doc.querySelector('#main a[href="#/contact"]'),'ontdek: oproep naar bijdragen');ok(!doc.getElementById('turnstile-js'),'Turnstile niet op andere pagina\'s');
   Object.assign(n.BIJ,{url:'https://worker.test/',sitekey:'1x00000000000000000000AA'});await go(nw,'#/bijdragen');const f=doc.querySelector('#bijform');
   ok(f&&['naam','email','bericht','wedstrijd','seizoen','persoon','website','toestemming'].every(k=>f.querySelector(`[name="${k}"]`))&&f.querySelector('input[type=file][name=bestanden][multiple]'),'bijdragen: alle velden aanwezig');
   ok(f&&f.querySelector('[name=toestemming]').value==='ja'&&f.textContent.includes('Ik geef toestemming dit materiaal met naamsvermelding op de site te gebruiken; ik heb de rechten of weet van wie ze zijn'),'bijdragen: toestemming met de vaste tekst');
   ok(f&&f.querySelector('.bij-hp [name=website]').tabIndex===-1&&/20 bestanden, 2 GB per bestand en 5 GB samen/.test(f.textContent),'bijdragen: honeypot en limieten');
   const sc=doc.getElementById('turnstile-js');ok(sc&&/challenges\.cloudflare\.com\/turnstile/.test(sc.src)&&doc.querySelector('#bij-ts'),'bijdragen: Turnstile geladen met instellingen');
   ok(!/Bronnen\.|Oefenduels staan bij|Transfermarkt/.test(txt(nw,'footer'))&&nw.document.querySelector('footer #gen'),'voettekst zonder de lange uitleg over bronnen en telregels (wens Dave 23-12-2026)');
   ok(/Contact: Info@Good-Old\.nl/.test(txt(nw,'footer'))&&/Contact/.test(txt(nw,'#main')),'bijdragen: Info@Good-Old.nl als contactadres (pagina en voettekst)');
   if(f){const fe=nw.fetch;n.BIJ_MAX.pauze=1;const fs=f.querySelector('[name=bestanden]');
     const vul=(files)=>{f.querySelector('[name=naam]').value='Test';f.querySelector('[name=email]').value='test@example.nl';f.querySelector('[name=bericht]').value='Foto';f.querySelector('[name=toestemming]').checked=true;Object.defineProperty(fs,'files',{value:files,configurable:true})};
     const stuur=async(ms=30)=>{f.dispatchEvent(new nw.Event('submit',{bubbles:true,cancelable:true}));await sleep(ms)};
     const mel=()=>txt(nw,'#bij-melding');const J=o=>({ok:!o||o.ok!==false,status:o&&o.ok===false?400:200,json:()=>Promise.resolve(o)});
     // nagebootste Worker: deelgrootte 4 bytes
     const W=(opt={})=>{const log={start:null,put:[],klaar:null,afbreken:null};nw.fetch=(u,o)=>{const pad=new URL(u).pathname;
       if(pad==='/start'){log.start=JSON.parse(o.body);if(opt.start)return Promise.resolve(J(opt.start));const B=log.start.bestanden;return Promise.resolve(J({ok:true,id:'inzending-20261223-120000-abcd',token:'tok',deelgrootte:4,uploads:B.map((b,i)=>({bestand:'b'+i+'.jpg',origineel:b.naam,key:'k',uploadId:'u'+i,delen:Math.max(1,Math.ceil(b.grootte/4))}))}))}
       if(pad==='/deel'){const q=new URL(u).searchParams;log.put.push({nr:+q.get('nr'),b:q.get('bestand'),n:o.body.size,tok:q.get('token')});if(opt.deel)return opt.deel(log,o);return Promise.resolve(J({ok:true,nr:+q.get('nr'),etag:'e'+q.get('nr')}))}
       if(pad==='/klaar'){log.klaar=JSON.parse(o.body);return Promise.resolve(J({ok:true,id:log.klaar.id}))}
       if(pad==='/afbreken'){log.afbreken=JSON.parse(o.body);return Promise.resolve(J({ok:true}))}
       return Promise.reject(new Error('onbekend '+u))};return log};
     vul([]);f.querySelector('[name=toestemming]').checked=false;await stuur(5);ok(/toestemming/i.test(mel()),'bijdragen: zonder vinkje een melding');
     // per ontbrekend veld een eigen melding (woorden van lib.js), focus en aria-invalid; waarden zonder input-event (autofill) tellen mee
     {const A=k=>f.querySelector(`[name=${k}]`);const proef=async(k,leeg,re,naam)=>{vul([]);A(k).value=leeg;await stuur(5);const el=A(k);
        ok(re.test(mel())&&el.getAttribute('aria-invalid')==='true'&&nw.document.activeElement===el&&f.querySelectorAll('[aria-invalid]').length===1,'bijdragen: '+naam+': '+mel())};
      await proef('naam','',/^Vul je naam in\./,'naam leeg');await proef('email','',/^Vul een geldig e-mailadres in\./,'e-mail leeg');
      await proef('email','a@b',/^Vul een geldig e-mailadres in\./,'e-mail zonder extensie');await proef('bericht','  ',/^Schrijf een kort bericht: wat stuur je in\?/,'bericht leeg');
      ok(!/Vul je naam, e-mailadres en bericht in/.test(rd('site/assets/app.js')),'bijdragen: geen verzamelmelding meer');
      ok([...f.querySelectorAll('label')].filter(l=>l.querySelector('.verpl')).map(l=>l.getAttribute('for')||'vink').join()==='bij-naam,bij-email,bij-bericht,vink'&&/Velden met \* zijn verplicht/.test(norm(f.textContent)),'bijdragen: verplichte velden met * en uitleg');
      A('bericht').dispatchEvent(new nw.Event('input',{bubbles:true}));ok(!A('bericht').hasAttribute('aria-invalid'),'bijdragen: markering weg na invullen')}
     // grenzen
     vul(Array.from({length:21},(_,i)=>({name:'f'+i+'.jpg',size:1})));await stuur(5);ok(/Maximaal 20 bestanden/.test(mel()),'bijdragen: max. 20 bestanden');
     vul([{name:'film.mp4',size:2049*1024*1024}]);await stuur(5);ok(/groter dan 2 GB/.test(mel()),'bijdragen: max. 2 GB per bestand');
     vul(Array.from({length:3},(_,i)=>({name:'f'+i+'.mov',size:1800*1024*1024})));await stuur(5);ok(/samen zijn groter dan 5 GB/.test(mel()),'bijdragen: max. 5 GB samen');
     vul([{name:'leeg.jpg',size:0}]);await stuur(5);ok(/is leeg/.test(mel()),'bijdragen: lege bestanden geweigerd (zoals lib.js)');
     vul([{name:'tekst.docx',size:10}]);await stuur(5);ok(/Bestandstype niet toegestaan/.test(mel()),'bijdragen: alleen toegestane typen');
     // gewone upload in stukken, met één mislukt stuk dat opnieuw wordt geprobeerd
     {let fout1=true;const log=W({deel:(l,o)=>{const x=l.put[l.put.length-1];if(x.nr===2&&fout1){fout1=false;return Promise.reject(new TypeError('netwerk'))}return Promise.resolve(J({ok:true,nr:x.nr,etag:'e'+x.nr}))}});
      vul([new nw.File(['0123456789'],'foto.jpg',{type:'image/jpeg'}),new nw.File(['abc'],'scan.pdf',{type:'application/pdf'})]);await stuur(80);
      ok(log.start&&log.start.toestemming==='ja'&&log.start.naam==='Test'&&'cf-turnstile-response' in log.start&&log.start.website===''&&JSON.stringify(log.start.bestanden)===JSON.stringify([{naam:'foto.jpg',grootte:10,type:'image/jpeg'},{naam:'scan.pdf',grootte:3,type:'application/pdf'}]),'bijdragen: /start met velden en bestandenlijst');
      ok(log.put.map(x=>x.b+':'+x.nr+':'+x.n).join(',')==='b0.jpg:1:4,b0.jpg:2:4,b0.jpg:2:4,b0.jpg:3:2,b1.jpg:1:3'&&log.put.every(x=>x.tok==='tok'),'bijdragen: stukken van deelgrootte, mislukt stuk opnieuw: '+log.put.map(x=>x.b+':'+x.nr+':'+x.n).join(','));
      ok(log.klaar&&JSON.stringify(log.klaar.delen)===JSON.stringify({'b0.jpg':[{nr:1,etag:'e1'},{nr:2,etag:'e2'},{nr:3,etag:'e3'}],'b1.jpg':[{nr:1,etag:'e1'}]})&&log.klaar.token==='tok','bijdragen: /klaar met de etags');
      ok(/inzending-20261223-120000-abcd/.test(mel())&&!nw.document.querySelector('#bij-knop').disabled&&nw.document.querySelector('#bij-stop').hidden&&!log.afbreken,'bijdragen: ontvangstnummer, knop weer aan');
      ok(/13 B|0 MB van 0 MB/.test(txt(nw,'#bij-voortgang'))&&nw.document.querySelectorAll('#bij-voortgang progress').length===3,'bijdragen: voortgang totaal en per bestand')}
     // een stuk blijft mislukken: na 3x opnieuw proberen een fout en /afbreken
     {const log=W({deel:()=>Promise.resolve({ok:false,status:500,json:()=>Promise.resolve({ok:false,fout:'Er ging iets mis bij het opslaan.'})})});vul([new nw.File(['01234'],'a.jpg')]);await stuur(80);
      ok(log.put.length===4&&/Er ging iets mis bij het opslaan/.test(mel())&&/Info@Good-Old\.nl/.test(mel())&&log.afbreken&&log.afbreken.token==='tok','bijdragen: 4 pogingen, dan fout met mailadres en /afbreken: '+log.put.length)}
     // fout bij /start (bijv. Turnstile)
     {const log=W({start:{ok:false,fout:'De controle tegen spam is mislukt.'}});vul([]);await stuur(20);ok(/controle tegen spam is mislukt/.test(mel())&&/Info@Good-Old\.nl/.test(mel())&&!log.put.length&&!log.afbreken,'bijdragen: fout uit /start en het mailadres')}
     // annuleren tijdens een stuk
     {const log=W({deel:(l,o)=>new Promise((_,rej)=>o.signal.addEventListener('abort',()=>rej(new Error('afgebroken'))))});vul([new nw.File(['01234567'],'v.mp4')]);await stuur(20);
      ok(!nw.document.querySelector('#bij-stop').hidden&&nw.document.querySelector('#bij-knop').disabled,'bijdragen: tijdens uploaden knop uit en Annuleren zichtbaar');
      nw.document.querySelector('#bij-stop').click();await sleep(20);ok(log.afbreken&&log.afbreken.id==='inzending-20261223-120000-abcd'&&/geannuleerd/.test(mel())&&!log.klaar,'bijdragen: Annuleren roept /afbreken aan')}
     nw.fetch=fe;n.BIJ_MAX.pauze=1500}
   Object.assign(n.BIJ,echt)}
  // oefenduelen in grijs
  await go(nw,'#/seizoen/1976-1977');ok(nw.document.querySelector('tr.fr'),'oefenduels grijs in seizoenslijst');
  ok(!N.errs.length,'scriptfouten: '+N.errs.join('; '));

  // geschrapt duel (besluit Dave 24-12-2026): gewone uitslag met label, geen uitslagbolletje, eigen keuze in het soortfilter, vindbaar
  {const gm=n.M.find(m=>m.geschrapt);ok(gm,'data bevat een geschrapt duel');
   if(gm){const wid=gm.wid||gm.d;await go(nw,'#/wedstrijd/'+wid);const t=txt(nw,'#main');
    ok(/· geschrapt/.test(t)&&/Eerste Divisie/i.test(t),'geschrapt: soort uit c_orig met "· geschrapt": '+(t.match(/.{0,40}geschrapt.{0,20}/)||[''])[0]);
    ok(txt(nw,'.mh .big')===(gm.h?gm.gf+'-'+gm.ga:gm.ga+'-'+gm.gf)&&!nw.document.querySelector('.mh .rl.W,.mh .rl.V,.mh .rl.G')&&/geschrapt/.test(txt(nw,'.mh .mid')),'geschrapt: gewone uitslag, label, geen winst/verlies-label');
    await go(nw,'#/seizoen/'+gm.s);await sleep(30);const tr=[...nw.document.querySelectorAll('tr')].find(r=>r.dataset.href==='#/wedstrijd/'+wid);
    ok(tr&&/geschrapt/.test(tr.textContent),'geschrapt: tag in de wedstrijdlijst van het seizoen: '+(tr?tr.textContent.slice(0,120):'geen rij'));
    await go(nw,'#/wedstrijden');const sel=nw.document.querySelector('select[data-k="c"]');ok(sel&&[...sel.options].some(o=>o.value==='GE'&&/geschrapt/.test(o.textContent)),'geschrapt: keuze in het soortfilter');
    await go(nw,'#/zoeken/geschrapt');ok(/Amersfoort/.test(txt(nw,'#main')),'geschrapt: vrij zoeken op "geschrapt" vindt het duel')}}
  // besloten oefenduels (matches[].besloten, verzoek Dave 24-12-2026): "Besloten" bij Toeschouwers en in de kolom Publiek, onderaan bij sorteren
  {const bm=n.M.find(m=>m.besloten&&m.d==='2026-11-23')||n.M.find(m=>m.besloten);ok(bm,'data bevat een besloten duel');
   if(bm){await go(nw,'#/wedstrijd/'+(bm.wid||bm.d));ok(/Toeschouwers\s*Besloten/.test(txt(nw,'dl.info')),'besloten: "Besloten" bij Toeschouwers op de wedstrijdpagina '+bm.d);
    await go(nw,'#/seizoen/'+bm.s);const tr=[...nw.document.querySelectorAll('#main table.mt tbody tr')].find(r=>(r.dataset.href||'').endsWith('/'+(bm.wid||bm.d)));
    ok(tr&&tr.querySelector('span.zp')&&tr.querySelector('span.zp').textContent==='Besloten','besloten: "Besloten" in de kolom Publiek van de seizoenslijst');
    const b=nw.document.querySelector('#main [data-gsort][data-sk="a"]');if(b){b.click();await sleep(5);const rs=[...nw.document.querySelectorAll('#main table.mt tbody tr')];const bi=rs.findIndex(r=>/Besloten/.test(r.textContent)),ni=rs.findIndex(r=>/^\d[\d.]*$/.test((r.lastElementChild||{}).textContent||''));
     ok(bi>=0&&(ni<0||ni<bi),'besloten: staat onder de duels met een aantal bij sorteren op publiek')}}}
  console.log('6. Talen (besluit Dave 23-12-2026: nl, de, en)');
  {ok(n.TAAL==='nl'&&nw.document.documentElement.lang==='nl','standaardtaal is Nederlands');
   ok(n.T_MIST.size===0,'in het Nederlands wordt geen vertaling opgezocht');
   ok(nw.$t('{0} duels',[5])==='5 duels'&&nw.$t('Seizoenen')==='Seizoenen','$t() geeft in het Nederlands de tekst zelf, met waarden ingevuld');
   ok(nw.$tv('Voorzitter')==='Voorzitter'&&nw.$tv(undefined)===undefined,'$tv() laat Nederlandse labels uit de data ongemoeid');
   // alle vaste teksten in de code gaan als letterlijke tekst door $t(): geen variabelen als sleutel
   const code=rd('site/assets/app.js')+rd('site/assets/logic.js');const calls=code.match(/\$t\(/g).length,lit=(code.match(/\$t\(("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')/g)||[]).length;
   ok(calls>800&&calls===lit,'alle $t()-aanroepen hebben een letterlijke Nederlandse tekst als sleutel: '+lit+' van '+calls);}
  console.log('7. Duits en Engels: elke vaste tekst vertaald, geen Nederlandse woorden in de bediening');
  {// a. statisch: elke $t()-sleutel en elke vaste tekst in index.html staat in de.js en en.js
   const vm=require('vm');const ctx={window:{}};vm.runInNewContext(rd('site/assets/i18n/de.js')+rd('site/assets/i18n/en.js'),ctx);const I=ctx.window.I18N;
   const code=rd('site/assets/app.js')+rd('site/assets/logic.js');const keys=new Set();
   for(const m of code.matchAll(/\$t\(("(?:[^"\\]|\\.)*")/g))keys.add(JSON.parse(m[1]));
   for(const m of code.matchAll(/\$t\('((?:[^'\\]|\\.)*)'/g))keys.add(m[1].replace(/\\'/g,"'"));
   const idx=new JSDOM(rd('site/index.html'));const d=idx.window.document;const tw=d.createTreeWalker(d.body,idx.window.NodeFilter.SHOW_TEXT);let tn;
   while(tn=tw.nextNode()){const p=tn.parentNode;if(/^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.nodeName)||p.closest('[translate=no]'))continue;const k=tn.nodeValue.trim();if(/[A-Za-zÀ-ÿ]{2}/.test(k)&&!/@|^VVV-Venlo$/.test(k))keys.add(k)}
   for(const el of d.body.querySelectorAll('[aria-label],[title],[alt],[placeholder]'))if(!el.closest('[translate=no]'))for(const at of ['aria-label','title','alt','placeholder']){const v=el.getAttribute(at);if(v&&/[A-Za-zÀ-ÿ]{2}/.test(v))keys.add(v)}
   keys.add(d.title);keys.add(d.querySelector('meta[name=description]').content);
   // vaste labels uit de data die via $tv() gaan
   for(const v of Object.values(DD.types||{}))keys.add(v);
   // functies van clubmensen (staff[].rol en rollen[].rol, voorzitters in stats.json, eerste bestuur) en omschrijvende terreinnamen gaan via $tv()
   const rolK=new Set();for(const x of DD.staff||[]){if(x.rol)rolK.add(x.rol);for(const r of x.rollen||[])if(r.rol)rolK.add(r.rol)}
   for(const L of Object.values(ST.voorzitters||{}))for(const x of L||[])if(x.rol)rolK.add(x.rol);
   for(const b of (DD.oprichting||{}).eerste_bestuur||[])if(b.functie)rolK.add(b.functie);
   for(const v of ['Voorzitter','Bestuur en management','Ondersteunende staf','Trainer'])rolK.add(v);
   ok(rolK.size>20,'functies van clubmensen gevonden: '+rolK.size);
   const TER=/^(Terrein|Sportterrein|Speelveld|Sportveld)\b|^Sportpark in /;const terK=Object.values(ST.stadions||{}).map(x=>x.naam).filter(n=>n&&TER.test(n));
   ok(terK.length>=10,'omschrijvende terreinnamen gevonden: '+terK.length);
   for(const l of ['de','en']){const T=I[l]||{};const mr=[...rolK].filter(k=>!(k in T)),mt=terK.filter(k=>!(k in T));
     ok(mr.length===0,`${l}.js mist ${mr.length} functies van clubmensen: `+JSON.stringify(mr));ok(mt.length===0,`${l}.js mist ${mt.length} terreinnamen: `+JSON.stringify(mt))}
   // en op de pagina: in de bestuurslijst en in de loopbaan van een bestuurder staat geen Nederlandse functie meer
   for(const l of ['de','en']){const T=I[l]||{};const nl=new Set([...rolK].filter(k=>T[k]&&T[k].toLowerCase()!==k.toLowerCase()).map(k=>k.toLowerCase()));
     const L=loadNew('#/personen/bestuur',l);await sleep(1500);const gevonden=new Set();
     const kijk=()=>{for(const e of L.w.document.querySelectorAll('#main td,#main .tp-r,#main .sub,#main .roles,#main h1+p'))for(const n of [...e.childNodes].filter(n=>n.nodeType===3))for(const d of n.nodeValue.split(/,\s*|[()]/))if(nl.has(d.trim().toLowerCase()))gevonden.add(d.trim())};
     kijk();const bp=(DD.staff||[]).find(x=>(x.rollen||[]).length>1&&x.id);if(bp){await go(L.w,'#/speler/'+bp.id);kijk()}
     for(const r of ['#/seizoen/1955-1956','#/seizoen/2017-2018']){await go(L.w,r);kijk()}
     ok(gevonden.size===0,l+': onvertaalde functies op de pagina: '+JSON.stringify([...gevonden]));ok(!L.errs.length,l+': scriptfouten bestuur: '+L.errs.join('; '))}
   const ph=x=>(x.match(/\{\d+\}/g)||[]).sort().join();
   for(const l of ['de','en']){const T=I[l]||{};const mist=[...keys].filter(k=>!(k in T));const fout=[...keys].filter(k=>k in T&&ph(T[k])!==ph(k));
     ok(mist.length===0,`${l}.js mist ${mist.length} teksten: `+JSON.stringify(mist.slice(0,30)));
     ok(fout.length===0,`${l}.js: plaatshouders {0} kloppen niet bij: `+JSON.stringify(fout.slice(0,10)))}
   ok(keys.size>900,'aantal vaste teksten: '+keys.size);
  }
  {// b. pagina's in het Duits en Engels: geen ontbrekende vertaling en geen Nederlandse woorden in kopjes, knoppen, labels en menu's
   const Rt=['#/','#/wedstrijden','#/wedstrijd/1976-08-07','#/wedstrijd/1982-10-17','#/wedstrijd/2026-11-23','#/personen/bestuur','#/seizoen/1955-1956','#/seizoen/2017-2018','#/stadion/terrein-wanssum','#/wedstrijd/1938-09-18','#/wedstrijd/1956-11-18','#/wedstrijd/1929-03-31','#/wedstrijd/1907-04-14','#/seizoenen','#/seizoen/1976-1977','#/seizoen/1976-1977/selectie','#/seizoen/1910-1911','#/speler/frans-swinkels','#/speler/jo-van-daalen','#/speler/rob-baan','#/personen','#/personen/staf','#/personen/bestuur','#/personen/amateur-prof','#/tegenstanders','#/club/Ajax','#/records','#/records/eredivisie','#/palmares','#/vvv','#/vvv/tijdlijn','#/vvv/stadions','#/vvv/oprichting','#/beeldbank','#/contact','#/verhalen','#/zoeken/Honda'];
   const NLW=/\b(wedstrijd|wedstrijden|seizoen|seizoenen|doelpunten|doelpunt|tegenstanders?|uitslag|opstelling|toeschouwers|scheidsrechter|oefenduels?|gestaakt|teruggetrokken|telt|tellen|onbekend|amateurtijd|betaald|bekijk|toon|zoek|bijv|jarig|overleden|geboren|invallers?|gewisseld|strafschop|eindstand|selectie|bestuur|beelden|verhalen|verhaal|spelers|speler|thuis|gelijk|verlies|winst|bronnen|bron|niet|geen|zonder|nog|deze|wordt|naar|klik|kies|verstuur|versturen|annuleren|sluiten|vorige|volgende)\b/i;
   const UI='h1,h2,h3,th,label,button,option,summary,dt,legend,nav a,.kpi>span,.crumb,.empty,.summary,.rl';
   for(const l of ['de','en']){const L=loadNew('#/',l);await sleep(1500);const lw=L.w;
     ok(lw.__n.TAAL===l&&lw.document.documentElement.lang===l,l+': taal gekozen en <html lang> gezet');
     const fouten=[];
     for(const r of Rt){await go(lw,r);const doc=lw.document;
       const els=[...doc.querySelectorAll('#main '+UI.split(',').join(',#main ')),...doc.querySelectorAll('header '+UI.split(',').join(',header ')),...doc.querySelectorAll('.tabbar a,#moremenu a,footer p')];
       for(const e of els){if(e.closest('article,.verhaal,.facts,.nm-facts,.weetjes,.tlijn,figure,.vtekst,.bronlijst,.bcverschil,.bcbeoordeeld'))continue;
         // alleen eigen tekst van het element; links, namen en data (a, .muted met data) tellen niet
         let t='';for(const n of e.childNodes)if(n.nodeType===3)t+=n.nodeValue+' ';else if(n.nodeType===1&&!/^(A|SMALL|SELECT)$/.test(n.nodeName)&&!n.classList.contains('nm'))t+=n.textContent+' ';
         if(e.matches('option')&&/^(tag|p|rol|tr|land|c)$/.test((e.closest('select')||{dataset:{}}).dataset.k||''))continue; // keuzes met namen of trefwoorden uit de data
         const m=t.match(NLW);if(m&&!(l==='de'&&/^geboren$/i.test(m[0])))fouten.push(`${r} <${e.nodeName.toLowerCase()}> '${m[0]}': ${t.trim().slice(0,80)}`)}
       for(const e of doc.querySelectorAll('#main input[placeholder],#main [aria-label]:not(figure *):not(.gal *):not([data-beeld])')){const v=(e.getAttribute('placeholder')||'')+' '+(e.matches('input,button,nav,select,section,div[role]')?e.getAttribute('aria-label')||'':'');const m=v.match(NLW);if(m&&!/beker|De Koel/.test(v))fouten.push(`${r} @${e.nodeName.toLowerCase()} '${m[0]}': ${v.trim().slice(0,80)}`)}}
     ok(lw.__n.T_MIST.size===0,l+': ontbrekende vertalingen tijdens het renderen: '+JSON.stringify([...lw.__n.T_MIST].slice(0,20)));
     ok(fouten.length===0,l+`: Nederlandse woorden in de bediening (${fouten.length}):\n    `+fouten.slice(0,25).join('\n    '));
     ok(!L.errs.length,l+': scriptfouten: '+L.errs.join('; '))}
   // besloten in de gekozen taal
   for(const [l,w] of [['de','Nicht öffentlich'],['en','Behind closed doors']]){const L=loadNew('#/wedstrijd/2026-11-23',l);await sleep(1500);ok(txt(L.w,'dl.info').includes(w),l+': besloten duel toont "'+w+'"')}
   // datum en getal in de gekozen taal
   {const L=loadNew('#/','de');await sleep(300);ok(L.w.__n.fds('2026-12-23')==='23. Dez. 2026'&&L.w.__n.nf(12345)==='12.345','de: datum 23. Dez. 2026 en getal 12.345: '+L.w.__n.fds('2026-12-23'))}
   {const L=loadNew('#/','en');await sleep(300);ok(L.w.__n.fds('2026-12-23')==='Dec 23, 2026'&&L.w.__n.nf(12345)==='12,345','en: datum Dec 23, 2026 en getal 12,345: '+L.w.__n.fds('2026-12-23'))}
   {const L=loadNew('#/','browser:de-DE');await sleep(300);ok(L.w.__n.TAAL==='de','browsertaal Duits zonder eigen keuze: site in het Duits')}
   {const L=loadNew('#/','browser:fr-FR');await sleep(300);ok(L.w.__n.TAAL==='nl','andere browsertaal: Nederlands')}
   ok(n.fds('2026-12-23')==='23 dec 2026'&&n.fd('1976-08-07')==='za 7 aug 1976','nl: datum blijft 23 dec 2026 / za 7 aug 1976')}
  console.log(`\n${checks-fails}/${checks} controles geslaagd`);process.exit(fails?1:0);
})().catch(e=>{console.error(e);process.exit(1)});
