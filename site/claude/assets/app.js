/* app.js — weergave van de nieuwe historiesite (site/claude/).
 * Rekent zelf niets wat de telregels raakt: alle tellingen komen uit logic.js (letterlijk uit de huidige site).
 * Hier: vaste URL's, links, logo's, beelden uit beelden.json en de pagina's.
 */
const $=s=>document.querySelector(s);
let BB={beelden:[],index:{persoon:{},wedstrijd:{},seizoen:{},club:{}},hoofd:{}},BMAP={};
let MID={},PERS={},OBY={},STATS=null;const REG={},FS={};

/* ---------- vaste ID's en URL's ---------- */
const slug=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const U={home:'#/',match:m=>'#/wedstrijd/'+m.wid,season:s=>'#/seizoen/'+s,sel:s=>'#/seizoen/'+s+'/selectie',person:id=>'#/speler/'+id,club:n=>'#/club/'+encodeURIComponent(n)};
function buildIds(){
  const seen={};for(const m of M){const k=m.d;seen[k]=(seen[k]||0)+1;m.wid=seen[k]>1?k+'-'+seen[k]:k;MID[m.wid]=m}
  const add=(id,n)=>PERS[id]||(PERS[id]={id,n,st:[]});
  for(const p of P){add(p.id,p.n).p=p}
  for(const x of ST){add(x.id,x.n).st.push(x)}
  for(const t of T){const id=(t.info&&t.info.id)||slug(t.n);t.id=id;add(id,t.n).t=t}
  for(const o of O)OBY[o.o]=o;
}
const seasonFrom=y=>{y=String(y||'');const ks=[...new Set([...Object.keys(S),...Object.keys(D.levels||{}),...Object.keys(D.tables||{})])].sort();return ks.find(k=>k.startsWith(y))||''};
/* oude hash-vormen (huidige site) → nieuwe vaste URL's */
function oldToNew(h){
  h=String(h||'').replace(/^#/,'');if(!h||h.startsWith('/'))return null;
  const v=h.replace(/-.*$/,''),arg=h.includes('-')?h.slice(h.indexOf('-')+1):'';
  switch(v){
    case 'home':return '#/';
    case 'wedstrijden':return '#/wedstrijden';
    case 'seizoenen':return '#/seizoenen';
    case 'spelers':return '#/personen';
    case 'trainers':return '#/personen/staf';
    case 'bestuur':return '#/personen/bestuur';
    case 'tegenstanders':return '#/tegenstanders';
    case 'palmares':return '#/palmares';
    case 'records':return '#/records'+(arg?'/'+arg:'');
    case 'vergelijk':return '#/records';
    case 'wedstrijd':{const m=M[+arg];return m?U.match(m):'#/wedstrijden'}
    case 'seizoen':{const s=seasonFrom(arg);return s?U.season(s):'#/seizoenen'}
    case 'selectie':{const s=arg?seasonFrom(arg):((D.squads&&D.squads.cur)||CURS());return s?U.sel(s):'#/seizoenen'}
    case 'speler':{const p=P[+arg];return p?U.person(p.id):'#/personen'}
    case 'trainer':{const t=T[+arg];return t?U.person(t.id):'#/personen/staf'}
    case 'persoon':{const x=ST[+arg];return x?U.person(x.id):'#/personen/bestuur'}
    case 'club':{const o=O[+arg];return o?U.club(o.o):'#/tegenstanders'}
  }
  return null;
}
/* links in HTML uit logic.js (oude vorm) omzetten */
const fixLinks=html=>String(html).replace(/(href|data-href)="#([^"\/][^"]*)"/g,(a,attr,h)=>{const n=oldToNew(h);return n?`${attr}="${n}"`:a});

/* ---------- weergavehulpjes die logic.js gebruikt ---------- */
const CR='<span class="cross" title="overleden"><span aria-hidden="true"> †</span><span class="sr"> (overleden)</span></span>';
const plink=p=>`<a href="${U.person(p.id)}">${esc(p.n)}</a>${p.dd!=null?CR:''}`;
const mlink=(m,t)=>`<a href="${U.match(m)}">${esc(t??m.n)}</a>`;
const tlink=n=>(TI[n]!=null?`<a href="${U.person(T[TI[n]].id)}">${esc(n)}</a>`:esc(n))+(tdead(n)?CR:'');
const slink=x=>`<a href="${U.person(x.id)}">${esc(x.n)}</a>${x.dd?CR:''}`;
const RESW={W:'winst',G:'gelijk',V:'verlies'};
const resPill=m=>`<span class="res ${m.res}" title="${RESW[m.res]}"><span aria-hidden="true">${m.res}</span><span class="sr">${RESW[m.res]}</span></span>`;
const clink=n=>`<a href="${U.club(n)}">${esc(n)}</a>`;

/* ---------- beelden ---------- */
const bsrc=p=>!p?'':/^https?:/.test(p)?p:'../'+p;
function beeldenVan(type,id){const ids=(BB.index[type]||{})[id]||[];const h=((BB.hoofd||{})[type]||{})[id];
  const list=ids.map(x=>BMAP[x]).filter(Boolean);list.sort((a,b)=>(b.id===h)-(a.id===h));
  return list.map(b=>{const k=(b.koppelingen||[]).find(k=>k.type===type&&k.id===id)||{};return {...b,cap:k.bijschrift||b.bijschrift||'',kthumb:k.thumb,pos:k.positie}})}
/* compat voor logic.js (palmares): oud media-formaat {src,thumb,caption} */
const MK={persons:'persoon',matches:'wedstrijd',seasons:'seizoen'};
const mediaFor=(kind,key)=>beeldenVan(MK[kind],key).filter(b=>!isMedia(b)).map(b=>({src:bsrc(b.bestand),thumb:bsrc(b.kthumb||b.thumb||b.bestand),caption:b.cap+(b.bron?' · Bron: '+b.bron:''),date:b.datum}));
/* bronvermelding (verplicht o.a. bij het Gemeentearchief Venlo) + link naar het origineel (bron_url) */
const origLink=b=>b.bron_url&&!(isMedia(b)&&!b.bestand)?`<a class="orig" href="${esc(b.bron_url)}" rel="noopener" target="_blank">Bekijk origineel bij de bron ↗</a>`:'';
const bron=b=>`<span class="bron">Bron: ${esc(b.bron||'onbekend')}${b.fotograaf?' · foto: '+esc(b.fotograaf):''}${b.bron_url&&!(isMedia(b)&&!b.bestand)?' · '+origLink(b):''}</span>`;
const datumTxt=d=>!d?'':d.length===10?fds(d):d.length===7?MON[+d.slice(5)-1]+' '+d.slice(0,4):d;
/* audio en video (soort 'audio'/'video'): met een eigen bestand (R2) spelen ze op de site (HTML5-speler);
   YouTube/Vimeo via hun privacyvriendelijke speler; met alleen een url (bijv. De Schatkamer van Beeld en Geluid,
   'alleen linken') is de tegel een knop die het fragment in een nieuw tabblad opent */
const VEXT=/\.(mp4|webm|m4v|mov|ogv)(\?|#|$)/i,AEXT=/\.(mp3|m4a|aac|oga|ogg|wav|flac|opus)(\?|#|$)/i;
const isMedia=b=>b&&(b.soort==='video'||b.soort==='audio');
const bronNaam=u=>{const h=((u||'').match(/^https?:\/\/([^/]+)/)||[])[1]||'';return /schatkamer\.beeldengeluid/.test(h)?'De Schatkamer':/beeldengeluid/.test(h)?'Beeld en Geluid':/youtu/.test(h)?'YouTube':/vimeo/.test(h)?'Vimeo':h.replace(/^www\./,'')};
function videoInfo(b){const au=b.soort==='audio';
  if(b.insluitbaar===false){const u=b.bron_url||b.url||'';const m=u.match(/(?:youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|youtu\.be\/)([\w-]{11})/);return {t:'link',url:u,host:m?'YouTube':bronNaam(u),id:m?m[1]:null,yt:!!m}}
  if(b.afspeel_url&&/youtube(-nocookie)?\.com\/embed\//.test(b.afspeel_url)){const m=b.afspeel_url.match(/embed\/([\w-]{11})/);return {t:'yt',id:m?m[1]:'',src:b.afspeel_url,url:b.url}}const src=[b.bestand,b.url].find(u=>u&&(au?AEXT:VEXT).test(u))||(au&&b.bestand?b.bestand:null);
  if(src)return {t:au?'afile':'file',src:b.afspeel_url&&b.fragment?bsrc(b.afspeel_url):bsrc(src),tot:b.fragment&&b.fragment.tot!=null?b.fragment.tot:null};
  const u=b.url||'';let m=!au&&u.match(/(?:youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|youtu\.be\/)([\w-]{11})/);if(m)return {t:'yt',id:m[1],url:u};
  m=!au&&u.match(/vimeo\.com\/(?:video\/)?(\d+)/);if(m)return {t:'vimeo',id:m[1],url:u};
  return {t:'link',url:u,host:bronNaam(u)}}
const vduur=b=>{const fr=b.fragment;const d=fr&&fr.van!=null?((fr.tot!=null?fr.tot:((b.formaat&&b.formaat.duur_s)||0))-fr.van)||null:(b.formaat&&b.formaat.duur_s)||b.duur_s;if(!d)return b.duur?esc(b.duur):'';const t=Math.round(d);return `${Math.floor(t/60)}:${String(t%60).padStart(2,'0')}`};
const linkTekst=(b,v)=>`${b.soort==='audio'?'Beluister':'Bekijk'} ${v.host==='YouTube'?'op':'in'} ${v.host||'de bron'}`;
function videoTile(b,cls){const v=videoInfo(b);const th=b.thumb||b.poster||((v.t==='yt'||v.yt)&&v.id?`https://i.ytimg.com/vi/${v.id}/hqdefault.jpg`:'');const au=b.soort==='audio';const ico=au?'♪':'▶';
  const cap=`<figcaption>${b.cap?esc(b.cap)+' ':''}${b.datum?`<span class="muted">${datumTxt(b.datum)}</span> `:''}${bron(b)}</figcaption>`;
  const lab=`${au?'audio':'video'}${b.fragment?' · fragment':''}${vduur(b)?' · '+vduur(b):''}`;
  if(v.t==='link')return `<figure class="${cls} vfig${au?' afig':''}"><button type="button" class="imgbtn vtile" data-beeld="${esc(b.id)}" aria-label="Details en koppelingen: ${esc(b.cap||b.bijschrift||lab)}">${th?`<img loading="lazy" src="${esc(bsrc(th))}" alt="">`:''}<span class="vplay" aria-hidden="true">${ico}</span><span class="vsrc">${lab}</span></button><a class="vgo vbar" href="${esc(v.url)}" rel="noopener" target="_blank" aria-label="${esc(linkTekst(b,v))} (opent in een nieuw tabblad)">${esc(linkTekst(b,v))} ↗</a>${cap}</figure>`;
  return `<figure class="${cls} vfig${au?' afig':''}"><button type="button" class="imgbtn vtile" data-beeld="${esc(b.id)}" aria-label="${au?'Beluister':'Bekijk'}: ${esc(b.cap||b.bijschrift||lab)}">${th?`<img loading="lazy" src="${esc(bsrc(th))}" alt="">`:''}<span class="vplay" aria-hidden="true">${ico}</span><span class="vsrc">${lab}${v.t==='yt'?' · YouTube':v.t==='vimeo'?' · Vimeo':''}</span></button>${cap}</figure>`}
function videoPlayer(b){const v=videoInfo(b);
  const fr=b.fragment&&b.fragment.van!=null?`<p class="small muted">Fragment van ${tijd(b.fragment.van)}${b.fragment.tot!=null?' tot '+tijd(b.fragment.tot):' tot het eind'}${vduur(b)?' ('+vduur(b)+')':''}.</p>`:'';
  if(v.t==='afile')return `<div class="aplayer">${b.thumb?`<img src="${esc(bsrc(b.thumb))}" alt="">`:'<span class="vplay big" aria-hidden="true">♪</span>'}<audio controls preload="metadata" src="${esc(v.src)}"${v.tot!=null?` data-tot="${v.tot}"`:''}>Je browser kan dit geluidsfragment niet afspelen. <a href="${esc(v.src)}">Download het fragment</a>.</audio></div>${fr}`;
  if(v.t==='file')return `<video class="vplayer" controls preload="metadata" playsinline${v.tot!=null?` data-tot="${v.tot}"`:''}${b.thumb||b.poster?` poster="${esc(bsrc(b.thumb||b.poster))}"`:''}><source src="${esc(v.src)}"${/\.webm/i.test(v.src)?' type="video/webm"':/\.(mp4|m4v)/i.test(v.src)?' type="video/mp4"':''}>Je browser kan deze video niet afspelen. <a href="${esc(v.src)}">Download de video</a>.</video>${fr}`;
  if(v.t==='yt')return `<div class="vframe"><iframe src="${esc(v.src||'https://www.youtube-nocookie.com/embed/'+v.id)}" title="${esc(b.bijschrift||'Video')}" allow="accelerometer; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe></div>${fr}`;
  if(v.t==='vimeo')return `<div class="vframe"><iframe src="https://player.vimeo.com/video/${v.id}?dnt=1" title="${esc(b.bijschrift||'Video')}" allow="fullscreen; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>`;
  return `<div class="vext"><span class="vplay big" aria-hidden="true">${b.soort==='audio'?'♪':'▶'}</span><p>${b.soort==='audio'?'Dit fragment is te beluisteren':'Deze beelden zijn te bekijken'} bij <b>${esc(v.host||'de bron')}</b>.${b.toestemming?` <span class="small">${esc(b.toestemming)}</span>`:''}</p><p><a class="btn" href="${esc(v.url)}" rel="noopener" target="_blank">${esc(linkTekst(b,v))} ↗</a></p></div>`}
const tijd=x=>{x=Math.round(+x||0);return `${Math.floor(x/60)}:${String(x%60).padStart(2,'0')}`};
/* eigen video/audio met fragment: stoppen op 'tot' (niet elke browser doet dat bij #t=van,tot) */
document.addEventListener('timeupdate',e=>{const v=e.target;if(v&&v.dataset&&v.dataset.tot!=null&&v.currentTime>=+v.dataset.tot&&!v.paused){v.pause();v.currentTime=+v.dataset.tot}},true);
function fig(b,cls=''){if(isMedia(b))return videoTile(b,cls);
  return `<figure class="${cls}"><button type="button" class="imgbtn" data-beeld="${esc(b.id)}" aria-label="Vergroot: ${esc(b.cap||b.soort)}"><img loading="lazy" src="${esc(bsrc(b.kthumb||b.thumb||b.bestand))}" alt="${esc(b.cap||b.soort)}"></button><figcaption>${b.cap?esc(b.cap)+' ':''}${b.datum?`<span class="muted">${datumTxt(b.datum)}</span> `:''}${bron(b)}</figcaption></figure>`}
function gallery(list,title='Foto’s'){if(!list.length)return '';return `<section class="sec"><h2>${title}</h2><div class="gal">${list.map(b=>fig(b)).join('')}</div></section>`}

/* ---------- clublogo's ---------- */
const LALIAS={'AZ Alkmaar':'AZ','AFC Ajax':'Ajax','Heerenveen':'SC Heerenveen','Sc Heerenveen':'SC Heerenveen','sc Heerenveen':'SC Heerenveen','Cambuur Leeuwarden':'SC Cambuur','SC Cambuur-Leeuwarden':'SC Cambuur','Stormvogels Telstar':'Telstar','PSV 2':'PSV'};
let LOGOSEASON='',CLOGO={};/* clublogo's: site/clublogos.json {club:{standaard,periodes:[{bestand,van,tot}]}}; logo van het seizoen waar mogelijk */
function logoOf(n,sn){sn=sn||LOGOSEASON;const ck=/^(VVV|FC VVV|VVV-Venlo)$/.test(n)?'VVV-Venlo':n;const base=ck.replace(/^Jong /,'').replace(/ 2$/,'');
  const keys=[ck,LALIAS[ck],base,LALIAS[base]].filter(Boolean);
  for(const k of keys){const c=CLOGO[k];if(!c)continue;
    const per=sn&&(c.periodes||[]).find(x=>(!x.van||x.van<=sn)&&(!x.tot||sn<=x.tot));
    const f=(per&&per.bestand)||c.standaard;if(f)return bsrc(f)}
  for(const k of keys){const b=beeldenVan('club',k).find(x=>x.soort==='logo');if(b)return bsrc(b.bestand)}return ''}
const BSKIP=new Set(['fc','sc','sv','vv','rksv','afc','bvc','rkc','jong','de','sbv','rkvv','acv','hfc','hvv','tsv','vfl','vfb','tus','ssv','fsv','kfc','kvc','asc','avv']);
const lum=h=>{const c=h.replace('#','');const v=[0,2,4].map(i=>parseInt(c.length===3?c[i/2]+c[i/2]:c.slice(i,i+2),16)/255).map(x=>x<=.03928?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};
const ctr=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
function badge(n,cls='',sn){n=String(n||'');const logo=logoOf(n,sn);if(logo)return `<img class="badge ${cls}" src="${esc(logo)}" alt="" loading="lazy">`;
  const vvv=/^VVV/.test(n);let ini;if(vvv)ini='VVV';else{const w=n.replace(/^Jong /,'').replace(/['’]\d+/g,'').split(/[\s\-/]+/).filter(Boolean);const sig=w.filter(x=>!BSKIP.has(x.toLowerCase()));const base=sig.length?sig:w;
    ini=/^[A-Z0-9]{2,4}$/.test(base[0])?base[0]:base.length===1?base[0].slice(0,2):base.slice(0,2).map(x=>x[0]).join('')}
  const cc=!vvv&&D.ccol&&(D.ccol[n.replace(/^Jong /,'')]||D.ccol[n]);let st='';
  if(cc){const bg=cc[0];let fg=cc[1];if(!/^#[0-9a-f]{3,6}$/i.test(bg)||!/^#[0-9a-f]{3,6}$/i.test(fg)){st=''}else{if(ctr(bg,fg)<4.5)fg=ctr(bg,'#000000')>ctr(bg,'#ffffff')?'#000000':'#ffffff';st=`background:${bg};color:${fg}`}}
  return `<span class="badge ini ${cls}${vvv?' vvv':''}" style="${st}" aria-hidden="true">${esc(ini.toUpperCase())}</span>`}

/* ---------- kleine bouwstenen ---------- */
const kpi=(b,l)=>`<div class="kpi"><b>${b}</b><span>${l}</span></div>`;
const POS={K:'Keeper',V:'Verdediger',M:'Middenvelder',A:'Aanvaller'};
const LABORDER=['Kampioen','Promotie','Periodetitel','Bekerwinnaar','Degradatie'];
const labTags=lab=>(lab||'').split('|').filter(Boolean).sort((a,b)=>LABORDER.indexOf(a)-LABORDER.indexOf(b)).map(l=>`<span class="tag lab-${slug(l)}">${esc(l)}</span>`).join(' ');
const head=(h1,sub='',extra='')=>`<section class="hero"><div class="wrap">${extra}<h1 tabindex="-1">${h1}</h1>${sub?`<p class="sub">${sub}</p>`:''}</div></section>`;
const tabs=(items,cur)=>`<nav class="tabs" aria-label="Onderdelen">${items.map(([h,l,k])=>`<a href="${h}"${k===cur?' aria-current="page"':''}>${l}</a>`).join('')}</nav>`;
const trainersOf=ms=>[...new Set(ms.map(m=>m.tr).filter(Boolean))];
const notFound=()=>head('Niet gevonden',`Deze pagina bestaat niet (meer). <a href="#/">Naar home</a>`);
function wgv(ms){const t={n:0,W:0,G:0,V:0,gf:0,ga:0};for(const m of ms){if(!m.cnt||!m.res)continue;t.n++;t[m.res]++;t.gf+=m.gf;t.ga+=m.ga}return t}
function summary(ms){const t=wgv(ms);const fr=ms.filter(m=>m.fr).length;const am=ms.filter(m=>m.am).length;
  return `<p class="summary" role="status"><b>${nf(ms.length)}</b> wedstrijd${ms.length===1?'':'en'}${t.n?` · officieel ${t.W}-${t.G}-${t.V} (W-G-V) · doelsaldo ${t.gf}-${t.ga}`:''}${fr?` · ${fr} oefenduel${fr>1?'s':''} (telt niet mee)`:''}${am?` · ${am} amateurduel${am>1?'s':''} (tellen apart)`:''}</p>`}
function matchTable(ms,o={}){
  if(!ms.length)return '<p class="empty">Geen wedstrijden met deze keuze.</p>';
  const lim=o.lim||ms.length;
  return `<div class="scroll"><table class="mt"><thead><tr><th scope="col">Datum</th><th scope="col">Wedstrijd</th><th scope="col" class="n">Uitslag</th><th scope="col"><span class="sr">Resultaat</span></th><th scope="col" class="hide-s">Soort</th>${o.tr?'<th scope="col" class="hide-s">Trainer</th>':''}<th scope="col" class="n hide-s">Publiek</th></tr></thead><tbody>${ms.slice(0,lim).map(m=>`<tr class="${m.fr?'fr':''}${m.am?' am':''}${m.c==='X'?' xx':''}" data-href="${U.match(m)}"><td class="nw">${fds(m.d)}</td><td><span class="clubcell">${badge(m.o,'',m.s)}${mlink(m)}</span>${m.c==='X'?' <span class="tag k">telt niet mee</span>':''}${m.am?' <span class="tag k">amateur</span>':''}</td><td class="n score">${m.gf==null?'–':sc(m)}${penTag(m)}</td><td>${m.res?resPill(m):''}</td><td class="hide-s small">${esc(soortTxt(m))}</td>${o.tr?`<td class="hide-s small">${m.tr?esc(m.tr):''}</td>`:''}<td class="n hide-s">${m.a?nf(m.a):''}</td></tr>`).join('')}</tbody></table></div>${ms.length>lim?`<p><button type="button" class="btn" data-more="${o.more}">Toon alle ${nf(ms.length)} wedstrijden</button></p>`:''}`;
}

/* strafschoppenserie (m.pen = [VVV, tegenstander]); uitslag gf/ga blijft de stand na 90/120 min */
const penSc=m=>m.pen?(m.h?m.pen[0]+'-'+m.pen[1]:m.pen[1]+'-'+m.pen[0]):'';
const penWin=m=>m.pen?m.pen[0]>m.pen[1]:null;
/* bolletjes per ploeg (groen = benut, rood = gemist), alleen als het verloop (pv) bekend is */
const penDots=(m,vvvSide)=>{if(!m.pv)return '';const L=(vvvSide?m.pv.vvv:m.pv.tegen)||[];if(!L.length)return '';
  return `<div class="pdots" role="img" aria-label="Strafschoppen: ${L.map(x=>(x.p?x.p+' ':'')+(x.r?'benut':'gemist')).join(', ')}">${L.map(x=>`<span class="pd ${x.r?'ok':'mis'}" title="${esc((x.p?x.p+': ':'')+(x.r?'benut':(x.hoe||'gemist')))}"></span>`).join('')}</div>`};
const penTag=m=>m.pen?` <span class="ns" title="na strafschoppen ${penSc(m)}${penWin(m)?', VVV wint de serie':', VVV verliest de serie'}">n.s. ${penSc(m)}</span>`:'';
/* amateurduels (tp "A": amateurtijd vóór 1954 en de afgebroken KNVB-competitie najaar 1954) tellen apart:
   prep() uit logic.js krijgt alleen het betaald voetbal, daarna komen de amateurduels er (op datum) weer tussen
   met cnt=false, zodat ze zichtbaar zijn maar nergens meetellen (records, mijlpalen, jubilea, trainers, totalen). */
function prepMetAmateur(d){const all=d.matches;prep({...d,matches:all.filter(m=>m.tp!=='A')});
  for(const m of all){if(m.tp!=='A')continue;m.cnt=false;m.fr=false;m.am=true;m.res=m.gf==null?'':m.gf>m.ga?'W':m.gf<m.ga?'V':'G';m.y=+m.d.slice(0,4);m.md=m.d.slice(5);m.opp=m.n.split(' - ')[m.h?1:0]}
  D.matches=all;M=all;M.forEach((m,i)=>m.id=i)}
/* speelminuten bij een rode kaart (of tweede geel): mins() uit logic.js zet die op onbekend. Is de minuut van de
   kaart bekend (m.cd), dan telt die als laatste speelminuut; de totalen per speler (prep) worden bijgewerkt.
   aggP (records) rekent later met l.mn en neemt dit vanzelf mee. KMC = lijst van correcties (voor de test). */
const KMC=[];
function kaartMinuten(){for(const m of M){if(!m.cnt||!(m.lu||[]).length||!(m.cd||[]).length)continue;
  for(const c of m.cd){if(!c.v||c.i==null||!(c.k==='r'||c.k==='yr'))continue;const cm=parseInt(c.m);if(!cm)continue;
    const l=m.lu.find(x=>x[0]===c.i);if(!l||l.mn!=null||l.inM==null||/U/.test(String(l[5]||'')))continue;
    l.mn=Math.max(0,Math.min(cm,m.len||90)-l.inM);l.uitKaart=cm;const p=P[l[0]];p.min+=l.mn;p.minK++;KMC.push({i:l[0],mn:l.mn,d:m.d})}}}
const wgvA=ms=>{const t={n:0,W:0,G:0,V:0,gf:0,ga:0};for(const m of ms){if(!m.am||!m.res)continue;t.n++;t[m.res]++;t.gf+=m.gf;t.ga+=m.ga}return t};
/* amateurtijd per speler (tp A): tellen apart. Zelfde regel als stats.json: alleen officiële duels (C, B, P, E);
   duels = vermeld in de (vaak onvolledige) opstelling; goals uit de opstelling, anders uit het scoreverloop. */
const AMOFF=new Set(['C','B','P','E']);
function amateurPrep(){for(const p of P)p.am=null;
  for(const m of M){if(!m.am)continue;const lu=m.lu||[];const seen=new Set();
    const hit=(i,l,g)=>{const p=P[i];if(!p)return;const a=p.am||(p.am={a:0,st:0,inv:0,g:0,y:0,r:0,ss:new Set(),ms:[],first:null,last:null,fg:null});
      a.ms.push([m,l,g]);if(!AMOFF.has(m.c))return;if(l){a.a++;if(l[1])a.st++;else a.inv++;a.y+=l[3]||0;a.r+=l[4]||0;if(!a.first)a.first=m;a.last=m}
      a.g+=g;if(g&&!a.fg)a.fg=m;a.ss.add(m.s)};
    for(const l of lu){seen.add(l[0]);hit(l[0],l,l[2]||0)}
    const eg={};for(const e of m.ev||[])if(e.v&&e.i!=null&&!seen.has(e.i))eg[e.i]=(eg[e.i]||0)+1;
    for(const i in eg)hit(+i,null,eg[i])}}
const heeftAm=p=>!!(p&&p.am&&(p.am.a||p.am.g));
const heeftB=p=>!!(p&&(p.apps||p.g));
const jrOf=p=>{const y=[];if(p.am&&p.am.ss.size){const a=[...p.am.ss].sort();y.push(+a[0].slice(0,4),+a[a.length-1].slice(0,4))}if(p.first)y.push(p.first.y,p.last.y);return y.length?[Math.min(...y),Math.max(...y)]:null};
const soortTxt=m=>m.am&&m.competitie?m.competitie:tname(m);
/* ---------- filters (dynamisch, met aantallen) ---------- */
function filterBlock(id,cfg){REG[id]=cfg;if(!FS[id]||FS[id]._k!==cfg.key)FS[id]={_k:cfg.key,_lim:cfg.lim||300,...(cfg.init||{})};const st=FS[id];
  return `<form class="filters" id="${id}" role="search" aria-label="${esc(cfg.label||'Filters')}" onsubmit="return false">${cfg.facets.map(f=>`<label>${f.label}<select data-f="${id}" data-k="${f.key}" id="${id}-${f.key}"></select></label>`).join('')}${cfg.search?`<label class="grow">${cfg.search.label}<input type="search" data-f="${id}" data-k="q" value="${esc(st.q||'')}" placeholder="${esc(cfg.search.ph)}" autocomplete="off"></label>`:''}</form><div id="${id}-res"></div>`}
function runFilter(id){const cfg=REG[id],st=FS[id];if(!cfg||!document.getElementById(id))return;
  const pass=(x,ex)=>Object.entries(cfg.preds).every(([k,f])=>k===ex||!st[k]||f(x,st[k]));
  for(const f of cfg.facets)facetFill(id+'-'+f.key,cfg.items,pass,f.key,f.opts(),st[f.key]||'');
  const rows=cfg.items.filter(x=>pass(x,null));cfg._rows=rows;$('#'+id+'-res').innerHTML=fixLinks(cfg.render(rows,st._lim,id));}
const qMatch=q=>{q=q.trim().toLowerCase();return m=>m.o.toLowerCase().includes(q)||m.n.toLowerCase().includes(q)||m.d.includes(q)||fds(m.d).toLowerCase().includes(q)||(m.lu||[]).some(l=>P[l[0]].n.toLowerCase().includes(q))||(m.ev||[]).some(e=>(e.p||'').toLowerCase().includes(q))};
/* bronnen per wedstrijd (data.json → bronnenlijst / broncontrole); regel: twee onafhankelijke bronnen, amateurtijd één */
const bcU=m=>(m.broncontrole||{}).uitslag||0;const bcV=m=>(m.broncontrole||{}).verschillen||0;
function bronnenPanel(m){const L=m.bronnenlijst||[];if(!L.length)return '';const bc=m.broncontrole||{};const am=!!m.am;
  const n=k=>bc[k]||0;const nodig=am?1:2;
  const chip=(k,l)=>{if(!(k in bc)&&!(k==='uitslag'))return '';const v=n(k);const ok=v>=nodig;return `<li class="bcchip ${ok?'ok':v?'half':'geen'}"><span aria-hidden="true">${ok?'✓':v?'!':'–'}</span> ${l}: ${v?`${v} bron${v>1?'nen':''}`:'geen telling'}</li>`};
  const veld=L.filter(b=>!b.beoordeling).flatMap(b=>b.verschillen||[]).length;const beo=L.filter(b=>b.beoordeling&&(b.verschillen||[]).length);
  const naam=b=>{const l=b.link||'';if(/^beeld:/.test(l))return `<button type="button" class="linkbtn" data-beeld="${esc(l.slice(6))}">${esc(b.naam)}</button>`;
    return /^https?:/.test(l)?`<a href="${esc(l)}" rel="noopener" target="_blank">${esc(b.naam)} ↗</a>`:esc(b.naam)};
  const alleen=(bc.alleen_clubarchief||[]);
  return `<div class="panel bronnen"><h2>Bronnen</h2>
  <ul class="bcchips">${chip('uitslag','Uitslag')}${chip('doelpunten','Doelpunten')}${chip('opstelling','Opstelling')}</ul>
  ${veld?`<div class="bcverschil"><h3>Verschillen tussen bronnen</h3><ul>${L.filter(b=>!b.beoordeling&&(b.verschillen||[]).length).map(b=>b.verschillen.map(v=>`<li><b>${esc(b.naam)}:</b> ${esc(v)}</li>`).join('')).join('')}</ul><p class="small muted">Tussen haakjes staat wat deze site nu toont.</p></div>`:''}
  ${beo.length?`<div class="bcbeoordeeld"><h3>Uitgezochte verschillen</h3>${beo.map(b=>`<p><b>${esc(b.naam)}:</b> <s>${b.verschillen.map(esc).join('; ')}</s><br><span class="small">${esc(b.beoordeling)}</span></p>`).join('')}</div>`:''}
  <ul class="bronlijst">${L.map(b=>`<li><span class="bnaam">${naam(b)}</span>${(b.velden||[]).length?`<span class="small muted"> · ${esc(b.velden.join(', '))}</span>`:''}${b.notitie?`<br><span class="small">${esc(b.notitie)}</span>`:''}</li>`).join('')}</ul>
  ${alleen.length?`<p class="small muted">Nog alleen uit het clubarchief: ${esc(alleen.join(', '))}. Een tweede bron wordt nog gezocht.</p>`:''}
  <p class="small muted">${am?'Amateurtijd: één bron is genoeg.':'Een gegeven telt als bevestigd bij twee onafhankelijke bronnen.'}</p></div>`}
const matchPreds={bc:(m,v)=>v==='v'?bcV(m)>0:v==='1'?bcU(m)<2:v==='2'?bcU(m)>=2:true,s:(m,v)=>m.s===v,c:(m,v)=>v==='O'?m.cnt:v==='A'?!!m.am:(m.c===v&&!m.am),h:(m,v)=>String(m.h)===v,r:(m,v)=>m.res===v,o:(m,v)=>m.o===v,tr:(m,v)=>m.tr===v,q:(m,v)=>qMatch(v)(m)};
const F={
  c:items=>({key:'c',label:'Soort',opts:()=>[['','Alle soorten'],['O','Alle officiële (betaald voetbal)',m=>m.cnt],...(items.some(m=>m.am)?[['A','Amateurduels',m=>m.am]]:[]),...['C','B','P','E','V','X'].filter(k=>items.some(m=>m.c===k&&!m.am)).map(k=>[k,D.types[k],m=>m.c===k&&!m.am])]}),
  h:()=>({key:'h',label:'Thuis/uit',opts:()=>[['','Thuis en uit'],['1','Thuis',m=>m.h],['0','Uit',m=>!m.h]]}),
  bc:()=>({key:'bc',label:'Bronnen',opts:()=>[['','Alle wedstrijden'],['v','Met verschillen tussen bronnen',m=>bcV(m)>0],['1','Uitslag nog niet door twee bronnen bevestigd',m=>bcU(m)<2],['2','Uitslag door twee of meer bronnen bevestigd',m=>bcU(m)>=2]]}),
  r:()=>({key:'r',label:'Resultaat',opts:()=>[['','Alle resultaten'],['W','Winst',m=>m.res==='W'],['G','Gelijk',m=>m.res==='G'],['V','Verlies',m=>m.res==='V']]}),
  s:items=>({key:'s',label:'Seizoen',opts:()=>[['','Alle seizoenen'],...[...new Set(items.map(m=>m.s))].sort().reverse().map(s=>[s,s,m=>m.s===s])]}),
  tr:items=>({key:'tr',label:'Trainer',opts:()=>[['','Alle trainers'],...trainersOf(items).map(t=>[t,t,m=>m.tr===t])]}),
};
function matchFilter(id,items,o={}){const facets=[...(o.season?[F.s(items)]:[]),F.c(items),...(o.tr&&trainersOf(items).length>1?[F.tr(items)]:[]),F.h(),F.r(),...(o.bron?[F.bc()]:[])];
  return filterBlock(id,{key:o.key||id,label:'Wedstrijden filteren',items,preds:matchPreds,facets,search:{label:'Zoek tegenstander of speler',ph:o.ph||'bijv. Roda of Graef'},lim:o.lim||300,
    render:(rows,lim,fid)=>{const list=o.newest?[...rows].reverse():rows;return matchTable(list,{lim,more:fid,tr:o.tr&&trainersOf(items).length>1})+summary(rows)}})}

/* ---------- HOME ---------- */
function pHome(){
  const hc=homeCalc();const {W,seasons,H,curS,cm,tot}=hc;
  const wkList=hc.wk.slice(0,8).sort((a,b)=>a.m.md<b.m.md?-1:a.m.md>b.m.md?1:a.m.y-b.m.y).map(({m,ago})=>`<li><span class="yr">${m.y}</span><span>${mlink(m)}<br><span class="muted small">${fds(m.d).replace(/ \d{4}$/,'')} · ${esc(tname(m))}</span></span><span class="r">${ROUND(ago)?`<span class="tag">${ago} jaar</span> `:''}<span class="score">${sc(m)}</span></span></li>`).join('');
  const bornList=hc.born.slice(0,8).map(({p,yrs})=>`<li><span class="yr">${p.b.slice(0,4)}</span><span>${plink(p)}<br><span class="muted small">geboren ${fds(p.b).replace(/ \d{4}$/,'')} · ${p.apps} duels, ${p.g} goals</span></span><span class="r">${ROUND(yrs)?`<span class="tag">${yrs} jaar</span>`:`<span class="muted small">${yrs} jaar</span>`}</span></li>`).join('');
  const jubList=hc.jubU.map(j=>`<li><span class="yr sm">${j.d.getDate()} ${MON[j.d.getMonth()]}</span><span>${j.link?j.link+'<br>':''}<span class="muted small">${esc(j.txt)}</span></span><span class="r"><span class="tag">${j.ago} jaar</span></span></li>`).join('');
  const ms=milestones();
  const msPanel=ms.fx.length?(()=>{const f=ms.fx[0];const o=O.find(x=>x.o===f.o);return `<div class="panel"><h2>Mijlpalen in aantocht</h2><p class="kicker">Volgende wedstrijd: ${fd(f.d)}${f.t?' '+f.t:''} · ${esc(f.n)}${f.note?' ('+esc(f.note)+')':''}${o?` · ${o.n} eerdere duels (${o.W}-${o.G}-${o.V})`:''}</p>${ms.items.length?`<ul class="list">${ms.items.slice(0,10).map(i=>`<li class="two"><span class="tag">${i.tag}</span><span>${i.txt}</span></li>`).join('')}</ul>`:'<p class="muted">Geen ronde mijlpalen binnen bereik.</p>'}<p class="small muted">Stand na ${fds(ms.last.d)} (${esc(ms.last.n)} ${sc(ms.last)}).</p></div>`})():'';
  const last=[...M].filter(m=>m.gf!=null).slice(-5).reverse();
  const band=seasons.map(s=>{const h=H[s.lv]||.5;const star=s.lab==='Kampioen'||s.lab==='Bekerwinnaar'?'★':(s.lab||'').includes('Promotie')?'▲':'';const p=tpos(s.s);
    const lab=`${s.s}, ${s.lv||'niveau onbekend'}${p?', '+p.p+'e van '+p.n:''}${s.lab?', '+s.lab.replace(/\|/g,', '):''}, ${s.W} gewonnen ${s.G} gelijk ${s.V} verloren`;
    return `<a href="${U.season(s.s)}" class="${s.s===curS?'cur':''}" style="height:${h*100}%" aria-label="${esc(lab)}" title="${esc(lab)}">${star?`<span class="star" aria-hidden="true">${star}</span>`:''}</a>`}).join('');
  return `<h1 class="sr">Historie VVV-Venlo</h1>${nextMatch()}
  <section class="sec wrap grid2">
   <div class="panel"><h2>Laatste uitslagen</h2><ul class="list">${last.map(m=>`<li class="${m.fr?'fr':''}"><span class="clubcell">${badge(m.o)}</span><span>${mlink(m)}<br><span class="muted small">${fds(m.d)} · ${esc(tname(m))}</span></span><span class="r"><span class="score">${sc(m)}</span> ${m.res?resPill(m):''}</span></li>`).join('')}</ul></div>
   <div class="panel"><h2>Deze week in de historie</h2><p class="kicker">Week ${W.wk} · ${W.days[0].getDate()} ${MON[W.days[0].getMonth()]} – ${W.days[6].getDate()} ${MON[W.days[6].getMonth()]} ${W.year}</p>${wkList?`<ul class="list">${wkList}</ul>`:'<p class="muted">Geen officiële wedstrijden op deze kalenderdagen.</p>'}
    <h3>Jarig deze week</h3>${bornList?`<ul class="list">${bornList}</ul>`:'<p class="muted">Geen (oud-)spelers met een verjaardag deze week.</p>'}</div>
  </section>
  <section class="sec wrap grid2">
   <div class="panel"><h2>Weetjes van de week</h2><div class="facts">${hc.pick.map(f=>`<div class="fact"><b>${f[0]}</b><span>${f[1]}</span></div>`).join('')}</div><p class="small muted">De volgende officiële wedstrijd is nummer ${nf(hc.nextNo)}. Doelpunt nummer ${nf(hc.nextGoal)} komt over ${hc.nextGoal-tot.gf} goals.</p></div>
   <div class="stack">${msPanel}<div class="panel"><h2>Komende jubilea</h2><p class="kicker">Komende 8 weken · club, huidige selectie en trainer</p>${jubList?`<ul class="list">${jubList}</ul>`:'<p class="muted">Geen ronde jubilea in de komende weken.</p>'}</div></div>
  </section>
  <section class="sec wrap"><div class="panel"><h2>${seasons.length} seizoenen betaald voetbal</h2><p>Alle ${nf(cm.length)} officiële wedstrijden van ${esc(FIRST.s)} tot nu, met opstellingen, doelpunten en toeschouwers, plus ${nf(M.filter(m=>m.fr).length)} oefenduels. ${tot.W} gewonnen, ${tot.G} gelijk, ${tot.V} verloren, ${nf(tot.gf)} doelpunten.</p>
   <div class="seasonband" style="--n:${seasons.length}">${band}</div><div class="bandaxis"><span>${esc(seasons[0].s)}</span><span>${esc(curS)}</span></div>
   <p class="legend small"><span><i style="height:14px"></i> Eredivisie</span> <span><i style="height:9px"></i> Eerste Divisie</span> <span><i style="height:5px"></i> Tweede Divisie</span> <span>★ titel of beker</span> <span>▲ promotie</span></p></div></section>`;
}

/* ---------- SEIZOENEN ---------- */
const allSeasons=()=>[...new Set([...Object.keys(S),...Object.keys((D.squads&&D.squads.s)||{}),...Object.keys(D.tables||{}),...M.map(m=>m.s)])].sort();
function pSeizoenen(){
  const ks=allSeasons().reverse();
  return head('Seizoenen',`${ks.length} seizoenen sinds de invoering van het betaald voetbal. Kies een seizoen voor de stand, alle wedstrijden en de selectie.`)+`<section class="sec wrap"><div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col">Niveau</th><th scope="col" class="n">Plek</th><th scope="col" class="hide-s"></th><th scope="col" class="n">W-G-V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="hide-s">Trainer(s)</th></tr></thead><tbody>${ks.map(k=>{const s=S[k];const p=tpos(k);return `<tr data-href="${U.season(k)}"><td class="nw"><a href="${U.season(k)}">${esc(k)}</a>${delenVan(k)?` <span class="tag k">${[...new Set(delenVan(k).map(x=>x.bond))].map(esc).join(' + ')}</span>`:''}${isAmS(k)?' <span class="tag k">amateur</span>':''}</td><td class="small">${esc(lvS(k))}</td><td class="n">${p?`<b>${p.p}</b><span class="muted small">/${p.n}</span>`:''}</td><td class="hide-s">${labTags((s&&s.lab)||D.labels[k])}</td><td class="n">${s&&s.n?`${s.W}-${s.G}-${s.V}`:(()=>{const a=wgvA(M.filter(m=>m.s===k));return a.n?`<span class="muted" title="amateurduels">${a.W}-${a.G}-${a.V}</span>`:''})()}</td><td class="n hide-s">${s&&s.n?`${s.gf}-${s.ga}`:''}</td><td class="small hide-s">${s?trainersOf(s.ms).map(esc).join(', '):''}</td></tr>`}).join('')}</tbody></table></div></section>`;
}
const lvS=sn=>(S[sn]&&S[sn].lv)||D.levels[sn]||((D.tables||{})[sn]&&D.tables[sn].competitie)||'';
const isAmS=sn=>!!((D.tables||{})[sn]&&D.tables[sn].amateur)||(!S[sn]&&M.some(m=>m.s===sn&&m.am));
function seasonTop(s){const g=new Map();for(const m of s.ms){for(const l of m.lu||[])if(l[2])g.set(l[0],(g.get(l[0])||0)+l[2]);if(!(m.lu||[]).length&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null&&e.f!=='ed')g.set(e.i,(g.get(e.i)||0)+1)}const t=[...g].sort((a,b)=>b[1]-a[1])[0];return t?{p:P[t[0]],g:t[1]}:null}
/* puntensysteem afleiden uit de stand zelf: kloppen de punten (meestal) met 2×W+G, dan het tweepuntensysteem
   (in de data: 1954-1955 t/m 1994-1995); rijen met puntaftrek wijken af en tellen niet mee */
function puntenSys(rows){let a=0,b=0;for(const r of rows||[]){const p=parseInt(r[8]),w=+r[3],g=+r[4];if(isNaN(p)||isNaN(w))continue;if(p===2*w+g)a++;if(p===3*w+g)b++}return a>b?2:b>a?3:0}
const puntenNoot=rows=>puntenSys(rows)===2?'<p class="small ptnoot"><b>Tweepuntensysteem:</b> 2 punten voor een overwinning, 1 voor een gelijkspel.</p>':'';
function standTable(sn){const t=(D.tables||{})[sn];if(!t)return '';const cur=sn===CURS()&&tpos(sn)&&tpos(sn).cur;const rnd=Math.max(...t.rows.map(r=>+r[2]||0));
  return `<section class="sec"><h2>${cur?`Tussenstand na speelronde ${rnd}`:'Eindstand'} ${esc(D.levels[sn]||t.competitie||'')}</h2><div class="scroll"><table class="stand"><thead><tr><th scope="col" class="n">#</th><th scope="col">Club</th><th scope="col" class="n">Gs</th><th scope="col" class="n">W</th><th scope="col" class="n">G</th><th scope="col" class="n">V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="n">Ptn</th></tr></thead><tbody>${t.rows.map(r=>`<tr${r[9]?' class="me"':''}><td class="n">${esc(r[0]||'–')}</td><td><span class="clubcell">${badge(r[1])}${r[9]?`<b>${esc(r[1])}</b>`:OBY[r[1]]?clink(r[1]):esc(r[1])}</span></td><td class="n">${r[2]}</td><td class="n">${r[3]}</td><td class="n">${r[4]}</td><td class="n">${r[5]}</td><td class="n hide-s">${r[6]}-${r[7]}</td><td class="n"><b>${esc(r[8])}</b></td></tr>`).join('')}</tbody></table></div>${puntenNoot(t.rows)}${t.amateur?'<p class="small muted">Amateurcompetitie: telt niet mee in de statistieken van het betaald voetbal.</p>':''}${t.src?`<p class="small muted">Stand: ${esc(t.src)}</p>`:''}</section>`}
/* hoofdfoto van een seizoen: eerste teamfoto (hoofdbeeld eerst), anders het eerste beeld dat geen audio/video is; de rest staat in de galerij */
const HTF={};function hoofdTeamfoto(sn){if(!(sn in HTF)){const tf=beeldenVan('seizoen',sn);HTF[sn]=tf.find(b=>b.soort==='teamfoto')||tf.find(b=>!isMedia(b))||null}return HTF[sn]}
function teamFoto(sn){const main=hoofdTeamfoto(sn);if(!main)return '';
  return `<section class="sec">${fig(main,'teamfoto')}</section>`}
/* ---------- seizoen in delen (seizoen_delen: alleen 1954-1955, NBVB = Sportclub Venlo '54, KNVB = VVV) ---------- */
/* persoon zoeken op naam (voor selectieregels zonder i/id): eerst de slug, dan exacte naam; alleen bij één treffer */
const persoonOpNaam=n=>{if(!n)return null;if(PERS[slug(n)])return slug(n);const t=Object.values(PERS).filter(x=>x.n===n);return t.length===1?t[0].id:null};
const delenVan=sn=>{const d=(D.seizoen_delen||{})[sn];return d&&d.length?d:null};
const DEFDEEL='KNVB';
const deelLabel=y=>y.label||(y.fase?`${y.bond} (${y.fase.replace(/ \(afgebroken\)/,'')})`:y.bond);/* standaardkeuze: het deel van VVV zelf */
const Ud=(sn,dk,tab)=>'#/seizoen/'+sn+'/'+dk.toLowerCase()+(tab?'/'+tab:'');
const maandJ=d=>d?MON[+d.slice(5,7)-1]+' '+d.slice(0,4):'';
function pSeizoenDeel(sn,dk,tab){
  const dl=delenVan(sn);const x=dl.find(y=>y.deel===dk)||dl.find(y=>y.deel===DEFDEEL)||dl[0];dk=x.deel;
  const ids=new Set(x.wedstrijden||[]);const vanDeel=m=>x.ploeg==='VVV'?!m.ploeg:m.ploeg===x.ploeg;const all=M.filter(m=>m.s===sn&&vanDeel(m)&&(ids.has(m.wid)||ids.has(m.d)));const off=all.filter(m=>m.cnt);
  const isAm=x.amateur||(all.length&&all.every(m=>m.am));const t=isAm?wgvA(all):wgv(off),c=isAm?wgvA(all.filter(m=>m.c==='C')):wgv(off.filter(m=>m.c==='C'));const top=seasonTop({ms:off});
  const stand=x.stand==='tables'?(D.tables||{})[sn]:x.stand;const me=stand&&stand.rows&&stand.rows.find(r=>r[9]);
  const coaches=x.trainer?[x.trainer]:trainersOf(off);const s=S[sn]||{};
  const ks=allSeasons(),i=ks.indexOf(sn);
  const navL=k=>tab?U.sel(k):U.season(k);
  const nav=`<p class="seanav">${i>0?`<a href="${navL(ks[i-1])}" rel="prev">← ${ks[i-1]}</a>`:'<span></span>'}${i<ks.length-1?`<a href="${navL(ks[i+1])}" rel="next">${ks[i+1]} →</a>`:''}</p>`;
  const k=[kpi(t.n,isAm?'amateurduels (tellen apart)':'officiële duels'),kpi(`${t.W}-${t.G}-${t.V}`,`W-G-V · competitie ${c.W}-${c.G}-${c.V}`),kpi(`${t.gf}-${t.ga}`,'doelsaldo')];
  if(me)k.push(kpi(`${me[0]}e`,`van ${stand.rows.length} in de ${x.stand==="tables"?esc(s.lv||x.competitie):esc(x.bond)}`));
  const dpm=x.doelpuntenmakers&&Object.entries(x.doelpuntenmakers).sort((a,b)=>b[1]-a[1]);
  if(top&&top.g)k.push(kpi(top.g,`${esc(top.p.n)}, clubtopscorer`));else if(dpm&&dpm.length)k.push(kpi(dpm[0][1],`${esc(dpm[0][0])}, clubtopscorer`));
  const keuze=`<div class="deelkeuze" role="group" aria-label="Kies een deel van het seizoen">${dl.map(y=>`<a href="${Ud(sn,y.deel,tab)}"${y.deel===dk?' aria-current="page"':''}><b>${esc(deelLabel(y))}</b><span>${esc(y.ploeg)} · ${maandJ(y.van)} – ${maandJ(y.tot)}</span></a>`).join('')}</div>`;
  const sub=`${esc(x.ploeg)} · ${esc(x.bond)} · ${esc(x.competitie)} · ${fds(x.van)} – ${fds(x.tot)}${coaches.length?' · Trainer'+(coaches.length>1?'s':'')+': '+coaches.map(tlink).join(', '):''}`;
  let body='';
  if(tab==='selectie')body=deelSelectie(x);
  else body=`${stand?standBlock(stand,x.stand==='tables'?'Eindstand '+esc(s.lv||x.competitie):(/afgebroken/i.test(x.competitie)?'Stand bij het afbreken · ':'Eindstand ')+esc(x.competitie)):''}<section class="sec"><h2>Wedstrijden ${esc(x.bond)}</h2>${all.length?matchFilter('sf',all,{key:'s'+sn+dk,tr:1,lim:1000}):'<p class="muted">Geen wedstrijden.</p>'}</section>${dpm&&dpm.length?`<section class="sec"><h2>Doelpuntenmakers</h2><p class="small muted">Per wedstrijd onbekend; alleen het totaal over dit deel.</p><ol class="rank">${dpm.map(([n,g])=>`<li>${persoonOpNaam(n)?`<a href="${U.person(persoonOpNaam(n))}">${esc(n)}</a>`:esc(n)} <span class="muted">${g} goal${g>1?'s':''}</span></li>`).join('')}</ol></section>`:''}${seasonPlayers({ms:off})}${gallery(beeldenVan('seizoen',sn).filter(b=>b.id!==(hoofdTeamfoto(sn)||{}).id),'Beelden uit dit seizoen')}`;
  return `<section class="hero"><div class="wrap"><p class="crumb"><a href="#/seizoenen">Seizoenen</a></p><h1 tabindex="-1">Seizoen ${esc(sn)}</h1><p class="labels">${labTags(s.lab||D.labels[sn])}</p>${keuze}<p class="sub">${sub}</p>${x.notitie?`<p class="small">${esc(x.notitie)}</p>`:''}<div class="kpis">${k.join('')}</div>${nav}</div></section>
  <div class="wrap">${teamFoto(sn)}${tabs([[Ud(sn,dk,''),'Wedstrijden en stand',''],[Ud(sn,dk,'selectie'),'Selectie','selectie']],tab||'')}${body}</div>`;
}
function standBlock(t,title,noot){return `<section class="sec"><h2>${title}</h2><div class="scroll"><table class="stand"><thead><tr><th scope="col" class="n">#</th><th scope="col">Club</th><th scope="col" class="n">Gs</th><th scope="col" class="n">W</th><th scope="col" class="n">G</th><th scope="col" class="n">V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="n">Ptn</th></tr></thead><tbody>${t.rows.map(r=>`<tr${r[9]?' class="me"':''}><td class="n">${esc(r[0]||'–')}</td><td><span class="clubcell">${badge(r[1])}${r[9]?`<b>${esc(r[1])}</b>`:OBY[r[1]]?clink(r[1]):esc(r[1])}</span></td><td class="n">${r[2]}</td><td class="n">${r[3]}</td><td class="n">${r[4]}</td><td class="n">${r[5]}</td><td class="n hide-s">${r[6]}-${r[7]}</td><td class="n"><b>${esc(r[8])}</b></td></tr>`).join('')}</tbody></table></div>${noot!=null?noot:puntenNoot(t.rows)}${t.src?`<p class="small muted">Stand: ${esc(t.src)}</p>`:''}${t.notitie?`<p class="small muted">${esc(t.notitie)}</p>`:''}</section>`}
function deelSelectie(x){const rows=x.selectie||[];
  const card=r=>{const p=r.i!=null?P[r.i]:null;const id=(p&&p.id)||r.id||persoonOpNaam(r.naam);const f=id?beeldenVan('persoon',id).find(b=>!isMedia(b)):null;const n=(p&&p.n)||r.naam;const tag=id?'a':'div';
    return `<${tag} class="sq"${id?` href="${U.person(id)}"`:''}><span class="sq-img">${f?`<img loading="lazy" src="${esc(bsrc(f.thumb||f.bestand))}" alt="">`:`<span class="sq-ph" aria-hidden="true">${esc(n.split(' ').filter(w=>!TV.has(w.toLowerCase())).map(w=>w[0]).join('').slice(0,3))}</span>`}</span><b>${esc(n)}${p&&p.dd!=null?' †':''}</b><small>${r.officieel?`${r.officieel} officiële duel${r.officieel>1?'s':''}`:'geen officieel duel'}${r.goals?` · ${r.goals} goal${r.goals>1?'s':''}`:''}${r.oefen?` · ${r.oefen} oefenduel${r.oefen>1?'s':''}`:''}${r.notitie?`<br><em>${esc(r.notitie)}</em>`:''}</small></${tag}>`};
  const lines=[['K','Keepers'],['V','Verdedigers'],['M','Middenvelders'],['A','Aanvallers'],['','Positie onbekend']].map(([k,l])=>{const r=rows.filter(y=>(y.pos||'')===k);return r.length?`<h3 class="sqh">${l} <small class="muted">(${r.length})</small></h3><div class="sqgrid">${r.map(card).join('')}</div>`:''}).join('');
  return `<section class="sec"><h2>Selectie ${esc(x.ploeg)} (${esc(x.bond)})</h2><p class="small muted">Alle spelers die in dit deel van het seizoen voor ${esc(x.ploeg)} speelden. ${rows.length} spelers.${x.selectie_bron?' '+esc(x.selectie_bron):''}</p>${lines}</section>`}
function pSeizoen(sn,tab){
  if(!allSeasons().includes(sn))return notFound();
  const s=S[sn]||{s:sn,lv:D.levels[sn]||'',lab:D.labels[sn]||'',n:0,W:0,G:0,V:0,gf:0,ga:0,cW:0,cG:0,cV:0,att:[],ms:[]};
  const ks=allSeasons(),i=ks.indexOf(sn);const coaches=trainersOf(s.ms);const top=seasonTop(s);const p=tpos(sn);
  const z=ST.filter(x=>x.f==='Z'&&x.s.includes(sn));
  const NC=(D.nacompetitie||{})[sn];if(tab==='nacompetitie'&&!NC)tab='';const XC=(D.extra_competitie||{})[sn];if(tab==='extra'&&!XC)tab='';const PT=(D.periodetitels||{})[sn]||[];const sl=tab==='selectie';
  const nav=`<p class="seanav">${i>0?`<a href="${sl?U.sel(ks[i-1]):U.season(ks[i-1])}" rel="prev">← ${ks[i-1]}</a>`:'<span></span>'}${i<ks.length-1?`<a href="${sl?U.sel(ks[i+1]):U.season(ks[i+1])}" rel="next">${ks[i+1]} →</a>`:''}</p>`;
  const k=[kpi(s.n,'officiële duels'),kpi(`${s.W}-${s.G}-${s.V}`,`W-G-V · competitie ${s.cW}-${s.cG}-${s.cV}`),kpi(`${s.gf}-${s.ga}`,'doelsaldo')];
  if(p)k.push(kpi(`${p.p}e`,`${sn===CURS()&&p.cur?'nu, ':''}van ${p.n} in de ${esc(lvS(sn))}`));
  if(top&&top.g)k.push(kpi(top.g,`${esc(top.p.n)}, clubtopscorer`));
  const amS=wgvA(M.filter(m=>m.s===sn));if(!s.n)k.length=0;if(amS.n)k.push(kpi(amS.n,`amateurduel${amS.n>1?'s':''} (${amS.W}-${amS.G}-${amS.V}, ${amS.gf}-${amS.ga}) · tellen apart`));if(!s.n&&p)k.push(kpi(`${p.p}e`,`van ${p.n} in de ${esc(lvS(sn))}`));
  const cn=(D.clubnamen||[]).find(c=>(c.seizoenen||[]).includes(sn));
  const sub=`${cn?'Clubnaam: '+esc(cn.naam)+' · ':''}${isAmS(sn)?'Amateurtijd · ':''}${esc(lvS(sn))}${coaches.length?' · Trainer'+(coaches.length>1?'s':'')+': '+coaches.map(tlink).join(', '):''}${z.length?' · Voorzitter: '+z.map(slink).join(', '):''}`;
  let body='';
  if(tab==='selectie')body=selectieBody(sn);
  else if(tab==='nacompetitie')body=nacompBody(sn,NC);
  else if(tab==='extra')body=extraBody(sn,XC);
  else{const ncw=new Set([...(NC?NC.wedstrijden||[]:[]),...(XC?(XC.vvv||[]).map(x=>x.w).filter(Boolean):[])]);const all=M.filter(m=>m.s===sn&&!ncw.has(m.wid));
    body=`${periodeBlok(PT)}${standTable(sn)}<section class="sec"><h2>Wedstrijden</h2>${XC?`<p class="small muted">De duels in de ${esc(XC.naam||'extra competitie').replace(/^E/,'e')} staan onder <a href="${U.season(sn)}/extra">Extra competitie</a>.</p>`:''}${NC?`<p class="small muted">De duels van VVV in de ${esc(NC.naam||'nacompetitie').replace(/^N/,'n')} staan onder <a href="${U.season(sn)}/nacompetitie">Nacompetitie</a>.</p>`:''}${all.length?matchFilter('sf',all,{key:'s'+sn,tr:1,lim:1000}):'<p class="muted">'+(sn>=CURS()?'Nog geen wedstrijden gespeeld.':'Van dit seizoen zijn (nog) geen wedstrijden van VVV ingevoerd; alleen de eindstand.')+'</p>'}</section>${seasonPlayers(s)}${gallery(beeldenVan('seizoen',sn).filter(b=>b.id!==(hoofdTeamfoto(sn)||{}).id),'Beelden uit dit seizoen')}`}
  return `<section class="hero"><div class="wrap"><p class="crumb"><a href="#/seizoenen">Seizoenen</a></p><h1 tabindex="-1">Seizoen ${esc(sn)}</h1><p class="labels">${labTags(s.lab||D.labels[sn])}</p><p class="sub">${sub}</p><div class="kpis">${k.join('')}</div>${nav}</div></section>
  <div class="wrap">${teamFoto(sn)}${tabs([[U.season(sn),NC?'Competitie':'Wedstrijden en stand',''],...(NC?[[U.season(sn)+'/nacompetitie','Nacompetitie','nacompetitie']]:[]),...(XC?[[U.season(sn)+'/extra','Extra competitie','extra']]:[]),[U.sel(sn),'Selectie','selectie']],tab||'')}${body}</div>`;
}
/* nacompetitie in poulevorm (data.json → nacompetitie[seizoen]): per groep stand en uitslagen, finale alleen uitslagen */
function nacompBody(sn,NC){const ids=new Set(NC.wedstrijden||[]);const vvvM=M.filter(m=>ids.has(m.wid));
  const isV=c=>/^(VVV|FC VVV|VVV-Venlo|SC VVV '03)$/.test(c);
  const noot=NC.punten_winst===2?'<p class="small ptnoot"><b>Tweepuntensysteem:</b> 2 punten voor een overwinning, 1 voor een gelijkspel.</p>':'';
  const club=c=>`<span class="clubcell">${badge(c)}${isV(c)?`<b>${esc(c)}</b>`:OBY[c]?clink(c):esc(c)}</span>`;
  const vvvDuel=(g,u)=>{const v=isV(u[0])?0:isV(u[1])?1:-1;if(v<0)return null;const o=u[1-v];return (g.wedstrijden||[]).map(w=>MID[w]).find(m=>m&&m.o===o&&!!m.h===(v===0)&&m.gf===u[2+v]&&m.ga===u[3-v])||null};
  const groep=g=>{const ux=g.uitslagen||[];
    const tab=`<div class="scroll"><table class="ncuit"><thead><tr><th scope="col">Thuis</th><th scope="col" class="n">Uitslag</th><th scope="col">Uit</th></tr></thead><tbody>${ux.map(u=>{const m=vvvDuel(g,u);const sc2=`${u[2]}-${u[3]}`;return `<tr${m?` class="me" data-href="${U.match(m)}"`:''}><td>${club(u[0])}</td><td class="n score">${m?mlink(m,sc2):sc2}${m&&m.pen?` <span class="small">(${penSc(m)})</span>`:''}</td><td>${club(u[1])}</td></tr>`}).join('')}</tbody></table></div>`;
    return g.finale||!g.stand?`<section class="sec"><h2>${esc(g.naam)}</h2>${tab}</section>`:standBlock({...g.stand,rows:g.stand.rows},esc(g.naam),noot).replace(/<\/section>$/,`<h3>Uitslagen</h3>${tab}</section>`)};
  const per=NC.van&&NC.tot?`${fds(NC.van)} – ${fds(NC.tot)}`:'';
  return `<section class="sec"><h2>${esc(NC.naam||'Nacompetitie')}</h2>${NC.opzet?`<p>${esc(NC.opzet)}</p>`:''}${per?`<p class="small muted">Gespeeld ${per}.</p>`:''}${NC.notitie?`<p class="small muted">${esc(NC.notitie)}</p>`:''}</section>
  ${(NC.groepen||[]).map(groep).join('')}
  ${vvvM.length?`<section class="sec"><h2>Duels van VVV</h2>${matchFilter('sfnc',vvvM,{key:'nc'+sn,lim:100})}</section>`:''}
  ${(NC.bronnen||[]).length?`<p class="small muted">Bron: ${NC.bronnen.map(esc).join('; ')}. Standen berekend uit de uitslagen.</p>`:''}`}
/* periodetitels (data.json → periodetitels[seizoen]) */
const RANG=['','eerste','tweede','derde','vierde'];
function periodeBlok(PT){if(!PT.length)return '';return `<section class="sec"><div class="panel periode"><h2>Periodetitel${PT.length>1?'s':''}</h2>${PT.map(x=>{const w=x.beslist&&M.find(m=>m.d===x.beslist);return `<p><b>VVV won de ${RANG[x.periode]||x.periode+'e'} periode</b>${x.beslist?`, beslist op ${w?mlink(w,fds(x.beslist)):fds(x.beslist)}`:''}.${x.notitie?` ${esc(x.notitie)}`:''}</p>${(x.bronnen||[]).length?`<p class="small muted">Bron: ${x.bronnen.map(esc).join('; ')}</p>`:''}`}).join('')}</div></section>`}
/* extra (nood)competitie (data.json → extra_competitie[seizoen]); telt niet mee */
function extraBody(sn,X){const isV=c=>/VVV/.test(c);
  const vvv=(X.vvv||[]).map(x=>({...x,m:x.w&&MID[x.w]}));const wn=X.winnaar;
  return `<section class="sec"><h2>${esc(X.naam||'Extra competitie')}</h2>${X.periode?`<p class="small muted">${esc(X.periode)}</p>`:''}${X.uitleg?`<p>${esc(X.uitleg)}</p>`:''}
  ${X.telt_mee===false?`<p class="kader-tekst"><b>Telt niet mee:</b> deze duels staan niet in de officiële statistieken van VVV (geen jubilea, mijlpalen of records).</p>`:''}</section>
  ${wn?`<section class="sec"><div class="panel"><h2>Winnaar</h2><p><span class="clubcell">${badge(wn.club)}<b>${OBY[wn.club]?clink(wn.club):esc(wn.club)}</b></span>${wn.doelpunten!=null?` · ${wn.doelpunten} doelpunten`:''}${wn.duels?` in ${wn.duels} duels`:''}</p>${wn.notitie?`<p class="small">${esc(wn.notitie)}</p>`:''}${(wn.bronnen||[]).length?`<p class="small muted">Bron: ${wn.bronnen.map(esc).join('; ')}${wn.een_bron?' (één bron)':''}</p>`:''}</div></section>`:''}
  ${vvv.length?`<section class="sec"><h2>Duels van VVV</h2><div class="scroll"><table><thead><tr><th scope="col">Datum</th><th scope="col">Wedstrijd</th><th scope="col">Bijzonderheid</th></tr></thead><tbody>${vvv.map(x=>`<tr${x.m?` data-href="${U.match(x.m)}"`:''}><td class="small nw">${fds(x.d)}</td><td>${x.m?mlink(x.m,esc(x.uitslag||x.o)):esc(x.uitslag||x.o)}</td><td class="small">${esc(x.notitie||'')}</td></tr>`).join('')}</tbody></table></div></section>`:''}
  ${(X.programma||[]).length?`<section class="sec"><h2>Programma</h2><div class="scroll"><table class="ncuit"><thead><tr><th scope="col">Speeldag</th><th scope="col">Thuis</th><th scope="col" class="n">Uitslag</th><th scope="col">Uit</th></tr></thead><tbody>${X.programma.map(r=>`<tr${isV(r.thuis)||isV(r.uit)?' class="me"':''}><td class="small nw">${esc(r.datum||'')}</td><td><span class="clubcell">${badge(r.thuis)}${isV(r.thuis)?`<b>${esc(r.thuis)}</b>`:esc(r.thuis)}</span></td><td class="n score">${esc(r.uitslag||'–')}</td><td><span class="clubcell">${badge(r.uit)}${isV(r.uit)?`<b>${esc(r.uit)}</b>`:esc(r.uit)}</span>${r.notitie?`<br><span class="small muted">${esc(r.notitie)}</span>`:''}</td></tr>`).join('')}</tbody></table></div><p class="small muted">– = uitslag niet bekend.</p></section>`:''}
  ${(X.bronnen||[]).length?`<p class="small muted">Bronnen: ${X.bronnen.map(esc).join('; ')}.</p>`:''}`}
function seasonPlayers(s){const pl=new Map();const off=s.ms;
  for(const m of off){for(const l of m.lu||[]){const r=pl.get(l[0])||{p:P[l[0]],a:0,st:0,min:0,minK:0,g:0,y:0,r:0};r.a++;if(l[1])r.st++;if(l.mn!=null){r.min+=l.mn;r.minK++}r.g+=l[2];r.y+=l[3];r.r+=l[4];pl.set(l[0],r)}if(!(m.lu||[]).length&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null&&e.f!=='ed'){const r=pl.get(e.i)||{p:P[e.i],a:0,st:0,min:0,minK:0,g:0,y:0,r:0};r.g++;pl.set(e.i,r)}}
  const rows=[...pl.values()];if(!rows.length)return '';const noLu=off.filter(m=>!(m.lu||[]).length).length;SPROWS=rows;
  return `<section class="sec"><h2>Spelers in officiële duels</h2>${noLu?`<p class="small muted">Van ${noLu} officiële wedstrijd(en) is de opstelling niet bekend; doelpunten uit het scoreverloop tellen wel mee.</p>`:''}<p class="small muted">Sorteer met de kolomkoppen.</p><div id="spl">${spTable()}</div></section>`}
/* sorteerbare spelerstabel bij een seizoen */
let SPROWS=[],SPS={k:'a',d:-1};
function spTable(){const key={n:r=>r.p.n,a:r=>r.a,st:r=>r.st,min:r=>r.min,g:r=>r.g,y:r=>r.y,r:r=>r.r};
  const rows=[...SPROWS].sort((x,y)=>{const a=key[SPS.k](x),b=key[SPS.k](y);return ((a<b?-1:a>b?1:0)*SPS.d)||(y.a-x.a)||(y.g-x.g)||x.p.n.localeCompare(y.p.n)});
  const th=(k,l,c='n')=>`<th scope="col" class="${c}" aria-sort="${SPS.k===k?(SPS.d<0?'descending':'ascending'):'none'}"><button type="button" class="sortbtn" data-ssort="${k}">${l}${SPS.k===k?(SPS.d<0?' ↓':' ↑'):''}</button></th>`;
  return `<div class="scroll"><table><thead><tr>${th('n','Speler','')}${th('a','Duels')}${th('st','Basis','n hide-s')}${th('min','Minuten','n hide-s')}${th('g','Goals')}${th('y','Geel')}${th('r','Rood')}</tr></thead><tbody>${rows.map(r=>`<tr><td>${plink(r.p)}</td><td class="n">${r.a}</td><td class="n hide-s">${r.st}</td><td class="n hide-s">${r.minK?nf(r.min)+(r.minK<r.a?'*':''):''}</td><td class="n">${r.g||''}</td><td class="n">${r.y||''}</td><td class="n">${r.r||''}</td></tr>`).join('')}</tbody></table></div>`}
function selectieBody(sn){const sq=squadFor(sn);const isCur=sn===(D.squads&&D.squads.cur);
  /* huidig seizoen: wie niet (meer) op de officiële selectielijst staat (D.squad.p) is vertrokken, ook als de data
     hem via de opstelling aan squads.s heeft toegevoegd (veld via) */
  if(isCur&&D.squad&&D.squad.p&&D.squad.p.length){const off=new Set(D.squad.p.map(q=>q.i));for(const x of sq.rows)if(!off.has(x.i))x.gone=1}
  const card=x=>{const p=P[x.i];if(!p)return '';const f=beeldenVan('persoon',p.id).find(b=>!isMedia(b));
    return `<a class="sq${x.gone?' gone':''}" href="${U.person(p.id)}"><span class="sq-img">${f?`<img loading="lazy" src="${esc(bsrc(f.thumb||f.bestand))}" alt="">`:`<span class="sq-ph" aria-hidden="true">${esc(p.n.split(' ').filter(w=>!TV.has(w.toLowerCase())).map(w=>w[0]).join('').slice(0,3))}</span>`}${x.nr?`<span class="sq-nr"><span class="sr">rugnummer </span>${esc(x.nr)}</span>`:''}</span><b>${esc(p.n)}${p.dd!=null?' †':''}</b><small>${x.a?`${x.a} duel${x.a>1?'s':''}${x.g?` · ${x.g} goal${x.g>1?'s':''}`:''}`:(isCur?'nog geen officieel duel':'geen officieel duel dit seizoen')}${x.gone&&isCur?' · vertrokken':''}</small></a>`};
  const lines=[['K','Keepers'],['V','Verdedigers'],['M','Middenvelders'],['A','Aanvallers'],['','Positie onbekend']].map(([k,l])=>{const r=sq.rows.filter(x=>!x.gone&&((sq.official?x.pos:P[x.i]&&P[x.i].pos)||'')===k);return r.length?`<h3 class="sqh">${l} <small class="muted">(${r.length})</small></h3><div class="sqgrid">${r.map(card).join('')}</div>`:''}).join('');
  const gone=sq.rows.filter(x=>x.gone);
  return `<section class="sec"><h2>Selectie ${esc(sn)}</h2><p class="small muted">${sq.official?(isCur?'De officiële selectie per linie, met rugnummers. Spelers die dit seizoen speelden maar niet meer in de selectie staan, staan onder ‘Vertrokken’.':'De selectie per linie, aangevuld met alle spelers die dit seizoen een officieel duel speelden.'):'Van dit seizoen is geen officiële selectielijst ingevoerd; hier staan alle spelers die in een officieel duel speelden.'} ${sq.rows.length} spelers.</p>${lines}${gone.length&&isCur?`<h3 class="sqh">Vertrokken <small class="muted">(${gone.length})</small></h3><div class="sqgrid">${gone.map(card).join('')}</div>`:''}${sq.official?`<p class="small muted">Bron selectie: ${isCur?esc(D.squad.src):esc(((D.squads&&D.squads.srcs)||{})[sn]||'ESPN')}. Posities: voetbal.com.</p>`:''}</section>`}

/* ---------- WEDSTRIJDEN ---------- */
function pWedstrijden(){return head('Wedstrijden',`Alle ${nf(M.length)} wedstrijden, nieuwste eerst. De keuzes tonen tussen haakjes hoeveel wedstrijden er overblijven.`)+`<section class="sec wrap">${matchFilter('mf',M,{season:1,newest:1,bron:1,ph:'bijv. Roda, Graef of 1959'})}</section>`}

/* ---------- WEDSTRIJD ---------- */
const mnum=x=>{const a=String(x||'').match(/(\d+)(?:\+(\d+))?/);return a?+a[1]+(a[2]?+a[2]/100:0):999};
const cardTxt=k=>k==='r'?'rode kaart':k==='yr'?'tweede gele kaart (rood)':'gele kaart';
const cardIco=k=>`<i class="card ${k==='r'?'r':k==='yr'?'yr':'y'}" aria-hidden="true"></i>`;
/* stadion (data.json: m.st → stadions[id] = {naam, plaats, namen:[{naam,van,tot}]}); naam die gold op de wedstrijddatum.
   van/tot mogen een jaar, maand of datum zijn. Ontbreekt st, dan wordt de regel weggelaten (onbekend). */
const inPer=(d,van,tot)=>(!van||d.slice(0,String(van).length)>=String(van))&&(!tot||d.slice(0,String(tot).length)<=String(tot));
function stadionOp(m){const x=m.st&&D.stadions&&D.stadions[m.st];if(!x)return '';const nm=(x.namen||[]).find(n=>inPer(m.d,n.van,n.tot));
  return esc((nm&&nm.naam)||x.naam||m.st)+(x.plaats?', '+esc(x.plaats):'')}
function penSerie(m,home,away){if(!m.pen)return '';const pv=m.pv;
  const res=`<p>${penWin(m)?'VVV wint':'VVV verliest'} de strafschoppenserie: <b class="ts">${esc(home)} ${penSc(m)} ${esc(away)}</b>.${m.res&&m.res!=='G'?' De wedstrijd zelf eindigde '+sc(m)+'; de serie volgde op de tweede wedstrijd van het tweeluik.':''}</p>`;
  if(!pv)return `<h2>Strafschoppen</h2>${res}<p class="small muted">Nemers en volgorde onbekend.</p>`;
  const who=x=>{const l=(m.lu||[]).find(l=>P[l[0]].n===x.p);return l?plink(P[l[0]]):esc(x.p)};
  const uit=x=>x.r?'<span class="pk ok"><span aria-hidden="true">✓</span> benut</span>':`<span class="pk mis"><span aria-hidden="true">✕</span> ${esc(x.hoe||'gemist')}</span>`;
  const V=pv.vvv||[],T=pv.tegen||[];const hS=m.h?V:T,aS=m.h?T:V;const hV=!!m.h;
  let rows=[];
  if(pv.begin){const first=pv.begin==='vvv'?V:T,second=pv.begin==='vvv'?T:V;const fV=pv.begin==='vvv';let a=0,b=0;
    for(let i=0;i<Math.max(first.length,second.length);i++){for(const [list,isV] of [[first,fV],[second,!fV]]){const x=list[i];if(!x)continue;if(x.r){if(isV)a++;else b++}
      const sv=hV?[a,b]:[b,a];const side=(isV===hV)?'home':'away';const c=`${who(x)} ${uit(x)}`;rows.push(`<li class="${side}${isV?' vvv':''}"><span class="t-m">${sv[0]}-${sv[1]}</span><span class="t-h">${side==='home'?c:''}</span><span class="t-a">${side==='away'?c:''}</span></li>`)}}}
  else for(let i=0;i<Math.max(hS.length,aS.length);i++){const h=hS[i],a=aS[i];rows.push(`<li><span class="t-m">${i+1}</span><span class="t-h">${h?who(h)+' '+uit(h):''}</span><span class="t-a">${a?who(a)+' '+uit(a):''}</span></li>`)}
  return `<h2>Strafschoppenserie</h2>${res}<ol class="tl pen" aria-label="Strafschoppenserie">${rows.join('')}</ol>${pv.begin?'':'<p class="small muted">Volgorde tussen de ploegen onbekend; per ploeg in volgorde van nemen.</p>'}`}
function pWedstrijd(wid){
  const m=MID[wid];if(!m)return notFound();const id=m.id;
  if(!m.cnt&&(m.lu||[]).length&&m.len==null)mins(m); // minuten ook tonen bij oefenduels (prep slaat ze over; telt nergens mee)
  const vvvName=m.n.split(' - ')[m.h?0:1];const home=m.h?vvvName:m.opp,away=m.h?m.opp:vvvName;
  const vSide=m.h?'home':'away';const sideOf=e=>e.v?vSide:(vSide==='home'?'away':'home');
  const evs=m.ev||[],cds=m.cd||[],mps=m.mp||[];
  const who=e=>e.i!=null?plink(P[e.i]):esc(e.p||'onbekend');const whoT=e=>e.i!=null?P[e.i].n:(e.p||'onbekend');
  const glab=e=>`${e.f==='pen'?' <span class="tagx">strafschop</span>':''}${e.f==='ed'?' <span class="tagx">eigen doelpunt</span>':''}`;
  const scorers=side=>{const l=evs.filter(e=>sideOf(e)===side);return l.length?`<ul class="scorers">${l.map(e=>`<li>${who(e)}${e.f==='pen'?' (str.)':''}${e.f==='ed'?' (e.d.)':''} <span class="muted">${e.m?esc(e.m)+"'":''}</span></li>`).join('')}</ul>`:''};
  const mpTxt=e=>e.k==='s'?'strafschop gestopt':'strafschop gemist';
  const ht=htOf(m);
  /* tijdbalk */
  const hasMin=[...evs,...cds,...mps].some(e=>/^\d/.test(e.m||''));
  const maxMin=Math.max(90,...evs.map(e=>parseInt(e.m)||0),...cds.map(e=>parseInt(e.m)||0),m.note&&/n\.v|verl/i.test(m.note)?120:0)>90?120:90;
  const pos=s=>{const a=String(s).match(/(\d+)(?:\+(\d+))?/);return Math.min(100,((+a[1])+(a[2]?Math.min(+a[2],9)/10:0))/maxMin*100)};
  const marks=[];
  for(const e of evs)if(parseInt(e.m))marks.push({x:pos(e.m),side:sideOf(e),cls:'goal'+(e.v?' vvv':'')+(e.f==='ed'?' og':''),inner:`<b>${e.s?e.s[0]+'-'+e.s[1]:''}</b>`,tip:`${e.m}' ${whoT(e)}${e.f==='pen'?' (strafschop)':''}${e.f==='ed'?' (eigen doelpunt)':''}${e.s?' · '+e.s[0]+'-'+e.s[1]:''}`});
  for(const c of cds)if(parseInt(c.m))marks.push({x:pos(c.m),side:sideOf(c),cls:'crd k-'+c.k,inner:'',tip:`${c.m}' ${cardTxt(c.k)}: ${whoT(c)}`});
  for(const c of mps)if(parseInt(c.m))marks.push({x:pos(c.m),side:sideOf(c),cls:'mp',inner:'<span aria-hidden="true">✕</span><em>gemist</em>',tip:`${c.m}' ${mpTxt(c)}: ${whoT(c)}`});
  marks.sort((a,b)=>a.x-b.x);const lanes={home:[],away:[]};
  for(const k of marks){const L=lanes[k.side];let ln=0;while(L[ln]!=null&&k.x-L[ln]<4.5)ln++;L[ln]=k.x;k.ln=Math.min(ln,3)}
  const track=hasMin?`<div class="trackwrap"><div class="track" style="--lh:${Math.max(1,...marks.filter(k=>k.side==='home').map(k=>k.ln+1))};--la:${Math.max(1,...marks.filter(k=>k.side==='away').map(k=>k.ln+1))}"><span class="tlab home">${esc(home)}</span><span class="tlab away">${esc(away)}</span><div class="line"></div>${[0,45,90,...(maxMin>90?[120]:[])].map(x=>`<span class="tick" style="left:${x/maxMin*100}%">${x}'</span>`).join('')}${marks.map(k=>`<span class="mk ${k.side} ${k.cls}" style="left:${k.x}%;--ln:${k.ln}" tabindex="0" role="img" aria-label="${esc(k.tip)}" data-tip="${esc(k.tip)}">${k.inner}</span>`).join('')}</div><p class="small muted tlegend"><span class="mk goal demo"></span> doelpunt · <i class="card y"></i> geel · <i class="card yr"></i> tweede geel · <i class="card r"></i> rood · <span class="mk mp demo"><span aria-hidden="true">✕</span></span> strafschop gemist of gestopt</p></div>`:'';
  /* scoreverloop in tekst */
  const rows=[...evs.map((e,ix)=>({t:'g',e,ix,mn:mnum(e.m)})),...cds.map((e,ix)=>({t:'c',e,ix:100+ix,mn:mnum(e.m)})),...mps.map((e,ix)=>({t:'p',e,ix:200+ix,mn:mnum(e.m)}))];
  if(cds.length||mps.length)rows.sort((a,b)=>a.mn-b.mn||a.ix-b.ix);
  const trow=r=>{const e=r.e,side=sideOf(e);let c;
    if(r.t==='g')c=`<span class="ball" aria-hidden="true">⚽</span> ${who(e)}${glab(e)}${e.s?` <b class="ts">${e.s[0]}-${e.s[1]}</b>`:''}`;
    else if(r.t==='p')c=`<span class="tagx mpx">✕ ${mpTxt(e)}</span> ${who(e)}`;
    else c=`${cardIco(e.k)}<span class="sr">${cardTxt(e.k)}</span> ${who(e)}`;
    return `<li class="${side}${r.t==='g'&&e.v?' vvv':''}"><span class="t-m">${e.m?esc(e.m)+"'":'–'}</span><span class="t-h">${side==='home'?c:''}</span><span class="t-a">${side==='away'?c:''}</span></li>`};
  const timeline=rows.length?`<ol class="tl" aria-label="Scoreverloop">${rows.map(trow).join('')}</ol>`:(m.raw?`<p>${esc(m.raw)}</p><p class="muted small">Minuten en tussenstanden onbekend.</p>`:(m.gf===0&&m.ga===0?'<p class="muted">Geen doelpunten.</p>':'<p class="muted">Doelpuntenmakers onbekend.</p>'));
  /* opstelling */
  const cardBy={};for(const c of cds)if(c.v&&c.i!=null)(cardBy[c.i]=cardBy[c.i]||[]).push(c);
  const pcards=l=>{const cs=cardBy[l[0]];if(cs&&cs.length)return cs.map(c=>`${cardIco(c.k)}<span class="sr">${cardTxt(c.k)}</span><span class="cmin">${c.m?esc(c.m)+"'":''}</span>`).join('');return `${l[3]?`<i class="card ${l[3]>1?'yr':'y'}" aria-hidden="true"></i><span class="sr">${l[3]>1?'twee keer geel':'geel'}</span>`:''}${l[4]?'<i class="card r" aria-hidden="true"></i><span class="sr">rood</span>':''}`};
  const balls=l=>l[2]?`<span class="balls"><span aria-hidden="true">${'⚽'.repeat(Math.min(l[2],5))}${l[2]>5?'+':''}</span><span class="sr">${l[2]} doelpunt${l[2]>1?'en':''}</span></span>`:'';
  const subTxt=l=>{const r=String(l[5]||'');const a=r.match(/I(\d+[+\d]*)/),b=r.match(/U(\d+[+\d]*)/);return `${a?`<span class="swap in">▲ in ${a[1]}'</span>`:''}${b?`<span class="swap out">▼ uit ${b[1]}'</span>`:''}`};
  const prow=l=>`<tr><td>${plink(P[l[0]])} ${balls(l)} ${pcards(l)}</td><td class="small">${subTxt(l)}</td><td class="n">${l.mn!=null?l.mn+"'":''}</td></tr>`;
  const st=(m.lu||[]).filter(l=>l[1]),bn=(m.lu||[]).filter(l=>!l[1]);
  const lutab=(t,ls)=>`<h3>${t}</h3><div class="scroll"><table class="lu"><thead><tr><th scope="col">Speler</th><th scope="col">Wissel</th><th scope="col" class="n">Minuten</th></tr></thead><tbody>${ls.map(prow).join('')}</tbody></table></div>`;
  const lu=(m.lu||[]).length?`${lutab('Basis',st)}${bn.length?lutab('Invallers',bn):''}`:`<p class="muted">${m.fr?'Van oefenwedstrijden zijn geen opstellingen ingevoerd.':'Opstelling onbekend.'}</p>`;
  const bronL=m.bronnen&&m.bronnen.length?`<div class="panel"><h2>Bronnen</h2><ul class="small">${m.bronnen.map(b=>`<li>${esc(b)}</li>`).join('')}</ul>${m.een_bron?'<p class="small muted">Eén bron (amateurtijd).</p>':''}</div>`:'';
  /* info */
  const info=[['Datum',fd(m.d)+(m.t?' · '+esc(m.t):'')],['Seizoen',`<a href="${U.season(m.s)}">${esc(m.s)}</a>`],['Soort',m.am?esc(soortTxt(m))+' (amateurs)':esc(tname(m))+(D.levels[m.s]&&m.c==='C'?' · '+esc(D.levels[m.s]):'')]];
  const sd=stadionOp(m);if(sd)info.push(['Stadion',sd]);
  if(m.a)info.push(['Toeschouwers',nf(m.a)]);if(m.tr)info.push(['Trainer VVV',tlink(m.tr)]);if(m.rf)info.push(['Scheidsrechter',esc(m.rf)]);
  const prev=M[id-1],next=M[id+1];const h2h=OBY[m.o];const earlier=h2h?h2h.ms.filter(x=>x.d<m.d).slice(-5).reverse():[];
  return `<section class="hero match${m.fr?' isfr':''}"><div class="wrap">
   <p class="crumb"><a href="${U.season(m.s)}">${esc(m.s)}</a> · ${esc(tname(m))} · ${fd(m.d)}</p>
   <h1 tabindex="-1" class="sr">${esc(m.n)} ${m.gf==null?'':sc(m)}</h1>
   <div class="mh"><div class="side">${badge(m.h?home:m.o,'xl')}${penDots(m,!!m.h)}<div class="tn">${m.h?esc(home):clink(home)}</div>${scorers('home')}</div>
    <div class="mid">${ht?`<div class="ht">rust ${ht}</div>`:''}${m.pen?`<div class="ht pens">(strafschoppen ${penSc(m)})</div>`:''}<div class="big" aria-hidden="true">${m.gf==null?'–':sc(m)}</div>${m.res?`<div class="rl ${m.res}">${m.res==='W'?'VVV wint':m.res==='V'?'VVV verliest':m.pen?(penWin(m)?'VVV wint na strafschoppen':'VVV verliest na strafschoppen'):'gelijkspel'}</div>${m.pen&&m.res!=='G'?`<div class="rl k">serie ${penWin(m)?'gewonnen':'verloren'}</div>`:''}`:''}${m.fr?'<div class="rl fr">oefenduel · telt niet mee</div>':''}${m.am?'<div class="rl fr">amateurduel · telt apart</div>':''}</div>
    <div class="side">${badge(m.h?m.o:away,'xl')}${penDots(m,!m.h)}<div class="tn">${m.h?clink(away):esc(away)}</div>${scorers('away')}</div></div>
   ${track}</div></section>
  <div class="wrap"><section class="sec grid2">
   <div><h2>Scoreverloop</h2>${timeline}${penSerie(m,home,away)}<h2>Opstelling VVV</h2>${lu}</div>
   <div><div class="panel"><h2 class="sr">Gegevens</h2><dl class="info">${info.map(([k,v])=>`<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl></div>
    ${m.note?`<div class="panel note"><h2>Bijzonderheden</h2><p>${esc(m.note)}</p></div>`:''}${(m.bronnenlijst||[]).length?bronnenPanel(m):m.am?bronL:''}
    ${h2h?`<div class="panel"><h2>VVV tegen ${esc(m.o)}</h2><p>${h2h.n} officiële duels: ${h2h.W} gewonnen, ${h2h.G} gelijk, ${h2h.V} verloren (${h2h.gf}-${h2h.ga}). <a href="${U.club(m.o)}">Alle duels tegen ${esc(m.o)}</a></p>${earlier.length?`<h3>Vorige ontmoetingen</h3><ul class="list dated">${earlier.map(x=>`<li><span class="small nw">${fds(x.d)}</span><span>${mlink(x)}</span><span class="r"><span class="score">${sc(x)}</span> ${resPill(x)}</span></li>`).join('')}</ul>`:''}</div>`:''}
    <p class="seanav">${prev?`<a href="${U.match(prev)}" rel="prev">← ${fds(prev.d)} ${esc(prev.o)}</a>`:'<span></span>'}${next?`<a href="${U.match(next)}" rel="next">${fds(next.d)} ${esc(next.o)} →</a>`:''}</p></div>
  </section>${(()=>{const L=beeldenVan('wedstrijd',m.wid);return gallery(L,L.some(isMedia)?'Beeld en geluid van deze wedstrijd':'Beelden van deze wedstrijd')})()}</div>`;
}

/* ---------- PERSONEN ---------- */
let PS={k:'apps',d:-1};
function pPersonen(tab){
  const t=tab||'spelers';
  const tb=tabs([['#/personen','Spelers','spelers'],['#/personen/staf','Trainers en staf','staf'],['#/personen/bestuur','Bestuur','bestuur']],t);
  let body='';
  if(t==='spelers'){const sq=new Set(((D.squad&&D.squad.p)||[]).map(x=>x.i));const items=P.filter(p=>heeftB(p)||heeftAm(p)||sq.has(p.i));
    const dec=p=>{const j=jrOf(p);return j?Math.floor(j[0]/10)*10:null};const decs=[...new Set(items.map(dec).filter(x=>x!=null))].sort();
    body=filterBlock('pf',{key:'pf',label:'Spelers zoeken',items,lim:300,
      preds:{pos:(p,v)=>(p.pos||'?')===v,dec:(p,v)=>{const j=jrOf(p);return !!j&&j[0]<+v+10&&j[1]>=+v},tp:(p,v)=>v==='b'?heeftB(p):v==='a'?heeftAm(p):v==='ab'?heeftB(p)&&heeftAm(p):true,q:(p,v)=>{const q=v.trim().toLowerCase().replace(/[./]/g,'-').replace(/\s+/g,' ');return p.n.toLowerCase().includes(q)||bmatch(p,q)}},
      facets:[{key:'pos',label:'Positie',opts:()=>[['','Alle posities'],...['K','V','M','A'].map(k=>[k,POS[k],p=>p.pos===k]),['?','Onbekend',p=>!p.pos]]},{key:'dec',label:'Actief in',opts:()=>[['','Alle periodes'],...decs.map(d=>[String(d),`jaren ${String(d).slice(2)}`,p=>{const j=jrOf(p);return !!j&&j[0]<d+10&&j[1]>=d}])]},{key:'tp',label:'Tijdperk',opts:()=>[['','Betaald en amateur'],['b','Betaald voetbal (vanaf 1954)',heeftB],['a','Amateurtijd (tot 1954)',heeftAm],['ab','Allebei',p=>heeftB(p)&&heeftAm(p)]]}],
      search:{label:'Zoek op naam of geboortedatum',ph:'bijv. Graef of 12-3-1965'},render:renderPlayers});
  }else if(t==='staf'){const extra=ST.filter(x=>x.f==='T'&&TI[x.n]==null);const items=[...T,...extra.map(x=>({n:x.n,id:x.id,info:x,ms:[],W:0,G:0,V:0,gf:0,ga:0,st:[]}))];
    body=filterBlock('tf',{key:'tf',label:'Trainers zoeken',items,preds:{q:(t,v)=>{const q=v.trim().toLowerCase().replace(/[./]/g,'-').replace(/\s+/g,' ');const b=t.info||{};return t.n.toLowerCase().includes(q)||bmatch(b,q)||(!b.b&&b.by&&String(b.by)===q)}},facets:[],
      search:{label:'Zoek op naam of geboortedatum',ph:'bijv. Silz of 6-12-1958'},render:renderTrainers});
  }else body=bestuurBody();
  return head('Spelers en clubmensen','Alle spelers die een officieel duel speelden (betaald voetbal of amateurtijd) of in de huidige selectie staan, alle trainers en het bestuur.')+`<div class="wrap">${tb}<section class="sec">${body}</section></div>`;
}
function renderPlayers(rows,lim,id){
  const key={n:p=>p.n,b:p=>p.b||'',apps:p=>p.apps,st:p=>p.st,inv:p=>p.inv,min:p=>p.min,g:p=>p.g,y:p=>p.y,r:p=>p.r,first:p=>{const j=jrOf(p);return j?j[0]:9999},am:p=>p.am?p.am.a:0,amg:p=>p.am?p.am.g:0};
  rows=[...rows].sort((a,b)=>{const x=key[PS.k](a),y=key[PS.k](b);return (x<y?-1:x>y?1:0)*PS.d});
  const th=(k,l,c='n')=>`<th scope="col" class="${c}" aria-sort="${PS.k===k?(PS.d<0?'descending':'ascending'):'none'}"><button type="button" class="sortbtn" data-sort="${k}">${l}${PS.k===k?(PS.d<0?' ↓':' ↑'):''}</button></th>`;
  return `<p class="summary" role="status">${nf(rows.length)} spelers · sorteer met de kolomkoppen</p><p class="small muted">Duels en Goals: officiële duels in het betaald voetbal (vanaf 1954). Amat.: officiële duels in de amateurtijd (tot 1954, plus het afgebroken KNVB-najaar 1954). Die tellen apart en zijn alleen bekend als een krantenverslag de speler noemt.</p><div class="scroll"><table><thead><tr>${th('n','Speler','')}${th('b','Geboren','hide-s')}<th scope="col" class="hide-s">Positie</th>${th('apps','Duels')}${th('am','Amat.')}${th('st','Basis','n hide-s')}${th('inv','Inval','n hide-s')}${th('min','Minuten','n hide-s')}${th('g','Goals')}${th('amg','Am. goals','n hide-s')}${th('y','Geel','n hide-s')}${th('r','Rood','n hide-s')}${th('first','Periode','')}</tr></thead><tbody>${rows.slice(0,lim).map(p=>`<tr data-href="${U.person(p.id)}"><td>${plink(p)}</td><td class="small hide-s nw">${p.b?fds(p.b):'<span class="muted">onbekend</span>'}</td><td class="small hide-s">${POS[p.pos]||''}</td><td class="n">${heeftB(p)||!heeftAm(p)?p.apps:''}</td><td class="n">${p.am&&p.am.a?p.am.a:''}</td><td class="n hide-s">${heeftB(p)||!heeftAm(p)?p.st:''}</td><td class="n hide-s">${heeftB(p)||!heeftAm(p)?p.inv:''}</td><td class="n hide-s">${p.minK?minf(p):''}</td><td class="n">${heeftB(p)||!heeftAm(p)?p.g:''}</td><td class="n hide-s">${p.am&&p.am.g?p.am.g:''}</td><td class="n hide-s">${p.y||''}</td><td class="n hide-s">${p.r||''}</td><td class="small nw">${(j=>j?(j[0]===j[1]?j[0]:j[0]+'–'+j[1]):'nog geen duel')(jrOf(p))}</td></tr>`).join('')}</tbody></table></div>${rows.length>lim?`<p><button type="button" class="btn" data-more="${id}">Toon alle ${nf(rows.length)} spelers</button></p>`:''}`}
function renderTrainers(rows){rows=[...rows].sort((a,b)=>(a.ms[0]?a.ms[0].d:'9')<(b.ms[0]?b.ms[0].d:'9')?1:-1);
  return `<p class="summary" role="status">${rows.length} trainers (hoofdtrainers in officiële wedstrijden, inclusief interim), nieuwste eerst</p><div class="scroll"><table><thead><tr><th scope="col">Trainer</th><th scope="col" class="hide-s">Geboren</th><th scope="col">Periode</th><th scope="col" class="n">Duels</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n hide-s">Winst %</th><th scope="col" class="n hide-s">Doelsaldo</th></tr></thead><tbody>${rows.map(t=>{const b=t.info||{};return `<tr data-href="${U.person(t.id)}"><td><a href="${U.person(t.id)}">${esc(t.n)}</a>${b.dd?CR:''}</td><td class="small hide-s nw">${b.b?fds(b.b):b.by?esc(String(b.by)):'<span class="muted">onbekend</span>'}</td><td class="small">${t.st.length?[...new Set(t.st.map(x=>x.a.y===x.b.y?x.a.y:x.a.y+'–'+x.b.y))].join(', '):(b.s&&b.s.length?rng(b.s):'')}</td><td class="n">${t.ms.length||''}</td><td class="n">${t.ms.length?`${t.W}-${t.G}-${t.V}`:''}</td><td class="n hide-s">${t.ms.length?pct(t.W,t.ms.length):''}</td><td class="n hide-s">${t.ms.length?`${t.gf}-${t.ga}`:''}</td></tr>`}).join('')}</tbody></table></div>`}
function bestuurBody(){
  const first=x=>x.s.length?x.s[0]:'9999';
  const tb=list=>`<div class="scroll"><table><thead><tr><th scope="col">Naam</th><th scope="col">Periode</th><th scope="col" class="n">Seizoenen</th><th scope="col" class="hide-s">Geboren – overleden</th></tr></thead><tbody>${list.sort((a,b)=>first(a)<first(b)?-1:first(a)>first(b)?1:a.n.localeCompare(b.n)).map(x=>`<tr data-href="${U.person(x.id)}"><td>${slink(x)}</td><td class="small">${x.s.length?rng(x.s):'<span class="muted">onbekend</span>'}</td><td class="n">${x.s.length||''}</td><td class="small hide-s">${x.b?fds(x.b):x.by?esc(String(x.by)):''}${x.dd?(x.b||x.by?' – ':'† ')+fds(x.dd):''}</td></tr>`).join('')}</tbody></table></div>`;
  return `<h2>Voorzitters</h2>${tb(ST.filter(x=>x.f==='Z'))}<h2>Bestuur en management</h2>${tb(ST.filter(x=>x.f==='B'))}<p class="small muted">Bron: VVV-Venlo clubarchief. De bestuursgegevens lopen tot en met 2013-2014. Een periode als 1977–1990 betekent van seizoen 1977-1978 tot en met 1989-1990.</p>`}

/* ---------- PERSOON ---------- */
function pPersoon(id){
  const x=PERS[id];if(!x)return notFound();const p=x.p,t=x.t,st=x.st;const info=(t&&t.info)||st[0]||{};
  const imgs=beeldenVan('persoon',id);const por=imgs.find(b=>!isMedia(b));const rest=imgs.filter(b=>b!==por);
  const b=(p&&p.b)||info.b;const by=info.by;
  const dead=(p&&p.dd!=null)||st.some(s=>s.dd);const dd=(p&&p.dd)||(st.find(s=>s.dd)||{}).dd||'';
  const life=[];
  life.push(b?`Geboren ${fds(b)}${info.gp?' in '+esc(info.gp):''}`:by?`Geboren in ${esc(String(by))}${info.gp?', '+esc(info.gp):''}`:`Geboortedatum onbekend${info.gp?' · geboren in '+esc(info.gp):''}`);
  if(dead)life.push(dd?`Overleden ${fds(dd)}${info.dp?' in '+esc(info.dp):''}${b?' ('+age(b,dd).y+' jaar)':''}${p&&p.du?' (datum onzeker)':''}`:'Overleden (datum onbekend)');
  if(p&&p.pos)life.push(POS[p.pos]);if(info.l)life.push(esc(info.l.replace('/',', ')));
  const TA=taVan(id);const roles=[];if(p&&(heeftB(p)||heeftAm(p)||(D.squad&&D.squad.p.some(q=>q.i===p.i))))roles.push('Speler');if(t||TA||st.some(s=>s.f==='T'))roles.push('Trainer');if(st.some(s=>s.f==='Z'))roles.push('Voorzitter');if(st.some(s=>s.f==='B'))roles.push('Bestuur en management');
  let html=`<section class="hero person"><div class="wrap phead">${por?`<figure class="portrait"><button type="button" class="imgbtn" data-beeld="${esc(por.id)}" aria-label="Vergroot portret"><img src="${esc(bsrc(por.kthumb||por.thumb||por.bestand))}" alt="${esc(x.n)}"></button><figcaption>${bron(por)}</figcaption></figure>`:''}<div><p class="crumb"><a href="#/personen">Spelers en clubmensen</a></p><h1 tabindex="-1">${esc(x.n)}${dead?' <span aria-hidden="true">†</span>':''}</h1>${info.fn?`<p class="small">Volledige naam: ${esc(info.fn)}</p>`:''}<p class="labels">${roles.map(r=>`<span class="tag">${r}</span>`).join(' ')}</p><p class="sub">${life.join(' · ')}</p>${p&&p.dn?`<p class="small">${esc(p.dn)}</p>`:''}${info.bnote?`<p class="small">${esc(info.bnote)}</p>`:''}`;
  if(p&&p.apps){html+=`<div class="kpis">${kpi(p.apps,`officiële duels${heeftAm(p)?' betaald voetbal':''} (${p.st} basis, ${p.inv} ingevallen)`)}${kpi(p.minK?nf(p.min):'?',`speelminuten${p.minK&&p.minK<p.apps?` (bekend van ${p.minK} duels)`:''}`)}${kpi(p.g,'doelpunten')}${kpi(`${p.y} / ${p.r}`,'gele / rode kaarten')}${kpi(p.seasons.size,'seizoenen')}${heeftAm(p)?kpi(`${p.am.a} / ${p.am.g}`,'amateurduels / goals (tellen apart)'):''}</div><p class="sub">Debuut ${mlink(p.first,fds(p.first.d))}${p.debAge?' ('+p.debAge.y+' jaar)':''} · laatste duel ${mlink(p.last,fds(p.last.d))}</p>`}
  else if(heeftAm(p)){const a=p.am;html+=`<div class="kpis">${kpi(a.a,`officiële amateurduels bekend${a.a?` (${a.st} basis${a.inv?`, ${a.inv} ingevallen`:''})`:''}`)}${kpi(a.g,'doelpunten')}${kpi(a.ss.size,'seizoenen')}</div><p class="sub">Speelde in de amateurtijd (vóór het betaald voetbal). ${a.first?`Eerste bekende duel ${mlink(a.first,fds(a.first.d))}${a.last!==a.first?` · laatste ${mlink(a.last,fds(a.last.d))}`:''}`:'Alleen bekend als doelpuntenmaker.'}</p>`}
  else if(p&&D.squad&&D.squad.p.some(q=>q.i===p.i))html+=`<p class="sub">Speler van de selectie ${esc(D.squad.s)}; nog geen officieel duel voor VVV gespeeld.</p>`;
  html+='</div></div></section><div class="wrap">';
  if(heeftB(p)&&heeftAm(p))html+=splitSection(p);
  if(heeftB(p))html+=playerSections(p);
  if(p&&p.am)html+=amateurSections(p);
  if(t&&t.ms.length)html+=trainerSections(t);
  html+=trainerAmateur(id);
  for(const x2 of st.filter(s=>s.f==='T'&&!(t&&t.ms.length)))html+=staffSection(x2);
  for(const s of st.filter(s=>s.f!=='T'))html+=staffSection(s);
  html+=gallery(rest,'Fotogalerij')+'</div>';
  return html;
}
/* betaald voetbal en amateurtijd naast elkaar (CLAUDE.md: eigen blok plus gecombineerd totaal) */
function splitSection(p){const a=p.am;const yr=ss=>{const x=[...ss].sort();return x.length?(x[0]===x[x.length-1]?x[0]:x[0].slice(0,4)+'–'+x[x.length-1].slice(5)):''};
  const both=new Set([...p.seasons,...a.ss]);
  const row=(l,n,st,inv,g,ss,c='')=>`<tr${c}><th scope="row">${l}</th><td class="n">${n}</td><td class="n">${st}</td><td class="n">${inv||''}</td><td class="n">${g}</td><td class="n">${ss.size}</td><td class="small nw hide-s">${yr(ss)}</td></tr>`;
  return `<section class="sec"><h2>Betaald voetbal en amateurtijd</h2><div class="scroll"><table class="split"><thead><tr><th scope="col">Tijdperk</th><th scope="col" class="n">Duels</th><th scope="col" class="n">Basis</th><th scope="col" class="n">In</th><th scope="col" class="n">Goals</th><th scope="col" class="n">Seizoenen</th><th scope="col" class="hide-s">Periode</th></tr></thead><tbody>${row('Betaald voetbal',p.apps,p.st,p.inv,p.g,p.seasons)}${row('Amateurtijd',a.a,a.st,a.inv,a.g,a.ss)}${row('Totaal',p.apps+a.a,p.st+a.st,p.inv+a.inv,p.g+a.g,both,' class="tot"')}</tbody></table></div><p class="small muted">Officiële duels (competitie, beker, nacompetitie, Europees). Amateurduels tellen apart en niet mee voor jubilea, mijlpalen en records. In de amateurtijd is de opstelling vaak onvolledig: een duel telt alleen als een krantenverslag de speler noemt, dus het echte aantal kan hoger zijn.${[...a.ss].some(s=>p.seasons.has(s))?' Een seizoen met duels in beide tijdperken (1954-1955) telt bij het totaal één keer.':''}</p></section>`}
function amateurSections(p){const a=p.am;
  const per=new Map();for(const [m,l,g] of a.ms){if(!AMOFF.has(m.c))continue;const r=per.get(m.s)||{s:m.s,a:0,st:0,inv:0,g:0};if(l){r.a++;if(l[1])r.st++;else r.inv++}r.g+=g;per.set(m.s,r)}
  const rows=[...per.values()];const ms=[...a.ms].reverse();
  return `<section class="sec"><h2>Amateurtijd</h2><p class="small muted">Vóór het betaald voetbal (tot 1954, plus de negen duels in het afgebroken KNVB-najaar 1954). Deze duels tellen apart. De opstellingen komen uit krantenverslagen en zijn vaak onvolledig.</p>${rows.length?`<div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col" class="n">Duels</th><th scope="col" class="n">Basis</th><th scope="col" class="n">In</th><th scope="col" class="n">Goals</th></tr></thead><tbody>${rows.map(r=>`<tr><td class="nw"><a href="${U.season(r.s)}">${esc(r.s)}</a></td><td class="n">${r.a||''}</td><td class="n">${r.st||''}</td><td class="n">${r.inv||''}</td><td class="n">${r.g||''}</td></tr>`).join('')}</tbody></table></div>`:''}
  <details${ms.length<=12?' open':''}><summary>Toon ${ms.length} amateurwedstrijd${ms.length>1?'en':''}</summary><div class="scroll"><table><thead><tr><th scope="col">Datum</th><th scope="col">Wedstrijd</th><th scope="col" class="hide-s">Soort</th><th scope="col" class="n">Uitslag</th><th scope="col">Rol</th><th scope="col" class="n">Goals</th></tr></thead><tbody>${ms.map(([m,l,g])=>`<tr data-href="${U.match(m)}"><td class="small nw">${fds(m.d)}</td><td>${mlink(m)}</td><td class="small hide-s">${esc(soortTxt(m))}${AMOFF.has(m.c)?'':' <span class="muted">(telt niet)</span>'}</td><td class="n score">${m.gf==null?'':sc(m)}</td><td class="small">${l?rol(l):'<span class="muted">alleen als doelpuntenmaker genoemd</span>'}</td><td class="n">${g||''}</td></tr>`).join('')}</tbody></table></div></details></section>`}
function playerSections(p){
  const per=new Map();for(const m of M){if(!m.cnt)continue;const l=(m.lu||[]).find(x=>x[0]===p.i);let g=0;if(l)g=l[2];else if(!(m.lu||[]).length&&m.ev)g=m.ev.filter(e=>e.v&&e.i===p.i).length;if(!l&&!g)continue;const r=per.get(m.s)||{s:m.s,a:0,st:0,inv:0,min:0,minK:0,g:0,y:0,r:0};if(l){r.a++;if(l[1])r.st++;else r.inv++;if(l.mn!=null){r.min+=l.mn;r.minK++}r.y+=l[3];r.r+=l[4]}r.g+=g;per.set(m.s,r)}
  const rows=[...per.values()];const mx=Math.max(1,...rows.map(r=>r.a));
  const vo=new Map();for(const m of M){if(!m.cnt)continue;const l=(m.lu||[]).find(x=>x[0]===p.i);let g=l?l[2]:0;if(!l&&!(m.lu||[]).length&&m.ev)g=m.ev.filter(e=>e.v&&e.i===p.i).length;if(!l&&!g)continue;const o=vo.get(m.o)||{o:m.o,n:0,W:0,G:0,V:0,g:0,last:m};o.n++;o[m.res]++;o.g+=g;o.last=m;vo.set(m.o,o)}
  const vr=[...vo.values()].sort((a,b)=>b.n-a.n||b.g-a.g||a.o.localeCompare(b.o));
  const games=M.filter(m=>m.cnt).map(m=>[m,(m.lu||[]).find(x=>x[0]===p.i)]).filter(x=>x[1]).reverse();
  return `<section class="sec grid2"><div><h2>Carrière per seizoen</h2><div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col" class="hide-s"><span class="sr">Grafiek</span></th><th scope="col" class="n">Duels</th><th scope="col" class="n">Basis</th><th scope="col" class="n">In</th><th scope="col" class="n">Min.</th><th scope="col" class="n">Goals</th><th scope="col" class="n">Geel</th><th scope="col" class="n">Rood</th></tr></thead><tbody>${rows.map(r=>`<tr><td class="nw"><a href="${U.season(r.s)}">${esc(r.s)}</a></td><td class="hide-s"><div class="bar" style="width:${Math.round(r.a*100/mx)}%"></div></td><td class="n">${r.a}</td><td class="n">${r.st}</td><td class="n">${r.inv||''}</td><td class="n">${r.minK?minf(r):''}</td><td class="n">${r.g||''}</td><td class="n">${r.y||''}</td><td class="n">${r.r||''}</td></tr>`).join('')}</tbody></table></div></div>
  <div><h2>Doelpunten</h2>${p.gm.length?`<ul class="list">${p.gm.map(([m,g])=>`<li><span class="yr">${m.y}</span><span>${mlink(m)}<br><span class="muted small">${fds(m.d)}</span></span><span class="r">${g>1?`<span class="tag">${g}×</span> `:''}<span class="score">${sc(m)}</span></span></li>`).join('')}</ul>`:'<p class="muted">Geen doelpunten in officiële wedstrijden.</p>'}</div></section>
  ${vr.length?`<section class="sec"><h2>Per tegenstander</h2><details${vr.length<=12?' open':''}><summary>Toon ${vr.length} tegenstanders</summary><div class="scroll"><table><thead><tr><th scope="col">Tegenstander</th><th scope="col" class="n">Duels</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n">Goals</th><th scope="col" class="hide-s">Laatste keer</th></tr></thead><tbody>${vr.map(o=>`<tr><td><span class="clubcell">${badge(o.o)}${clink(o.o)}</span></td><td class="n">${o.n}</td><td class="n">${o.W}-${o.G}-${o.V}</td><td class="n">${o.g||''}</td><td class="hide-s small">${mlink(o.last,fds(o.last.d))}</td></tr>`).join('')}</tbody></table></div></details></section>`:''}
  ${games.length?`<section class="sec"><h2>Alle officiële wedstrijden</h2><details><summary>Toon ${games.length} wedstrijden</summary><p class="small muted">Nieuwste eerst. Bij een rode kaart zonder bekende minuut of een wissel zonder minuut is het aantal minuten onbekend.</p><div class="scroll"><table><thead><tr><th scope="col">Datum</th><th scope="col">Wedstrijd</th><th scope="col" class="n">Uitslag</th><th scope="col">Rol</th><th scope="col" class="n">Min.</th><th scope="col" class="n">Goals</th><th scope="col" class="hide-s">Kaart</th></tr></thead><tbody>${games.map(([m,l])=>`<tr data-href="${U.match(m)}"><td class="small nw">${fds(m.d)}</td><td>${mlink(m)}</td><td class="n score">${sc(m)}</td><td class="small">${rol(l)}</td><td class="n">${l.mn??''}</td><td class="n">${l[2]||''}</td><td class="hide-s">${l[3]>=2?'<i class="card yr"></i><span class="sr">twee keer geel</span>':l[4]?'<i class="card r"></i><span class="sr">rood</span>':l[3]?'<i class="card y"></i><span class="sr">geel</span>':''}</td></tr>`).join('')}</tbody></table></div></details></section>`:''}`;
}
/* amateurduels als trainer (stats.json → trainers_amateur): apart blok, telt nergens mee */
const taVan=id=>STATS&&(STATS.trainers_amateur||[]).find(x=>x.id===id)||null;
function trainerAmateur(id){const a=taVan(id);if(!a)return '';
  const e=a.eerste&&MID[a.eerste.w],l=a.laatste&&MID[a.laatste.w];const T={C:'competitie',B:'beker',P:'nacompetitie',E:'Europees'};
  return `<section class="sec"><h2>Trainer in de amateurtijd</h2><p class="small muted">Officiële duels vóór het betaald voetbal (tot 1954, plus het afgebroken KNVB-najaar 1954). Ze tellen apart en niet mee in ranglijsten en records.</p>
  <div class="kpis light">${kpi(a.wedstrijden,'officiële amateurduels')}${kpi(`${a.W}-${a.G}-${a.V}`,'W-G-V')}${kpi((a.winst_pct!=null?String(a.winst_pct).replace('.',','):pct(a.W,a.wedstrijden))+'%','gewonnen')}${kpi(`${a.voor}-${a.tegen}`,'doelsaldo')}${kpi(a.seizoenen.length,'seizoenen')}</div>
  <p>${e?`Eerste duel: ${mlink(e,fds(e.d)+' '+(a.eerste.naam||'')+' '+(a.eerste.uitslag||''))}`:''}${l&&l!==e?` · laatste: ${mlink(l,fds(l.d)+' '+(a.laatste.naam||'')+' '+(a.laatste.uitslag||''))}`:''}</p>
  <p class="small">${Object.entries(a.per_type||{}).map(([k,v])=>`${T[k]||k}: ${v.wedstrijden} duels (${v.W}-${v.G}-${v.V})`).join(' · ')} · seizoenen ${a.seizoenen.map(x=>`<a href="${U.season(x)}">${esc(x)}</a>`).join(', ')}</p></section>`}
function trainerSections(t){
  const n=t.ms.length;if(!n)return '';
  const per=new Map();for(const m of t.ms){const r=per.get(m.s)||{s:m.s,n:0,W:0,G:0,V:0,gf:0,ga:0};r.n++;r[m.res]++;r.gf+=m.gf;r.ga+=m.ga;per.set(m.s,r)}
  const pl=new Map();for(const m of t.ms)for(const l of m.lu||[]){const r=pl.get(l[0])||{p:P[l[0]],a:0,g:0};r.a++;r.g+=l[2];pl.set(l[0],r)}
  const pa=[...pl.values()].sort((a,b)=>b.a-a.a).slice(0,10),pg=[...pl.values()].filter(r=>r.g).sort((a,b)=>b.g-a.g).slice(0,10);
  const deb=P.filter(p=>p.first&&t.ms.includes(p.first)).length;
  const best=[...t.ms].sort((x,y)=>(y.gf-y.ga)-(x.gf-x.ga)||y.gf-x.gf)[0],worst=[...t.ms].sort((x,y)=>(x.gf-x.ga)-(y.gf-y.ga)||y.ga-x.ga)[0];
  return `<section class="sec"><h2>Trainer van VVV</h2><div class="kpis light">${kpi(n,'officiële duels')}${kpi(`${t.W}-${t.G}-${t.V}`,'W-G-V')}${kpi(pct(t.W,n),'gewonnen')}${kpi(`${t.gf}-${t.ga}`,'doelsaldo')}${kpi(deb,'debutanten')}</div></section>
  <section class="sec grid2"><div><h3>Periodes</h3><ul class="list">${t.st.map(x=>`<li><span class="yr">${x.a.y}</span><span>${mlink(x.a,fds(x.a.d))} – ${mlink(x.b,fds(x.b.d))}<br><span class="muted small">${x.n} duels · ${x.W}-${x.G}-${x.V}${x.n<=8?' · interim':''}</span></span></li>`).join('')}</ul>
  <p>Grootste zege: ${mlink(best,best.n+' '+sc(best))} (${best.y}). Zwaarste nederlaag: ${mlink(worst,worst.n+' '+sc(worst))} (${worst.y}).</p>
  <h3>Resultaten per seizoen</h3><div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col">Niveau</th><th scope="col" class="n">Duels</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n">Doelsaldo</th></tr></thead><tbody>${[...per.values()].map(r=>{const s=S[r.s];return `<tr><td class="nw"><a href="${U.season(r.s)}">${esc(r.s)}</a> ${s?labTags(s.lab):''}</td><td class="small">${esc(s?s.lv:'')}</td><td class="n">${r.n}</td><td class="n">${r.W}-${r.G}-${r.V}</td><td class="n">${r.gf}-${r.ga}</td></tr>`}).join('')}</tbody></table></div></div>
  <div>${pa.length?`<h3>Meest gebruikte spelers</h3><div class="scroll"><table><thead><tr><th scope="col">Speler</th><th scope="col" class="n">Duels</th><th scope="col" class="n">Goals</th></tr></thead><tbody>${pa.map(r=>`<tr><td>${plink(r.p)}</td><td class="n">${r.a}</td><td class="n">${r.g||''}</td></tr>`).join('')}</tbody></table></div>`:''}
  ${pg.length?`<h3>Topscorers</h3><div class="scroll"><table><thead><tr><th scope="col">Speler</th><th scope="col" class="n">Goals</th></tr></thead><tbody>${pg.map(r=>`<tr><td>${plink(r.p)}</td><td class="n">${r.g}</td></tr>`).join('')}</tbody></table></div>`:''}</div></section>
  <section class="sec"><h3>Wedstrijden als trainer</h3><details><summary>Toon ${n} wedstrijden</summary>${matchTable([...t.ms].reverse())}</details></section>`;
}
function staffSection(x){const fn={Z:'Voorzitter',B:'Bestuur en management',T:'Trainer'}[x.f]||x.f;
  return `<section class="sec"><h2>${fn}${x.s.length?' · '+rng(x.s):''}</h2>${x.s.length?`<div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col">Niveau</th><th scope="col" class="hide-s">Bijzonder</th><th scope="col">Trainer(s)</th><th scope="col" class="n">W-G-V</th></tr></thead><tbody>${x.s.map(sn=>{const s=S[sn];return `<tr><td class="nw"><a href="${U.season(sn)}">${esc(sn)}</a></td><td class="small">${esc(s?s.lv:'')}</td><td class="hide-s">${s?labTags(s.lab):''}</td><td class="small">${s?trainersOf(s.ms).map(tlink).join(', '):''}</td><td class="n">${s?`${s.W}-${s.G}-${s.V}`:''}</td></tr>`}).join('')}</tbody></table></div>`:'<p class="muted">Seizoenen in functie onbekend.</p>'}${x.notitie?`<p>${esc(x.notitie)}</p>`:''}${x.f==='T'?'':'<p class="small muted">Bron: VVV-Venlo clubarchief.</p>'}</section>`}

/* ---------- TEGENSTANDERS ---------- */
function pTegenstanders(){
  const lands=[...new Set(O.map(o=>cmeta(o.o)[0]).filter(Boolean))].sort((a,b)=>a==='Nederland'?-1:b==='Nederland'?1:a.localeCompare(b));
  return head('Tegenstanders',`Alle ${O.length} clubs waartegen VVV officieel speelde, gesorteerd op aantal duels. Clubs die later fuseerden of hun naam wijzigden staan onder de naam van toen.`)+`<section class="sec wrap">${filterBlock('of',{key:'of',label:'Tegenstanders filteren',items:O,
    preds:{land:(o,v)=>cmeta(o.o)[0]===v,st:(o,v)=>v==='?'?!['b','o'].includes(cmeta(o.o)[1]):cmeta(o.o)[1]===v,q:(o,v)=>o.o.toLowerCase().includes(v.trim().toLowerCase())},
    facets:[{key:'land',label:'Land',opts:()=>[['','Alle landen'],...lands.map(l=>[l,l,o=>cmeta(o.o)[0]===l])]},{key:'st',label:'Bestaat de club nog?',opts:()=>[['','Alle clubs'],['b','Bestaat nog',o=>cmeta(o.o)[1]==='b'],['o','Opgeheven of opgegaan',o=>cmeta(o.o)[1]==='o'],['?','Onbekend',o=>!['b','o'].includes(cmeta(o.o)[1])]]}],
    search:{label:'Zoek club',ph:'bijv. Fortuna'},
    render:rows=>{const t=rows.reduce((a,o)=>(a.n+=o.n,a.W+=o.W,a.G+=o.G,a.V+=o.V,a.gf+=o.gf,a.ga+=o.ga,a),{n:0,W:0,G:0,V:0,gf:0,ga:0});
      return rows.length?`<div class="scroll"><table><thead><tr><th scope="col">Club</th><th scope="col" class="hide-s">Land</th><th scope="col" class="n">Duels</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="n hide-s">Winst %</th></tr></thead><tbody>${rows.map(o=>`<tr data-href="${U.club(o.o)}"><td><span class="clubcell">${badge(o.o)}${clink(o.o)}</span></td><td class="hide-s small">${esc(cmeta(o.o)[0]||'')}</td><td class="n">${o.n}</td><td class="n">${o.W}-${o.G}-${o.V}</td><td class="n hide-s">${o.gf}-${o.ga}</td><td class="n hide-s">${pct(o.W,o.n)}</td></tr>`).join('')}</tbody></table></div><p class="summary" role="status"><b>${rows.length}</b> clubs · ${nf(t.n)} officiële duels · ${t.W}-${t.G}-${t.V} (W-G-V) · doelsaldo ${nf(t.gf)}-${nf(t.ga)}</p>`:'<p class="empty">Geen clubs gevonden.</p>'}})}</section>`;
}
function pClub(name){
  const o=OBY[name];const fr=M.filter(m=>m.fr&&m.o===name);const all=M.filter(m=>m.o===name);if(!all.length)return notFound();
  const [l,s,nt]=cmeta(name);const rec=ms=>{const t={W:0,G:0,V:0};ms.forEach(m=>t[m.res]++);return `${t.W}-${t.G}-${t.V}`};
  let k='',extra='';
  if(o){const h=o.ms.filter(m=>m.h),a=o.ms.filter(m=>!m.h);
    const best=[...o.ms].sort((x,y)=>(y.gf-y.ga)-(x.gf-x.ga)||y.gf-x.gf)[0],worst=[...o.ms].sort((x,y)=>(x.gf-x.ga)-(y.gf-y.ga)||y.ga-x.ga)[0];
    k=`<div class="kpis">${kpi(o.n,'officiële duels')}${kpi(`${o.W}-${o.G}-${o.V}`,'W-G-V')}${kpi(rec(h),'thuis (W-G-V)')}${kpi(rec(a),'uit (W-G-V)')}${kpi(`${o.gf}-${o.ga}`,'doelsaldo')}</div>`;
    const g=new Map();for(const m of o.ms){for(const x of m.lu||[])if(x[2])g.set(x[0],(g.get(x[0])||0)+x[2]);if(!(m.lu||[]).length&&m.ev)for(const e of m.ev)if(e.v&&e.i!=null&&e.f!=='ed')g.set(e.i,(g.get(e.i)||0)+1)}
    const top=[...g].sort((a,b)=>b[1]-a[1]).slice(0,10);
    extra=`<section class="sec grid2"><div class="panel"><h2>Uitschieters</h2><dl class="info">${best&&best.res==='W'?`<dt>Grootste zege</dt><dd>${mlink(best,best.n+' '+sc(best))} (${best.y})</dd>`:''}${worst&&worst.res==='V'?`<dt>Zwaarste nederlaag</dt><dd>${mlink(worst,worst.n+' '+sc(worst))} (${worst.y})</dd>`:''}<dt>Eerste officiële duel</dt><dd>${mlink(o.ms[0],o.ms[0].n+' '+sc(o.ms[0]))} (${fds(o.ms[0].d)})</dd><dt>Laatste</dt><dd>${mlink(o.ms[o.ms.length-1],o.ms[o.ms.length-1].n+' '+sc(o.ms[o.ms.length-1]))} (${fds(o.ms[o.ms.length-1].d)})</dd></dl></div>
     <div class="panel"><h2>VVV-topscorers tegen ${esc(name)}</h2>${top.length?`<ol class="rank">${top.map(([i,n])=>`<li>${plink(P[i])} <span class="muted">${n} goal${n>1?'s':''}</span></li>`).join('')}</ol>`:'<p class="muted">Geen doelpuntenmakers bekend.</p>'}</div></section>`}
  else k=`<p class="sub">Nog geen officiële wedstrijd tegen ${esc(name)}; wel ${fr.length} oefenduel${fr.length>1?'s':''}.</p>`;
  return `<section class="hero"><div class="wrap"><p class="crumb"><a href="#/tegenstanders">Tegenstanders</a></p><h1 tabindex="-1" class="clubh">${badge(name,'lg')}<span>VVV tegen ${esc(name)}</span></h1>${l?`<p class="sub">${esc(l)} · ${s==='b'?'bestaat nog':s==='o'?'bestaat niet meer onder deze naam':'status onbekend'}${nt?' · '+esc(nt):''}</p>`:''}${k}</div></section>
  <div class="wrap">${extra}<section class="sec"><h2>Alle duels</h2>${matchFilter('cf',all,{key:'c'+name,newest:1,lim:1000})}</section></div>`;
}

/* ---------- RECORDS EN PALMARES ---------- */
function pRecords(arg){return `<div class="rp">${head('Records en palmares','Alle records tellen alleen officiële wedstrijden: competitie, KNVB-beker, nacompetitie en Europees.')}<div class="wrap">${tabs([['#/records','Records','r'],['#/palmares','Palmares','p']],'r')}${records(arg)}</div></div>`}
function pPalmares(){return `<div class="rp palm"><div class="wrap">${tabs([['#/records','Records','r'],['#/palmares','Palmares','p']],'p')}</div>${palmares()}</div>`}

/* ---------- BEELDBANK ---------- */
function beeldMeta(b){if(b._m)return b._m;const ss=new Set(),ps=new Set();
  for(const k of b.koppelingen||[]){if(k.type==='seizoen')ss.add(k.id);if(k.type==='persoon')ps.add(k.id);if(k.type==='wedstrijd'&&MID[k.id])ss.add(MID[k.id].s)}
  if(!ss.size&&b.datum&&b.datum.length>=7&&b.soort!=='logo'&&b.soort!=='portret')ss.add(seasonOf(b.datum.length===7?b.datum+'-01':b.datum));
  return b._m={ss:[...ss],ps:[...ps],txt:[b.bijschrift,b.bron,b.fotograaf,...(b.tags||[]),...[...ps].map(i=>PERS[i]?PERS[i].n:''),...(b.koppelingen||[]).filter(k=>k.type==='club').map(k=>k.id)].join(' ').toLowerCase()}}
function pBeeldbank(){
  const items=BB.beelden;const SOORT=[...new Set(items.map(b=>b.soort))].sort();
  const seasons=[...new Set(items.flatMap(b=>beeldMeta(b).ss))].sort().reverse();
  const persons=[...new Set(items.flatMap(b=>beeldMeta(b).ps))].filter(i=>PERS[i]).sort((a,b)=>PERS[a].n.localeCompare(PERS[b].n));
  const tags=[...new Set(items.flatMap(b=>b.tags||[]))].sort((a,b)=>a.localeCompare(b,'nl'));
  return head('Beeldbank',`${items.length} beelden en fragmenten: ${['portret','teamfoto','wedstrijdfoto','video','audio'].map(k=>[k,items.filter(b=>b.soort===k).length]).filter(x=>x[1]).map(([k,n])=>`${n} ${({portret:'portretten',teamfoto:"teamfoto's",wedstrijdfoto:"wedstrijdfoto's",video:"video's",audio:'radiofragmenten'})[k]}`).join(', ')}. Bij elk beeld staat de bron.`)+`<section class="sec wrap">${filterBlock('bf',{key:'bf',label:'Beelden filteren',items,lim:60,
    preds:{soort:(b,v)=>b.soort===v,s:(b,v)=>beeldMeta(b).ss.includes(v),p:(b,v)=>beeldMeta(b).ps.includes(v),tag:(b,v)=>(b.tags||[]).includes(v),q:(b,v)=>beeldMeta(b).txt.includes(v.trim().toLowerCase())},
    facets:[{key:'soort',label:'Soort',opts:()=>[['','Alle soorten'],...SOORT.map(s=>[s,s,b=>b.soort===s])]},{key:'s',label:'Seizoen',opts:()=>[['','Alle seizoenen'],...seasons.map(s=>[s,s,b=>beeldMeta(b).ss.includes(s)])]},{key:'p',label:'Persoon',opts:()=>[['','Alle personen'],...persons.map(i=>[i,PERS[i].n,b=>beeldMeta(b).ps.includes(i)])]},...(tags.length?[{key:'tag',label:'Tag',opts:()=>[['','Alle tags'],...tags.map(t=>[t,t,b=>(b.tags||[]).includes(t)])]}]:[])],
    search:{label:'Zoek in bijschrift, bron of tag',ph:'bijv. beker of Cruijff'},
    render:(rows,lim,id)=>rows.length?`<p class="summary" role="status">${rows.length} beeld${rows.length>1?'en':''}</p><div class="gal bank">${rows.slice(0,lim).map(b=>fig({...b,cap:b.bijschrift||''},'mini')).join('')}</div>${rows.length>lim?`<p><button type="button" class="btn" data-more="${id}">Toon alle ${rows.length} beelden</button></p>`:''}`:'<p class="empty">Geen beelden met deze keuze.</p>'})}</section>`;
}
function koppelLinks(b){return (b.koppelingen||[]).map(k=>k.type==='persoon'&&PERS[k.id]?`<a href="${U.person(k.id)}">${esc(PERS[k.id].n)}</a>${k.positie?` <span class="muted">(${esc(k.positie)})</span>`:''}`:k.type==='wedstrijd'&&MID[k.id]?mlink(MID[k.id],MID[k.id].n+' '+(MID[k.id].gf==null?'':sc(MID[k.id]))):k.type==='seizoen'?`<a href="${U.season(k.id)}">seizoen ${esc(k.id)}</a>`:k.type==='club'?(OBY[k.id]?clink(k.id):esc(k.id)):'').filter(Boolean)}
/* bladeren in de vergroting: lijst = de beelden van dezelfde galerij (of van de hele pagina) in schermvolgorde */
let VLIST=[],VIDX=-1;
function viewerLijst(el){const box=el.closest('.gal')||$('#main');
  if(box.classList.contains('bank')&&REG.bf&&REG.bf._rows)return REG.bf._rows.map(b=>b.id); /* beeldbank: alle beelden van de huidige keuze, ook die nog niet getoond zijn */const ids=[];for(const x of box.querySelectorAll('[data-beeld]')){const i=x.dataset.beeld;if(!ids.includes(i))ids.push(i)}return ids}
function viewerStap(d){if(VLIST.length<2)return;VIDX=(VIDX+d+VLIST.length)%VLIST.length;openViewer(VLIST[VIDX],true);const f=$(d<0?'#viewerprev':'#viewernext');if(f)f.focus()}
function openViewer(id,blader){const b=BMAP[id];if(!b)return;const dlg=$('#viewer');const links=koppelLinks(b);
  if(!blader){VIDX=VLIST.indexOf(id);if(VIDX<0){VLIST=[id];VIDX=0}}
  const nav=VLIST.length>1?`<button type="button" class="vnav prev" id="viewerprev" aria-label="Vorige">‹</button><button type="button" class="vnav next" id="viewernext" aria-label="Volgende">›</button><p class="vteller" aria-live="polite">${VIDX+1} / ${VLIST.length}</p>`:'';
  $('#viewerbody').innerHTML=`${isMedia(b)?videoPlayer(b):`<img src="${esc(bsrc(b.bestand))}" alt="${esc(b.bijschrift||b.soort)}">`}<p>${esc(b.bijschrift||'')}</p><p class="small">${b.datum?datumTxt(b.datum)+' · ':''}${esc(b.soort)} · ${bron(b)}</p>${links.length?`<p class="small">Gekoppeld aan: ${links.join(', ')}</p>`:''}${(b.tags||[]).length?`<p class="small">Tags: ${b.tags.map(t=>`<span class="tag">${esc(t)}</span>`).join(' ')}</p>`:''}`;
  $('#viewerbody').insertAdjacentHTML('afterbegin',nav);
  if(!dlg.open){if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','')}}


/* ---------- OVER VVV: oprichting (data.json → oprichting, Delpher) en clubfeiten ---------- */
const datumVrij=d=>{if(!d)return '';const m=String(d).match(/^(\d{4})-(\d{2})-(\d{2})(?:\/(\d{2}))?$/);if(m)return m[4]?`${+m[3]}–${+m[4]} ${MON[+m[2]-1]} ${m[1]}`:fd(m[1]+'-'+m[2]+'-'+m[3]);if(/^\d{4}-\d{2}$/.test(d))return datumTxt(d);return esc(d)}; /* ook een los jaartal ('1985') blijft staan */
function bronRefs(ids){const B=(D.oprichting&&D.oprichting.bronnen)||[],BK=(D.oprichting&&D.oprichting.boeken)||[];const L=(ids||[]).map(id=>B.find(b=>b.id===id)||BK.find(b=>b.id===id)).filter(Boolean);
  return L.length?`<span class="refs">${L.map(b=>b.titel&&b.jaar&&!b.krant?`<span title="${esc(b.notitie||'')}">${esc(b.titel)} (${b.jaar})</span>`:b.url?`<a href="${esc(b.url)}" rel="noopener" target="_blank" title="${esc(b.titel||'')} (Delpher)">${esc(b.krant)} ${fds(b.datum)}</a>`:`${esc(b.krant)} ${fds(b.datum)}`).join(' · ')}</span>`:''}
const wedOp=(d,o)=>M.find(m=>m.d===d&&(!o||m.o===o||m.opp===o||m.n.includes(o)));
function pOver(tab){const t=tab==='oprichting'?'oprichting':'feiten';
  const tb=tabs([['#/vvv','Clubfeiten','feiten'],['#/vvv/oprichting','Oprichting','oprichting']],t);
  return head('Over VVV',`Venlosche Voetbal Vereniging, opgericht op ${D.oprichting?fd(D.oprichting.datum):'7 februari 1903'} in Venlo.`)+`<div class="wrap">${tb}${t==='oprichting'?oprichtingBody():feitenBody()}</div>`}
function oprichtingBody(){const o=D.oprichting;if(!o)return '<p class="empty">Geen gegevens over de oprichting.</p>';
  const opr=o.oprichters||[];
  return `<section class="sec grid2"><div><h2>${esc(o.titel||'De oprichting van VVV')}</h2><p class="lead">${esc(o.samenvatting||'')}</p></div>
   <div class="panel"><dl class="info"><dt>Datum</dt><dd>${fd(o.datum)}</dd>${o.plaats?`<dt>Plaats</dt><dd>${esc(o.plaats.naam)}${o.plaats.adres?', '+esc(o.plaats.adres):''} ${bronRefs(o.plaats.bronnen)}</dd>`:''}
   ${(o.eerste_bestuur||[]).length?`<dt>Eerste bestuur</dt><dd>${o.eerste_bestuur.map(b=>`${esc(b.naam)} <span class="muted">(${esc(b.functie)})</span>`).join('<br>')} ${bronRefs(o.eerste_bestuur_bronnen)}</dd>`:''}</dl></div></section>
  ${(o.verhaal||[]).length?`<section class="sec"><h2>Het verhaal</h2><div class="verhaal">${o.verhaal.map(v=>`<article><h3>${esc(v.kop)}</h3><p>${esc(v.tekst)}</p>${bronRefs(v.bronnen)}</article>`).join('')}</div></section>`:''}
  ${opr.length?`<section class="sec"><h2>De oprichters <small class="muted">(${opr.length})</small></h2><div class="scroll"><table><thead><tr><th scope="col">Naam</th><th scope="col" class="hide-s">Naam in 1953</th><th scope="col">Woonplaats 1953</th><th scope="col">In leven in 1953</th><th scope="col" class="hide-s">Toelichting</th></tr></thead><tbody>${opr.map(x=>{const id=!x.koppeling_onzeker&&persoonOpNaam(x.naam);return `<tr><td>${id?`<a href="${U.person(id)}">${esc(x.naam)}</a>`:esc(x.naam)}</td><td class="hide-s small">${esc(x.naam_1953||'')}</td><td class="small">${esc(x.woonplaats_1953||'')}</td><td class="small">${x.in_leven_1953===true?'ja':x.in_leven_1953===false?'nee':'<span class="muted">onbekend</span>'}</td><td class="hide-s small">${esc(x.notitie||'')}</td></tr>`}).join('')}</tbody></table></div>${o.oprichters_notitie?`<p class="small muted">${esc(o.oprichters_notitie)} ${bronRefs(o.oprichters_bronnen)}</p>`:''}</section>`:''}
  ${(o.tijdlijn||[]).length?`<section class="sec"><h2>Tijdlijn van de beginjaren</h2><ol class="tlijn">${o.tijdlijn.map(x=>`<li><span class="td">${datumVrij(x.datum)}</span><span>${esc(x.tekst)} ${bronRefs(x.bronnen)}</span></li>`).join('')}</ol></section>`:''}
  ${(o.jubilea||[]).length?`<section class="sec"><h2>Jubilea</h2><div class="jub">${o.jubilea.map(j=>{const w=j.wedstrijd&&wedOp(j.wedstrijd.d,j.wedstrijd.o);return `<article class="panel"><p class="kicker">${j.jaar} · ${j.bestaan} jaar VVV · ${datumVrij(j.datum)}</p><p>${esc(j.tekst)}</p>${j.wedstrijd?`<p class="small">Jubileumwedstrijd: ${w?mlink(w,w.n+(w.gf!=null?' '+sc(w):'')):esc(j.wedstrijd.o+' '+(j.wedstrijd.uitslag||''))}</p>`:''}${bronRefs(j.bronnen)}</article>`}).join('')}</div></section>`:''}
  ${o.eerste_nvb_elftal?`<section class="sec"><h2>Het eerste elftal in de NVB-competitie <small class="muted">(${esc(o.eerste_nvb_elftal.seizoen||'')})</small></h2><div class="panel"><p class="opstel">${(o.eerste_nvb_elftal.spelers||[]).map(esc).join(', ')}</p>${o.eerste_nvb_elftal.notitie?`<p class="small muted">${esc(o.eerste_nvb_elftal.notitie)}</p>`:''}${bronRefs(o.eerste_nvb_elftal.bronnen)}</div></section>`:''}
  ${(o.open_vragen||[]).length?`<section class="sec"><h2>Open vragen</h2><p class="small muted">Wat nog niet zeker is. Weet u meer? Dan horen we het graag.</p><ul class="open">${o.open_vragen.map(v=>`<li>${esc(v)}</li>`).join('')}</ul></section>`:''}
  ${(o.boeken||[]).length?`<section class="sec"><h2>Gedrukte bronnen</h2><ul class="boeklijst">${o.boeken.map(b=>`<li><b>${esc(b.titel)}</b> (${b.jaar})${b.notitie?`<br><span class="small muted">${esc(b.notitie)}</span>`:''}</li>`).join('')}</ul></section>`:''}
  ${(o.bronnen||[]).length?`<section class="sec"><h2>Bronnen <small class="muted">(${o.bronnen.length})</small></h2><details><summary>Toon alle krantenartikelen</summary><ul class="bronlijst">${[...o.bronnen].sort((a,b)=>a.datum<b.datum?-1:1).map(b=>`<li><span class="nw small">${fds(b.datum)}</span> <b>${esc(b.krant)}</b> – ${b.url?`<a href="${esc(b.url)}" rel="noopener" target="_blank">${esc(b.titel||'artikel')}</a>`:esc(b.titel||'')}</li>`).join('')}</ul><p class="small muted">De artikelen openen in Delpher (Koninklijke Bibliotheek).</p></details></section>`:''}`}
function feitenBody(){
  const off=M.filter(m=>m.cnt);const t=wgv(off);const op=D.oprichting&&D.oprichting.datum||'1903-02-07';const nu=new Date();
  const jaren=age(op,nu.toISOString().slice(0,10)).y;
  const lvC={};for(const s of Object.values(S)){if(s.n&&s.lv)lvC[s.lv]=(lvC[s.lv]||0)+1}
  const top=(f,k)=>[...P].filter(p=>p[k]).sort((a,b)=>b[k]-a[k])[0];
  const apps=top(0,'apps'),gl=top(0,'g'),mn=[...P].sort((a,b)=>b.min-a.min)[0];
  const tr=[...T].sort((a,b)=>b.ms.length-a.ms.length)[0];
  const pub=off.filter(m=>m.a).sort((a,b)=>b.a-a.a)[0];
  const win=[...off].filter(m=>m.res==='W').sort((a,b)=>(b.gf-b.ga)-(a.gf-a.ga)||b.gf-a.gf)[0];
  const am=M.filter(m=>m.am),first=M.find(m=>m.gf!=null);
  const k=[kpi(jaren,'jaar sinds de oprichting'),kpi(Object.values(S).filter(s=>s.n).length,'seizoenen betaald voetbal'),kpi(nf(t.n),'officiële duels betaald voetbal'),kpi(`${nf(t.W)}-${nf(t.G)}-${nf(t.V)}`,'W-G-V'),kpi(nf(t.gf),'doelpunten'),kpi(nf(am.length),'amateurduels (tellen apart)')];
  const rows=[['Opgericht',`${fd(op)} in Venlo, als Venlosche Voetbal Vereniging · <a href="#/vvv/oprichting">het verhaal</a>`],
    ['Eerste bekende duel',first?mlink(first,first.n+(first.gf!=null?' '+sc(first):''))+` (${fds(first.d)})`:''],
    ['Eerste officiële duel betaald voetbal',FIRST?mlink(FIRST,FIRST.n+' '+sc(FIRST))+` (${fds(FIRST.d)})`:''],
    ['Seizoenen per niveau',Object.entries(lvC).sort((a,b)=>b[1]-a[1]).map(([l,n])=>`${esc(l)}: ${n}`).join(' · ')],
    ['Meeste officiële duels',apps?`${plink(apps)} (${nf(apps.apps)})`:''],['Topscorer aller tijden',gl?`${plink(gl)} (${nf(gl.g)} goals)`:''],
    ['Meeste speelminuten',mn&&mn.minK?`${plink(mn)} (${nf(mn.min)})`:''],['Meeste duels als trainer',tr?`${tlink(tr.n)} (${tr.ms.length})`:''],
    ['Grootste zege',win?mlink(win,win.n+' '+sc(win))+` (${fds(win.d)})`:''],['Publieksrecord',pub?mlink(pub,pub.n)+` · ${nf(pub.a)} toeschouwers (${fds(pub.d)})`:'']].filter(r=>r[1]);
  const cn=D.clubnamen||[];const TL=(STATS&&STATS.tijdlijn)||[];
  const SO={naam:'Naam',begin:'Begin',prijs:'Prijs',promotie:'Promotie',degradatie:'Degradatie',niveau:'Niveau',record:'Record',europa:'Europa'};
  return `<section class="sec"><div class="kpis light">${k.join('')}</div><div class="panel"><dl class="info">${rows.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl></div><p class="small muted">Alle cijfers tellen alleen officiële duels in het betaald voetbal (vanaf 1954): competitie, KNVB-beker, nacompetitie en Europees. Meer in <a href="#/records">Records</a> en <a href="#/palmares">Palmares</a>.</p></section>
  ${cn.length?`<section class="sec"><h2>De naam van de club</h2><div class="scroll"><table><thead><tr><th scope="col">Naam</th><th scope="col">Voluit</th><th scope="col">Periode</th><th scope="col" class="hide-s">Toelichting</th></tr></thead><tbody>${cn.map(c=>`<tr><td><b>${esc(c.naam)}</b></td><td class="small">${esc(c.volledig||'')}</td><td class="small nw">${datumVrij(c.van)} – ${c.tot?datumVrij(c.tot):'nu'}</td><td class="small hide-s">${esc(c.notitie||'')}</td></tr>`).join('')}</tbody></table></div></section>`:''}
  ${TL.length?`<section class="sec"><h2>Tijdlijn van de club</h2><div class="chips" role="group" aria-label="Filter tijdlijn">${['',...new Set(TL.map(x=>x.soort))].map(x=>`<button type="button" class="chip${x===''?' on':''}" data-tl="${x}" aria-pressed="${x===''}">${x?SO[x]||x:'Alles'}</button>`).join('')}</div><ol class="tlijn" id="tl">${TL.map(x=>{const w=x.w&&MID[x.w];return `<li data-soort="${esc(x.soort)}"><span class="td">${datumVrij(x.d)}</span><span><span class="tag k">${esc(SO[x.soort]||x.soort)}</span> ${w?`<a href="${U.match(w)}">${esc(x.tekst)}</a>`:esc(x.tekst)}</span></li>`}).join('')}</ol></section>`:''}`}

/* ---------- router ---------- */
const NAVOF={'':'home',seizoenen:'seizoenen',seizoen:'seizoenen',wedstrijden:'wedstrijden',wedstrijd:'wedstrijden',personen:'personen',speler:'personen',tegenstanders:'tegenstanders',club:'tegenstanders',records:'records',palmares:'palmares',beeldbank:'beeldbank',vvv:'vvv'};
function route(){
  const raw=location.hash||'#/';
  if(!raw.startsWith('#/')){const n=oldToNew(raw);if(n){location.replace(n);return}}
  const parts=raw.slice(2).split('/').map(x=>{try{return decodeURIComponent(x)}catch(e){return x}});const [v,a,b]=parts;
  let html;
  switch(v||''){
    case '':html=pHome();break;
    case 'seizoenen':html=pSeizoenen();break;
    case 'seizoen':{LOGOSEASON=a;const dl=delenVan(a);const dk=dl&&b&&dl.find(x=>x.deel.toLowerCase()===b.toLowerCase());html=dl?pSeizoenDeel(a,dk?dk.deel:null,dk?parts[3]:b):pSeizoen(a,b);break}
    case 'wedstrijden':html=pWedstrijden();break;
    case 'wedstrijd':LOGOSEASON=MID[a]?MID[a].s:'';html=pWedstrijd(a);break;
    case 'personen':html=pPersonen(a);break;
    case 'speler':html=pPersoon(a);break;
    case 'tegenstanders':html=pTegenstanders();break;
    case 'club':html=pClub(a);break;
    case 'records':html=pRecords(a||'');break;
    case 'palmares':html=pPalmares();break;
    case 'beeldbank':html=pBeeldbank();break;
    case 'vvv':html=pOver(a);break;
    default:html=notFound();
  }
  const main=$('#main');main.innerHTML=fixLinks(html);LOGOSEASON='';
  for(const f of main.querySelectorAll('form.filters[id]'))runFilter(f.id);
  const nv=NAVOF[v||'']||'';document.querySelectorAll('[data-nav]').forEach(x=>{if(x.dataset.nav===nv||(nv==='palmares'&&x.dataset.nav==='records'&&x.closest('.mainnav')))x.setAttribute('aria-current','page');else x.removeAttribute('aria-current')});
  const h1=main.querySelector('h1');document.title=(h1&&v?h1.textContent.replace(/\s+/g,' ').trim()+' · ':'')+'Historie VVV-Venlo';
  closeMore();window.scrollTo(0,0);if(h1&&ROUTED){h1.setAttribute('tabindex','-1');h1.focus({preventScroll:true})}ROUTED=true;
}
let ROUTED=false;
function closeMore(){const m=$('#moremenu');if(m){m.hidden=true;$('#morebtn').setAttribute('aria-expanded','false')}}

/* ---------- interactie ---------- */
document.addEventListener('input',e=>{const t=e.target;if(t.dataset&&t.dataset.f){const id=t.dataset.f;FS[id][t.dataset.k]=t.value;FS[id]._lim=(REG[id].lim||300);runFilter(id)}});
document.addEventListener('change',e=>{const t=e.target;if(t.tagName==='SELECT'&&t.dataset.f){const id=t.dataset.f;FS[id][t.dataset.k]=t.value;runFilter(id)}});
document.addEventListener('click',e=>{
  const t=e.target;
  const more=t.closest('[data-more]');if(more){FS[more.dataset.more]._lim=1e9;runFilter(more.dataset.more);return}
  const ss=t.closest('[data-ssort]');if(ss){const k=ss.dataset.ssort;SPS.d=SPS.k===k?-SPS.d:(k==='n'?1:-1);SPS.k=k;$('#spl').innerHTML=spTable();const nb=document.querySelector(`[data-ssort="${k}"]`);if(nb)nb.focus();return}
  const so=t.closest('[data-sort]');if(so){const k=so.dataset.sort;PS.d=PS.k===k?-PS.d:(k==='n'||k==='first'?1:-1);PS.k=k;runFilter('pf');const nb=document.querySelector(`[data-sort="${k}"]`);if(nb)nb.focus();return}
  const tl=t.closest('[data-tl]');if(tl){const v=tl.dataset.tl;document.querySelectorAll('[data-tl]').forEach(b=>{const on=b===tl;b.classList.toggle('on',on);b.setAttribute('aria-pressed',String(on))});document.querySelectorAll('#tl li').forEach(li=>li.hidden=!!v&&li.dataset.soort!==v);return}
  if(t.closest('#viewerprev')){viewerStap(-1);return}
  if(t.closest('#viewernext')){viewerStap(1);return}
  const im=t.closest('[data-beeld]');if(im&&!im.closest('#viewer')){VLIST=viewerLijst(im);openViewer(im.dataset.beeld);return}
  if(t.closest('#viewerclose')){$('#viewer').close();return}
  if(t.id==='viewer'){t.close();return}
  if(t.closest('#morebtn')){const m=$('#moremenu');m.hidden=!m.hidden;$('#morebtn').setAttribute('aria-expanded',String(!m.hidden));if(!m.hidden)m.querySelector('a').focus();return}
  const tr=t.closest('tr[data-href]');if(tr&&!t.closest('a,button,summary')&&!window.getSelection().toString()){location.hash=tr.dataset.href}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMore();
  if($('#viewer').open&&(e.key==='ArrowLeft'||e.key==='ArrowRight')&&!(e.target.closest&&e.target.closest('video,audio,iframe'))){e.preventDefault();viewerStap(e.key==='ArrowLeft'?-1:1)}});
/* vegen op mobiel */
(()=>{let x0=null,y0=null;const v=$('#viewer');v.addEventListener('touchstart',e=>{if(e.touches.length===1){x0=e.touches[0].clientX;y0=e.touches[0].clientY}},{passive:true});
  v.addEventListener('touchend',e=>{if(x0==null)return;const dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.5&&!e.target.closest('video,audio,iframe'))viewerStap(dx<0?1:-1)},{passive:true})})();
const THEMES=['','licht','donker'],TLAB={'':'Automatisch',licht:'Licht',donker:'Donker'};
function setTheme(t){const r=document.documentElement;if(t)r.dataset.theme=t;else delete r.dataset.theme;try{t?localStorage.setItem('vvv-thema',t):localStorage.removeItem('vvv-thema')}catch(e){}const l=$('#themelabel');if(l)l.textContent=TLAB[t];$('#themebtn').setAttribute('aria-label','Kleurmodus: '+TLAB[t]+'. Klik om te wisselen.')}
$('#themebtn').addEventListener('click',()=>{const c=document.documentElement.dataset.theme||'';setTheme(THEMES[(THEMES.indexOf(c)+1)%3])});
setTheme(document.documentElement.dataset.theme||'');
window.addEventListener('hashchange',route);
$('#viewer').addEventListener('close',()=>{$('#viewerbody').innerHTML=''});

/* ---------- laden ---------- */
(async()=>{
  try{
    let v='';try{v=(await (await fetch('../version.json',{cache:'no-store'})).json()).v||''}catch(e){}
    const q=v?'?v='+v:'';
    const [d,bb,cl,st]=await Promise.all([fetch('../data.json'+q).then(r=>r.json()),fetch('../beelden.json'+q).then(r=>r.ok?r.json():null).catch(()=>null),fetch('../clublogos.json'+q).then(r=>r.ok?r.json():null).catch(()=>null),fetch('../stats.json'+q).then(r=>r.ok?r.json():null).catch(()=>null)]);
    if(st)STATS=st;
    if(cl)CLOGO=cl;
    if(bb){BB=bb;for(const b of BB.beelden)BMAP[b.id]=b}
    unpack(d);prepMetAmateur(d);kaartMinuten();buildIds();amateurPrep();
    if(STATS)for(const a of STATS.trainers_amateur||[])if(a.id&&!PERS[a.id])PERS[a.id]={id:a.id,n:a.naam,st:[]};
    const g=$('#gen');if(g&&d.generated)g.textContent='Gegevens bijgewerkt tot en met '+fds(d.generated)+'.';
    route();
  }catch(err){console.error(err);$('#main').innerHTML='<div class="wrap loading">De gegevens konden niet worden geladen. Probeer het later opnieuw.</div>'}
})();
