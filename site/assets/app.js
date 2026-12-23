/* app.js — weergave van de historiesite (site/).
 * Telt niets zelf (besluit Dave 10-12-2026): alle getallen komen uit site/stats.json (STATS) en site/week.json
 * (WEEK). Hier: vaste URL's, links, logo's, beelden uit beelden.json, filters en de pagina's.
 * Ontbreekt een veld, dan is het onbekend: de pagina laat het weg of toont "onbekend", nooit 0.
 */
const $=s=>document.querySelector(s);
/* ---------- instelplek bijdragenformulier (besluit Dave 23-12-2026; zie cloudflare/bijdragen/README.md, "Twee waarden voor de site") ----------
 * url:     basisadres van de Worker zonder pad, bijv. "https://bijdragen.goodoldvenlo.nl" (of het workers.dev-adres);
 *          het formulier roept daarop /start, /deel, /klaar en /afbreken aan (uploaden in stukken)
 * sitekey: de openbare site key van de Turnstile-widget (niet de secret key)
 * Ingericht op 23-12-2026 (Worker vvv-historie-bijdragen, Turnstile-widget voor goodoldvenlo.nl). Beide waarden zijn openbaar.
 * Is een van beide leeg, dan toont #/contact (ook #/bijdragen) alleen de uitleg en het mailadres, zonder formulier. */
const BIJDRAGEN={url:'https://bijdragen.goodoldvenlo.nl',sitekey:'0x4AAAAAAG-lBMWeSybmgAxR'};
const BIJ_MAIL='Info@Good-Old.nl',BIJ_MAX={n:20,per:2048,tot:5120,pogingen:3,pauze:1500},BIJ_EXT=['jpg','jpeg','png','webp','tif','tiff','pdf','mp4','mov'];
const BIJ_TOEST='Ik geef toestemming dit materiaal met naamsvermelding op de site te gebruiken; ik heb de rechten of weet van wie ze zijn';
let BB={beelden:[],index:{persoon:{},wedstrijd:{},seizoen:{},club:{}},hoofd:{}},BMAP={};
let MID={},PERS={},TID={};const REG={},FS={};

/* ---------- vaste ID's en URL's ---------- */
const slug=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const U={home:'#/',match:m=>'#/wedstrijd/'+m.wid,season:s=>'#/seizoen/'+s,sel:s=>'#/seizoen/'+s+'/selectie',person:id=>'#/speler/'+id,club:n=>'#/club/'+encodeURIComponent(n),stadion:id=>'#/stadion/'+encodeURIComponent(id)};
/* stats.json en week.json: kant-en-klare tellingen */
const SS=()=>STATS||{};
const SPL=id=>id&&(SS().spelers||{})[id]||null;
const SZN=sn=>(SS().seizoenen||{})[sn]||null;
const TEG=n=>(SS().tegenstanders||{})[n]||null;
const TRAINERS=()=>SS().trainers||[];
const trVan=id=>TRAINERS().find(x=>x.id===id)||null;
const taVan=id=>(SS().trainers_amateur||[]).find(x=>x.id===id)||null;
function buildIds(){
  for(const m of M)MID[m.wid]=m
  const add=(id,n)=>PERS[id]||(PERS[id]={id,n,st:[]});
  for(const p of P){add(p.id,p.n).p=p}
  for(const x of ST){add(x.id,x.n).st.push(x);if(x.f==='T')TID[x.n]=x.id}
  for(const t of TRAINERS()){const id=t.id||slug(t.naam);add(id,t.naam).t=t;TID[t.naam]=id}
  for(const t of SS().trainers_amateur||[]){const id=t.id||slug(t.naam);add(id,t.naam).ta=t;if(!TID[t.naam])TID[t.naam]=id}
}
const allSeasons=()=>[...new Set([...Object.keys(SS().seizoenen||{}),...Object.keys((D.squads&&D.squads.s)||{}),...Object.keys(D.tables||{}),...M.map(m=>m.s)])].sort();
const seasonFrom=y=>{y=String(y||'');return allSeasons().find(k=>k.startsWith(y))||''};
/* oude hash-vormen (eerste versie van de site) → nieuwe vaste URL's */
const T_OUD=()=>[...TRAINERS()].sort((a,b)=>((a.eerste||{}).d||'')<((b.eerste||{}).d||'')?-1:1);
const O_OUD=()=>Object.entries(SS().tegenstanders||{}).filter(([,v])=>v.betaald).sort((a,b)=>b[1].betaald.wedstrijden-a[1].betaald.wedstrijden).map(([k])=>k);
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
    case 'tijdlijn':return '#/vvv/tijdlijn';
    case 'wedstrijd':{const m=M[+arg];return m?U.match(m):'#/wedstrijden'}
    case 'seizoen':{const s=seasonFrom(arg);return s?U.season(s):'#/seizoenen'}
    case 'selectie':{const s=arg?seasonFrom(arg):((D.squads&&D.squads.cur)||CURS());return s?U.sel(s):'#/seizoenen'}
    case 'speler':{const p=P[+arg];return p?U.person(p.id):'#/personen'}
    case 'trainer':{const t=T_OUD()[+arg];return t&&t.id?U.person(t.id):'#/personen/staf'}
    case 'persoon':{const x=ST[+arg];return x?U.person(x.id):'#/personen/bestuur'}
    case 'club':{const o=O_OUD()[+arg];return o?U.club(o):'#/tegenstanders'}
  }
  return null;
}
const fixLinks=html=>String(html).replace(/(href|data-href)="#([^"\/][^"]*)"/g,(a,attr,h)=>{const n=oldToNew(h);return n?`${attr}="${n}"`:a});

/* ---------- links ---------- */
const CR='<span class="cross" title="overleden"><span aria-hidden="true"> †</span><span class="sr"> (overleden)</span></span>';
const plink=p=>`<a href="${U.person(p.id)}">${esc(p.n)}</a>${p.dd!=null?CR:''}`;
/* persoon op ID (speler, trainer of clubmens); onbekende ID: alleen de naam */
const idlink=(id,naam)=>{const x=PERS[id];const n=naam||(x&&x.n)||id;if(!x)return esc(n);const dead=(x.p&&x.p.dd!=null)||x.st.some(s=>s.dd);return `<a href="${U.person(id)}">${esc(n)}</a>${dead?CR:''}`};
const mlink=(m,t)=>`<a href="${U.match(m)}">${esc(t??m.n)}</a>`;
const tlink=n=>TID[n]?idlink(TID[n],n):esc(n);
const slink=x=>`<a href="${U.person(x.id)}">${esc(x.n)}</a>${x.dd?CR:''}`;
const RESW={W:'winst',G:'gelijk',V:'verlies'};
const resPillR=r=>r?`<span class="res ${r}" title="${RESW[r]}"><span aria-hidden="true">${r}</span><span class="sr">${RESW[r]}</span></span>`:'';
const resPill=m=>resPillR(m.res);
const clink=n=>TEG(n)?`<a href="${U.club(n)}">${esc(n)}</a>`:esc(n);
/* wedstrijdverwijzing uit stats.json/week.json: {w, d, naam, uitslag, c, strafschoppen?} */
const wtxt=r=>r?`${r.naam||''}${r.uitslag?' '+r.uitslag:''}${r.strafschoppen?(penNaRef(r)?' (strafschoppen na afloop '+r.strafschoppen+', zonder invloed op de uitslag)':' (n.s. '+r.strafschoppen+')'):''}`:'';
const penNaRef=r=>{const m=(r.w&&MID[r.w])||(r.d&&MID[r.d]);return !!(m&&penNa(m))};
const wref=(r,t)=>{if(!r)return '';const m=MID[r.w];const tx=t??wtxt(r);return m?`<a href="${U.match(m)}">${esc(tx)}</a>`:esc(tx)};
/* W-G-V-blok uit stats.json: {wedstrijden, W, G, V, W_ns?, V_ns?, voor, tegen} */
const blk=b=>b?`${b.W}-${b.G}-${b.V}`:'';
const dsl=b=>b?`${b.voor}-${b.tegen}`:'';  /* weergave voor-tegen; sorteren op doelsaldo gebruikt stats.json → doelsaldo, de site rekent het verschil niet zelf */
const nsNoot=b=>b&&(b.W_ns||b.V_ns)?` <span class="small muted">(gelijk: ${[b.W_ns?b.W_ns+' gewonnen':'',b.V_ns?b.V_ns+' verloren':''].filter(Boolean).join(', ')} na strafschoppen)</span>`:'';
const lft=l=>l?`${l.jaren} jaar en ${l.dagen} dag${l.dagen===1?'':'en'}`:'';
const lftK=l=>l?`${l.jaren} j ${l.dagen} d`:'';
/* platte tekst uit week.json/stats.json met links (w = wedstrijd, id/ander = persoon, club, seizoen) */
function wtekst(x){let t=esc(x.tekst||'');
  const rep=(name,href)=>{if(!name)return false;const n=esc(name);const i=t.indexOf(n);if(i<0)return false;t=t.slice(0,i)+`<a href="${href}">${n}</a>`+t.slice(i+n.length);return true};
  let pre='';if(x.id&&PERS[x.id]&&!rep(PERS[x.id].n,U.person(x.id)))pre=idlink(x.id)+': ';
  if(x.ander&&PERS[x.ander])rep(PERS[x.ander].n,U.person(x.ander));
  if(x.club&&TEG(x.club))rep(x.club,U.club(x.club));
  if(x.seizoen)rep(x.seizoen,U.season(x.seizoen));
  if(x.w&&MID[x.w]){const m=MID[x.w];if(!rep(m.n+' '+sc(m),U.match(m))&&!rep(m.n,U.match(m)))t+=` <a href="${U.match(m)}" class="small">(wedstrijd)</a>`}
  return pre+t}
/* ---------- beelden ---------- */
/* toeschouwers: duels zonder publiek (matches[].zonder_publiek, bv. coronamaatregelen) tonen dat in plaats van 0 */
const zpTxt=m=>m&&m.zonder_publiek?'zonder publiek ('+m.zonder_publiek+')':'';
const bsrc=p=>p||'';  /* paden in beelden.json/clublogos.json zijn relatief aan site/ */
function beeldenVan(type,id){const ids=(BB.index[type]||{})[id]||[];const h=((BB.hoofd||{})[type]||{})[id];
  const list=ids.map(x=>BMAP[x]).filter(Boolean);list.sort((a,b)=>(b.id===h)-(a.id===h));
  return list.map(b=>{const k=(b.koppelingen||[]).find(k=>k.type===type&&k.id===id)||{};return {...b,cap:k.bijschrift||b.bijschrift||'',kthumb:k.thumb,pos:k.positie}})}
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
function fig(b,cls='',pid){if(isMedia(b))return videoTile(b,cls);const pos=pid&&((b.koppelingen||[]).find(k=>k.type==='persoon'&&k.id===pid)||{}).positie;
  return `<figure class="${cls}"><button type="button" class="imgbtn" data-beeld="${esc(b.id)}" aria-label="Vergroot: ${esc(b.cap||b.soort)}"><img loading="lazy" src="${esc(bsrc(b.kthumb||b.thumb||b.bestand))}" alt="${esc(b.cap||b.soort)}"></button><figcaption>${pos?`<strong>Op de foto: ${esc(pos)}.</strong> `:''}${b.cap?esc(b.cap)+' ':''}${b.datum?`<span class="muted">${datumTxt(b.datum)}</span> `:''}${bron(b)}</figcaption></figure>`}
/* beelden op datum: eigen datum, anders de datum van de gekoppelde wedstrijd; beelden zonder datum achteraan */
const bDatum=b=>{const d=String(b.datum||'');if(/^\d{4}/.test(d))return d;const w=(b.koppelingen||[]).find(k=>k.type==='wedstrijd'&&/^\d{4}-\d{2}-\d{2}/.test(k.id));return w?w.id:''};
const opDatum=L=>L.map((b,i)=>[b,bDatum(b),i]).sort((a,b)=>(!a[1])-(!b[1])||(a[1]<b[1]?-1:a[1]>b[1]?1:a[2]-b[2])).map(x=>x[0]);
function gallery(list,title='Foto’s',pid){if(!list.length)return '';return `<section class="sec"><h2>${title}</h2><div class="gal">${list.map(b=>fig(b,'',pid)).join('')}</div></section>`}

/* ---------- clublogo's ---------- */
const LALIAS={'AZ Alkmaar':'AZ','AFC Ajax':'Ajax','Heerenveen':'SC Heerenveen','Sc Heerenveen':'SC Heerenveen','sc Heerenveen':'SC Heerenveen','Cambuur Leeuwarden':'SC Cambuur','SC Cambuur-Leeuwarden':'SC Cambuur','Stormvogels Telstar':'Telstar','PSV 2':'PSV'};
let LOGOSEASON='',CLOGO={};/* clublogo's: site/clublogos.json {club:{standaard,periodes:[{bestand,van,tot}]}}; logo van het seizoen waar mogelijk */
/* logo bij een seizoen: stats.json → logo_per_seizoen[seizoen][club] (verzoek 15). Ontbreekt de club in dat
   seizoen, dan geen logo maar de clubkleuren (ccol). Zonder seizoen (clubpagina, lijsten): het huidige logo uit clublogos.json. */
const vvvKey=n=>/^(VVV|FC VVV|VVV-Venlo|SC VVV '03|VVV '03)$/.test(n)?'VVV-Venlo':n;
function logoOf(n,sn){sn=sn==='-'?'':(sn||LOGOSEASON);const ck=vvvKey(n);
  const LPS=SS().logo_per_seizoen;if(sn&&LPS&&LPS[sn]){const f=LPS[sn][ck]||LPS[sn][n];return f?bsrc(f):''}
  const base=ck.replace(/^Jong /,'').replace(/ 2$/,'');const keys=[ck,LALIAS[ck],base,LALIAS[base]].filter(Boolean);
  for(const k of keys){const c=CLOGO[k];if(!c)continue;const f=c.standaard||((c.periodes||[]).find(x=>!x.tot)||{}).bestand;if(f)return bsrc(f)}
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
const lvS=sn=>((SZN(sn)||{}).niveau)||D.levels[sn]||((D.tables||{})[sn]&&D.tables[sn].competitie)||'';
const labS=sn=>((SZN(sn)||{}).label)||D.labels[sn]||'';
const isAmS=sn=>{const z=SZN(sn);return !(z&&z.betaald)&&(!!(z&&z.amateur)||!!((D.tables||{})[sn]&&D.tables[sn].amateur)||M.some(m=>m.s===sn&&m.am))};
const plekS=sn=>(SZN(sn)||{}).plek||null;
const soortTxt=m=>m.am&&m.competitie?m.competitie+(m.gestaakt?' · gestaakt':''):(m.soort==='toernooi'&&m.toernooi?m.toernooi:tname(m));
/* aantal rijen van de door de bezoeker gefilterde lijst (het enige wat de site zelf telt) */
const rijen=(n,een,meer)=>`<p class="summary" role="status"><b>${nf(n)}</b> ${n===1?een:meer}</p>`;
/* optelling van de zichtbare rijen van een door de bezoeker gefilterde wedstrijdlijst (AFSPRAKEN, besluit Dave 10-12-2026) */
function rijSom(rows){let w=0,g=0,v=0,f=0,a=0,n=0;for(const m of rows){if(m.gf==null)continue;n++;f+=m.gf;a+=m.ga;if(m.res==='W')w++;else if(m.res==='G')g++;else if(m.res==='V')v++}
  return `<p class="summary" role="status"><b>${nf(rows.length)}</b> ${rows.length===1?'wedstrijd':'wedstrijden'}${n?` · ${w}-${g}-${v} · doelpunten ${f}-${a}`:''}</p>`}
/* ---------- gedeelde sorteerbare tabel: zelfde bediening als bij spelers (knop in de kolomkop, pijltje, Enter) ----------
   sTable(id,{rows,cols:[{k,l,c,key,d}],row,def,tie,lim,cls}). key(rij) geeft een waarde uit data/stats (getal, tekst of een
   lijst daarvan); null of '' = onbekend en staat altijd onderaan. d = eerste richting bij een klik (1 oplopend, -1 aflopend).
   Zonder def blijft de volgorde van rows staan tot de bezoeker een kolom kiest. Kolommen zonder key zijn niet sorteerbaar. */
const SORT={},STAB={};
const sNull=x=>x==null||x===''||(typeof x==='number'&&isNaN(x));
const sCmp=(x,y)=>{if(Array.isArray(x)){for(let i=0;i<x.length;i++){const a=x[i],b=(y||[])[i];if(sNull(a)!==sNull(b))return sNull(a)?1:-1;const c=sNull(a)?0:sCmp(a,b);if(c)return c}return 0}
  return typeof x==='string'&&typeof y==='string'?x.localeCompare(y,'nl'):x<y?-1:x>y?1:0};
function sTableHtml(id){const o=STAB[id],st=SORT[id]||{};const c=st.k&&o.cols.find(x=>x.k===st.k);let rows=o.rows;
  if(c&&c.key)rows=rows.map((x,i)=>[x,c.key(x),i]).sort((a,b)=>{const na=sNull(a[1]),nb=sNull(b[1]);if(na!==nb)return na?1:-1;return (na?0:sCmp(a[1],b[1])*st.d)||(o.tie?o.tie(a[0],b[0]):0)||a[2]-b[2]}).map(x=>x[0]);
  const lim=o.lim||rows.length;
  const th=x=>{const cl=x.c?` class="${x.c}"`:'';if(!x.key)return `<th scope="col"${cl}>${x.l}</th>`;const on=st.k===x.k;
    return `<th scope="col"${cl} aria-sort="${on?(st.d<0?'descending':'ascending'):'none'}"><button type="button" class="sortbtn" data-gsort="${id}" data-sk="${x.k}">${x.l}${on?(st.d<0?' ↓':' ↑'):''}</button></th>`};
  return `<table${o.cls?` class="${o.cls}"`:''}><thead><tr>${o.cols.map(th).join('')}</tr></thead><tbody>${rows.slice(0,lim).map(o.row).join('')}</tbody></table>`}
function sTable(id,o){STAB[id]=o;if(!SORT[id])SORT[id]={...(o.def||{k:null,d:1})};return `<div class="scroll" id="st-${id}">${sTableHtml(id)}</div>`}
function sKlik(b){const id=b.dataset.gsort,k=b.dataset.sk,o=STAB[id],st=SORT[id];if(!o||!st)return;const c=o.cols.find(x=>x.k===k)||{};
  st.d=st.k===k?-st.d:(c.d||1);st.k=k;const el=document.getElementById('st-'+id);if(el)el.innerHTML=fixLinks(sTableHtml(id));
  const nb=document.querySelector(`[data-gsort="${id}"][data-sk="${k}"]`);if(nb)nb.focus()}
const uitslagKey=m=>m.gf==null?null:[m.gf,-m.ga];
function matchTable(ms,o={}){
  if(!ms.length)return '<p class="empty">Geen wedstrijden met deze keuze.</p>';
  const lim=o.lim||ms.length;
  const cols=[{k:'d',l:'Datum',key:m=>m.d,d:-1},{k:'o',l:'Wedstrijd',key:m=>m.o},{k:'u',l:'Uitslag',c:'n',key:uitslagKey,d:-1},{k:'r',l:'<span class="sr">Resultaat</span>'},{k:'so',l:'Soort',c:'hide-s',key:m=>soortTxt(m)},
    ...(o.tr?[{k:'tr',l:'Trainer',c:'hide-s',key:m=>m.tr||null}]:[]),{k:'a',l:'Publiek',c:'n hide-s',key:m=>m.zonder_publiek?null:(m.a||null),d:-1}];
  return `${sTable(o.more||o.id||'mt',{rows:ms,cols,lim,cls:'mt',row:m=>`<tr class="${m.fr?'fr':''}${m.am?' am':''}${m.c==='X'?' xx':''}" data-href="${U.match(m)}"><td class="nw">${fds(m.d)}</td><td><span class="clubcell">${badge(m.o,'',m.s)}${mlink(m)}</span>${m.teruggetrokken?' <span class="tag k" title="VVV trok zich terug; telt als nederlaag">teruggetrokken</span>':''}${m.gestaakt?' <span class="tag k" title="gestaakt; telt niet mee">gestaakt</span>':m.c==='X'?' <span class="tag k">telt niet mee</span>':''}${m.am?' <span class="tag k">amateur</span>':''}${m.soort==='toernooi'?' <span class="tag k">toernooi</span>':''}</td><td class="n score">${m.gf==null?'–':sc(m)}${penTag(m)}</td><td>${m.res?resPill(m):''}</td><td class="hide-s small">${esc(soortTxt(m))}</td>${o.tr?`<td class="hide-s small">${m.tr?esc(m.tr):''}</td>`:''}<td class="n hide-s">${m.zonder_publiek?`<span class="zp" title="${esc(zpTxt(m))}">zonder publiek</span>`:m.a?nf(m.a):''}</td></tr>`})}${ms.length>lim?`<p><button type="button" class="btn" data-more="${o.more}">Toon alle wedstrijden</button></p>`:''}`;
}
/* strafschoppenserie (m.pen = [VVV, tegenstander]); uitslag gf/ga blijft de stand na 90/120 min */
const penSc=m=>m.pen?(m.h?m.pen[0]+'-'+m.pen[1]:m.pen[1]+'-'+m.pen[0]):'';
const penWin=m=>m.pen?m.pen[0]>m.pen[1]:null;
/* extra competitie 1983 (data.json → extra_competitie[s].vvv[].w): na elk duel een serie voor extra doelpunten, zonder invloed op de uitslag (Dave 19-12-2026) */
const penNa=m=>{if(!m.pen)return false;const X=(D.extra_competitie||{})[m.s];return !!(X&&(X.vvv||[]).some(x=>x.w===m.wid))};
const penNaTxt=m=>`Strafschoppen na afloop: ${penSc(m)} (extra doelpunten, geen invloed op de uitslag)`;
/* bolletjes per ploeg (groen = benut, rood = gemist), alleen als het verloop (pv) bekend is */
const penDots=(m,vvvSide)=>{if(!m.pv)return '';const L=(vvvSide?m.pv.vvv:m.pv.tegen)||[];if(!L.length)return '';
  return `<div class="pdots" role="img" aria-label="Strafschoppen: ${L.map(x=>(x.p?x.p+' ':'')+(x.r?'benut':'gemist')).join(', ')}">${L.map(x=>`<span class="pd ${x.r?'ok':'mis'}" title="${esc((x.p?x.p+': ':'')+(x.r?'benut':(x.hoe||'gemist')))}"></span>`).join('')}</div>`};
const penTag=m=>m.pen&&!penNa(m)?` <span class="ns" title="na strafschoppen ${penSc(m)}${penWin(m)?', VVV wint de serie':', VVV verliest de serie'}">n.s. ${penSc(m)}</span>`:'';

/* ---------- filters (dynamisch; de aantallen zijn rijen van de gefilterde lijst) ---------- */
function filterBlock(id,cfg){REG[id]=cfg;if(!FS[id]||FS[id]._k!==cfg.key)FS[id]={_k:cfg.key,_lim:cfg.lim||300,...(cfg.init||{})};const st=FS[id];
  return `<form class="filters" id="${id}" role="search" aria-label="${esc(cfg.label||'Filters')}" onsubmit="return false">${cfg.facets.map(f=>`<label>${f.label}<select data-f="${id}" data-k="${f.key}" id="${id}-${f.key}"></select></label>`).join('')}${cfg.search?`<label class="grow">${cfg.search.label}<input type="search" data-f="${id}" data-k="q" value="${esc(st.q||'')}" placeholder="${esc(cfg.search.ph)}" autocomplete="off"></label>`:''}</form><div id="${id}-res"></div>`}
function runFilter(id){const cfg=REG[id],st=FS[id];if(!cfg||!document.getElementById(id))return;
  const pass=(x,ex)=>Object.entries(cfg.preds).every(([k,f])=>k===ex||!st[k]||f(x,st[k]));
  for(const f of cfg.facets)facetFill(id+'-'+f.key,cfg.items,pass,f.key,f.opts(),st[f.key]||'');
  const rows=cfg.items.filter(x=>pass(x,null));cfg._rows=rows;$('#'+id+'-res').innerHTML=fixLinks(cfg.render(rows,st._lim,id));}
const QSYN={wisselbeker:'wisselschild',zilverenbal:'zilverenbal',beker:'beker'};const qMatch=q=>{q=q.trim().toLowerCase();let qn=NRM(q);for(const [a,b] of Object.entries(QSYN))qn=qn.replace(a,b);return m=>m.o.toLowerCase().includes(q)||m.n.toLowerCase().includes(q)||(qn.length>2&&(NRM(m.toernooi).includes(qn)||NRM(m.competitie).includes(qn)||NRM(soortTxt(m)).includes(qn)||NRM(m.rd).includes(qn)))||m.d.includes(q)||fds(m.d).toLowerCase().includes(q)||(m.lu||[]).some(l=>P[l[0]].n.toLowerCase().includes(q))||(m.ev||[]).some(e=>(e.p||'').toLowerCase().includes(q))||(!!m.teruggetrokken&&q.length>3&&'teruggetrokken · vvv trok zich terug'.includes(q))};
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
/* soortfilter: betaald voetbal per type, amateurtijd per type, en toernooien op naam */
function soortPast(m,v){if(v==='O')return m.cnt;if(v==='A')return !!m.am;if(v==='AO')return !!m.am&&OFF.has(m.c);
  if(v==='GS')return !!m.gestaakt&&!m.am;if(v==='a:GS')return !!m.gestaakt&&!!m.am;
  /* teruggetrokken telt gewoon mee (eigen soort en 'alle officiële' blijven); dit is een extra keuze */
  if(v==='TT')return !!m.teruggetrokken&&!m.am;if(v==='a:TT')return !!m.teruggetrokken&&!!m.am;
  if(v==='T')return !!m.toernooi;if(v.startsWith('a:'))return !!m.am&&m.c===v.slice(2)&&!m.toernooi&&!m.gestaakt;if(v.startsWith('t:'))return m.toernooi===v.slice(2);return m.c===v&&!m.am&&!m.toernooi&&!m.gestaakt}
const matchPreds={bc:(m,v)=>v==='v'?bcV(m)>0:v==='1'?bcU(m)<2:v==='2'?bcU(m)>=2:true,s:(m,v)=>m.s===v,c:(m,v)=>soortPast(m,v),h:(m,v)=>String(m.h)===v,r:(m,v)=>m.res===v,o:(m,v)=>m.o===v,tr:(m,v)=>m.tr===v,q:(m,v)=>qMatch(v)(m)};
const F={
  c:items=>({key:'c',label:'Soort',opts:()=>{const ks=['C','B','P','E','V','X','O'];const toer=[...new Set(items.filter(m=>m.toernooi).map(m=>m.toernooi))].sort();
    return [['','Alle soorten'],['O','Betaald voetbal – alle officiële',m=>m.cnt],...ks.filter(k=>items.some(m=>m.c===k&&!m.am&&!m.toernooi&&!m.gestaakt)).map(k=>[k,'Betaald voetbal – '+D.types[k],m=>m.c===k&&!m.am&&!m.toernooi&&!m.gestaakt]),...(items.some(m=>m.gestaakt&&!m.am)?[['GS','Betaald voetbal – gestaakt (telt niet mee)',m=>m.gestaakt&&!m.am]]:[]),...(items.some(m=>m.teruggetrokken&&!m.am)?[['TT','Betaald voetbal – VVV trok zich terug',m=>m.teruggetrokken&&!m.am]]:[]),
      ...(items.some(m=>m.am)?[['A','Amateurtijd – alle duels',m=>m.am],['AO','Amateurtijd – alle officiële',m=>m.am&&OFF.has(m.c)],...ks.filter(k=>items.some(m=>m.c===k&&m.am&&!m.toernooi&&!m.gestaakt)).map(k=>['a:'+k,'Amateurtijd – '+D.types[k],m=>m.c===k&&m.am&&!m.toernooi&&!m.gestaakt]),...(items.some(m=>m.gestaakt&&m.am)?[['a:GS','Amateurtijd – gestaakt (telt niet mee)',m=>m.gestaakt&&m.am]]:[]),...(items.some(m=>m.teruggetrokken&&m.am)?[['a:TT','Amateurtijd – VVV trok zich terug',m=>m.teruggetrokken&&m.am]]:[])]:[]),
      ...(toer.length>1?[['T','Toernooien – alle',m=>!!m.toernooi]]:[]),
      ...toer.map(t=>['t:'+t,'Toernooi – '+t,m=>m.toernooi===t])]}}),
  h:()=>({key:'h',label:'Thuis/uit',opts:()=>[['','Thuis en uit'],['1','Thuis',m=>m.h],['0','Uit',m=>!m.h]]}),
  bc:()=>({key:'bc',label:'Bronnen',opts:()=>[['','Alle wedstrijden'],['v','Met verschillen tussen bronnen',m=>bcV(m)>0],['1','Uitslag nog niet door twee bronnen bevestigd',m=>bcU(m)<2],['2','Uitslag door twee of meer bronnen bevestigd',m=>bcU(m)>=2]]}),
  r:()=>({key:'r',label:'Resultaat',opts:()=>[['','Alle resultaten'],['W','Winst',m=>m.res==='W'],['G','Gelijk',m=>m.res==='G'],['V','Verlies',m=>m.res==='V']]}),
  s:items=>({key:'s',label:'Seizoen',opts:()=>[['','Alle seizoenen'],...[...new Set(items.map(m=>m.s))].sort().reverse().map(s=>[s,s,m=>m.s===s])]}),
  tr:items=>({key:'tr',label:'Trainer',opts:()=>[['','Alle trainers'],...trainersOf(items).map(t=>[t,t,m=>m.tr===t])]}),
};
function matchFilter(id,items,o={}){const facets=[...(o.season?[F.s(items)]:[]),F.c(items),...(o.tr&&trainersOf(items).length>1?[F.tr(items)]:[]),F.h(),F.r(),...(o.bron?[F.bc()]:[])];
  return filterBlock(id,{key:o.key||id,label:'Wedstrijden filteren',items,preds:matchPreds,facets,search:{label:'Zoek tegenstander of speler',ph:o.ph||'bijv. Roda of Graef'},lim:o.lim||300,
    render:(rows,lim,fid)=>{const list=o.newest?[...rows].reverse():rows;return rijSom(rows)+matchTable(list,{lim,more:fid,tr:o.tr&&trainersOf(items).length>1})}})}

/* ---------- HOME: intro (opzet van het vroegere ChatGPT-ontwerp) + startscherm uit week.json ---------- */
const HNIV={'Eredivisie':1,'Hoofdklasse A':.8,'Eerste Divisie':.62,'1e Klasse D':.62,'Tweede Divisie':.38};
function seasonBand(){
  const ks=Object.keys(SS().seizoenen||{}).sort();if(!ks.length)return '';const cur=ks[ks.length-1];
  const ere={};for(const e of SS().erelijst||[])(ere[e.seizoen]=ere[e.seizoen]||[]).push(e);
  const band=ks.map(s=>{const z=SZN(s)||{};const am=!z.betaald;const h=am?.3:(HNIV[z.niveau]||.5);const pr=(ere[s]||[]).filter(e=>e.soort==='kampioen'||e.soort==='bekerwinnaar'||e.soort==='toernooi');
    const prom=/Promotie/.test(z.label||'');const star=pr.length?'★':prom?'▲':'';const p=z.plek;
    const lab=`${s}, ${am?'amateurtijd':''}${z.niveau?(am?', ':'')+z.niveau:''}${p?', '+p.plaats+'e van '+p.van:''}${(ere[s]||[]).length?', '+ere[s].map(e=>e.prijs).join(', '):''}${prom?', promotie':''}`;
    return `<a href="${U.season(s)}" class="${s===cur?'cur':''}${am?' am':''}" style="height:${h*100}%" aria-label="${esc(lab)}" title="${esc(lab)}">${star?`<span class="star" aria-hidden="true">${star}</span>`:''}</a>`}).join('');
  return `<div class="seasonband" style="--n:${ks.length}">${band}</div><div class="bandaxis"><span>${esc(ks[0])}</span><span class="hide-s">klik op een seizoen</span><span>${esc(cur)}</span></div>
   <p class="legend small"><span><i style="height:14px"></i> Eredivisie</span> <span><i style="height:9px"></i> Eerste Divisie / 1e Klasse</span> <span><i style="height:5px"></i> Tweede Divisie</span> <span><i class="am" style="height:4px"></i> amateurtijd</span> <span>★ titel, beker of toernooi</span> <span>▲ promotie</span></p>`}
function nextBand(){const f=WEEK&&WEEK.volgende_wedstrijd;if(!f)return '';
  const home=f.h?'VVV-Venlo':f.o,away=f.h?f.o:'VVV-Venlo';const dg=f.dagen;
  const when=dg==null?'':dg===0?'vandaag':dg===1?'morgen':dg>1?`over ${dg} dagen`:'';
  const e=f.eerdere;const cs='-';/* nog te spelen: het huidige logo (clublogos.json) */
  const items=(f.feiten||[]).map(x=>{const v=x.ws&&x.ws.length?`<span class="form">${x.ws.map(r=>{const m=MID[r.w];return m?`<a href="${U.match(m)}" title="${esc(m.n+' '+r.uitslag+' · '+fds(m.d))}">${resPillR(r.resultaat)}</a>`:resPillR(r.resultaat)}).join('')}</span>`:wtekst(x);return `<li><span class="tag">${esc(x.kop)}</span><span>${v}</span></li>`}).join('');
  return `<section class="band nextm"><div class="wrap"><div class="nm-grid">
   <div class="nm-card"><div class="nm-lab">Volgende wedstrijd${when?' · '+when:''}</div>
    <div class="nm-teams">${badge(home,'lg',cs)}<span>${esc(home)}</span><b>–</b><span>${esc(away)}</span>${badge(away,'lg',cs)}</div>
    <div class="nm-when">${fd(f.d)}${f.t?' · '+esc(f.t):''} · ${esc(D.types[f.c]||'Competitie')}${f.note?` · <span>${esc(f.note)}</span>`:''}</div>
    ${e&&e.wedstrijden?`<p class="small">${nf(e.wedstrijden)} eerdere officiële duels: ${blk(e)} (W-G-V), doelsaldo ${dsl(e)}.</p>`:''}
    ${TEG(f.o)?`<p class="small"><a href="${U.club(f.o)}">Alle duels tegen ${esc(f.o)} →</a></p>`:''}</div>
   ${items?`<div><h2>Weetjes over ${esc(f.o)}</h2><ul class="nm-facts">${items}</ul></div>`:''}
  </div></div></section>`}
function homeMeer(){
  const W=WEEK||{};const t=SS().totalen||{};const b=t.betaald,a=t.amateur;
  const eo=t.eerste_officiele_betaald,eb=t.eerste_bekende_wedstrijd;
  const intro=b?`Alle ${nf(b.wedstrijden)} officiële wedstrijden in het betaald voetbal sinds ${eo?esc(seasonOf(eo.d)):'1954'}, met opstellingen, doelpunten en toeschouwers: ${nf(b.W)} gewonnen, ${nf(b.G)} gelijk, ${nf(b.V)} verloren, ${nf(b.voor)} doelpunten.${a?` Daarnaast ${nf(a.wedstrijden)} officiële duels uit de amateurtijd${eb?' (oudste bekende wedstrijd: '+fds(eb.d)+')':''}`:''}${t.oefenduels!=null?` en ${nf(t.oefenduels)} oefenduels`:''}.`:'';
  const wk=W.week;
  const dw=(W.deze_week||[]).slice().sort((x,y)=>x.d.slice(5)<y.d.slice(5)?-1:x.d.slice(5)>y.d.slice(5)?1:x.d<y.d?-1:1).map(r=>{const m=MID[r.w];return `<li><span class="yr">${r.d.slice(0,4)}</span><span>${wref(r,r.naam)}<br><span class="muted small">${fdk(r.d)} · ${esc(m?tname(m):(D.types[r.c]||''))}</span></span><span class="r">${r.rond?`<span class="tag">${r.jaren} jaar</span> `:''}<span class="score">${esc(r.uitslag||'')}</span></span></li>`}).join('');
  const last=[...M].filter(m=>m.gf!=null).slice(-5).reverse();
  const ww=(W.weetjes_week||[]).map(i=>(W.weetjes||[])[i]).filter(Boolean);
  const ms=W.mijlpalen||[];const vw=W.volgende_wedstrijd;
  const msPanel=vw?`<div class="panel"><h2>Mijlpalen in aantocht</h2><p class="kicker">Volgende wedstrijd: ${fd(vw.d)}${vw.t?' '+esc(vw.t):''} · ${esc(vw.n)}${vw.note?' ('+esc(vw.note)+')':''}</p>${ms.length?`<ul class="list">${ms.slice(0,10).map(x=>`<li class="two"><span class="tag">${esc(x.label||'')}</span><span>${wtekst(x)}${x.afstand>0&&x.bij?`<br><span class="muted small">${fds(x.bij.d)} · ${esc(x.bij.n||'')}</span>`:''}</span></li>`).join('')}</ul>`:'<p class="muted">Geen ronde mijlpalen binnen bereik.</p>'}${W.laatste_wedstrijd?`<p class="small muted">Stand na ${fds(W.laatste_wedstrijd.d)} (${wref(W.laatste_wedstrijd)}).</p>`:''}</div>`:'';
  const jub=(W.jubilea||[]).map(j=>`<li><span class="yr sm">${fdk(j.d)}</span><span>${wtekst(j)}</span><span class="r"><span class="tag">${j.jaren} jaar</span></span></li>`).join('');
  return `${nextBand()}
  <section class="hero intro"><div class="wrap"><h2 class="introh">De historie in cijfers</h2>${intro?`<p class="lead">${intro}</p>`:''}${seasonBand()}</div></section>
  <section class="sec wrap grid2">
   <div class="stack"><div class="panel"><h2>Laatste uitslagen</h2><ul class="list">${last.map(m=>`<li class="${m.fr?'fr':''}"><span class="clubcell">${badge(m.o,'',m.s)}</span><span>${mlink(m)}<br><span class="muted small">${fds(m.d)} · ${esc(tname(m))}</span></span><span class="r"><span class="score">${sc(m)}</span> ${m.res?resPill(m):''}</span></li>`).join('')}</ul></div></div>
   <div class="stack">${ww.length?`<div class="panel"><h2>Weetjes van de week</h2><div class="facts">${ww.map(f=>`<div class="fact"><b>${esc(f.kop)}</b><span>${wtekst(f)}</span></div>`).join('')}</div></div>`:''}
    ${msPanel}
    <div class="panel"><h2>Komende jubilea</h2><p class="kicker">Komende 8 weken · club, huidige selectie en trainer</p>${jub?`<ul class="list">${jub}</ul>`:'<p class="muted">Geen ronde jubilea in de komende weken.</p>'}</div></div>
  </section>`;
}

/* ---------- SEIZOENEN ---------- */
/* trainers van een seizoen, beide tijdperken: stats.json (seizoenen, trainers, trainers_amateur) + staf uit data.json */
function trainersVan(sn){const L=[...(((SZN(sn)||{}).trainers)||[])];
  for(const t of [...TRAINERS(),...(SS().trainers_amateur||[])])if((t.per_seizoen||{})[sn]&&!L.includes(t.naam))L.push(t.naam);
  for(const x of ST)if(x.f==='T'&&(x.s||[]).includes(sn)&&!L.includes(x.n))L.push(x.n);
  return L}
/* shirtkleur van een seizoen: data.json → clubkleuren (per periode, los van de clubnaam); geen periode = niet vastgelegd */
/* per seizoensdeel (veld deel, 22-12-2026; alleen 1954-55): de periode met dat deel, anders die zonder deel */
const kleurL=sn=>(D.clubkleuren||[]).filter(x=>(x.seizoenen||[]).includes(sn));
const kleurP=(sn,deel)=>{const L=kleurL(sn);return (deel&&L.find(x=>x.deel===deel))||L.find(x=>!x.deel)||L[0]||null};
const kleurS=(sn,deel)=>{const c=kleurP(sn,deel);return c?c.tekst:''};
/* kleuren uit de tekst (bijv. rood-wit, rood-blauw, blauw-wit) */
const kleurKleuren=t=>String(t||'').toLowerCase().split(/[-\s/]+/).map(w=>KLEUR[w]).filter(Boolean);
const deelPloeg=(sn,deel)=>((delenVan(sn)||[]).find(y=>y.deel===deel)||{}).ploeg||'';
/* seizoen met meer dan één kleur (per deel): kleine stalen met de kleuren en een tooltip */
function kleurMulti(sn){const L=kleurL(sn);if(new Set(L.map(x=>x.tekst)).size<2)return '';
  const D2=delenVan(sn)||[];const volg=x=>x.deel?D2.findIndex(y=>y.deel===x.deel):-1;
  const L2=[...L].sort((a,b)=>volg(a)-volg(b));const tip=L2.map(x=>`${x.tekst} (${x.deel?(deelPloeg(sn,x.deel)||x.deel):'overige delen'})`).join(' · ');
  return ` <span class="kmulti" title="Kleuren: ${esc(tip)}" aria-label="Kleuren: ${esc(tip)}" role="img">${L2.map(x=>{const k=kleurKleuren(x.tekst);return `<span style="background:linear-gradient(90deg,${k[0]||'var(--geel)'} 50%,${k[1]||k[0]||'#111'} 50%)"></span>`}).join('')}</span>`}
/* kleurband en regel bovenaan de seizoenspagina: alleen bij een andere kleur dan geel-zwart */
function kleurHero(sn,deel){const c=kleurP(sn,deel);if(!c||/geel/i.test(c.tekst))return {cls:'',st:'',noot:''};const k=kleurKleuren(c.tekst);
  const pl=c.deel?deelPloeg(sn,c.deel):'';
  return {cls:` kband${/rood/i.test(c.tekst)&&/wit/i.test(c.tekst)?' rw':''}`,st:k.length>=2?` style="--k1:${k[0]};--k2:${k[1]}"`:'',
    noot:`<p class="small rwnoot"><span class="rwblok" aria-hidden="true"></span>${pl?esc(pl):'VVV'} speelde in ${esc(c.tekst)} (${c.deel?esc(sn):`${esc(c.van.slice(0,4))}–${esc((c.tot||'').slice(5)||'nu')}`}).</p>`}}
/* kleurstreep in het seizoensoverzicht: rood-wit, blauw-wit (als de data het noemt), anders geel-zwart (besluit Dave 11-12-2026) */
const kleurKlasT=k=>/rood/i.test(k)&&/blauw/i.test(k)?'k-rb':/rood/i.test(k)?'k-rw':/blauw/i.test(k)?'k-bw':'k-gz';const kleurKlas=sn=>kleurKlasT(kleurS(sn));
/* seizoenen zonder vastgelegde kleur (dan toont de site geel-zwart); alleen weergave, uit clubkleuren afgeleid */
const kleurOpen=()=>allSeasons().filter(s=>!kleurP(s));
function pSeizoenen(){
  const ks=allSeasons().reverse();
  return head('Seizoenen','Alle seizoenen van VVV, van de amateurtijd tot nu. Kies een seizoen voor de stand, alle wedstrijden en de selectie.')+`<section class="sec wrap"><div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col">Niveau</th><th scope="col" class="n">Plek</th><th scope="col" class="hide-s">Prijzen en bijzonderheden</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="hide-s">Trainer(s)</th></tr></thead><tbody>${ks.map(k=>{const z=SZN(k)||{};const p=z.plek;const b=z.betaald,a=z.amateur;
    return `<tr data-href="${U.season(k)}" class="${kleurKlas(k)}"><td class="nw"><span class="clubcell">${badge('VVV-Venlo','',k)}<a href="${U.season(k)}">${esc(k)}</a></span>${kleurMulti(k)}${delenVan(k)?` <span class="tag k">${[...new Set(delenVan(k).map(x=>x.bond))].map(esc).join(' + ')}</span>`:''}${isAmS(k)&&!delenVan(k)?aTag(z.bond):''}</td><td class="small">${esc(lvS(k))}</td><td class="n">${plekTxt(p)}</td><td class="hide-s">${labTags(labS(k))}${(SS().erelijst||[]).filter(e=>e.seizoen===k&&(e.tijdperk==='A'||e.soort==='toernooi')).map(e=>` <span class="tag lab-kampioen"${e.tijdperk==='A'?' title="amateurtijd"':''}>★ ${esc(e.prijs)}</span>`).join('')}</td><td class="n nw">${b?blk(b):a?`<span class="muted" title="amateurduels">${blk(a)}</span>`:''}</td><td class="n hide-s">${b?dsl(b):a?`<span class="muted">${dsl(a)}</span>`:''}</td><td class="small hide-s">${trainersVan(k).map(tlink).join(', ')}</td></tr>`}).join('')}</tbody></table></div><p class="small muted">(A): amateurtijd, met de bond waarin VVV speelde (LVB, NBVB, NVB, KNVB). Grijs: officiële duels uit de amateurtijd (tellen apart).</p><p class="small muted kleurlegenda">Kleur van het shirt: ${(()=>{const G=new Map();for(const x of D.clubkleuren||[]){if(!G.has(x.tekst))G.set(x.tekst,[]);G.get(x.tekst).push(x)}
      return [...G].map(([t,L])=>`<span class="kkey ${kleurKlasT(t)}"></span> ${esc(t)} (${L.map(x=>x.deel?`${esc(x.van.slice(0,4))}-${esc(x.van.slice(7))}${deelPloeg(x.van,x.deel)?', '+esc(deelPloeg(x.van,x.deel)):''}`:`${esc(x.van.slice(0,4))}–${esc((x.tot||'').slice(5)||'nu')}`).join(', ')})`).join(' ')})()}${kleurOpen().length?' <span class="kkey k-gz"></span> nog niet vastgelegd (getoond als geel-zwart)':''}. Het logo is het VVV-logo van dat seizoen.${Object.values(SS().seizoenen||{}).some(z=>z.plek&&z.plek.bron)?' * Eindplaats volgens een bron (de bron staat in de tooltip).':''}</p></section>`;
}
/* tweepuntensysteem: in de data heeft een standregel dan op plek 10 de verliespunten (DATAMODEL, Stand) */
const puntenNoot=rows=>(rows||[]).some(r=>r.length>10&&r[10]!=null)?'<p class="small ptnoot"><b>Tweepuntensysteem:</b> 2 punten voor een overwinning, 1 voor een gelijkspel.</p>':'';
const standRows=(rows,sn)=>rows.map(r=>`<tr${r[9]?' class="me"':''}><td class="n">${esc(r[0]||'–')}</td><td><span class="clubcell">${badge(r[1],'',sn)}${r[9]?`<b>${esc(r[1])}</b>`:clink(r[1])}</span></td><td class="n">${r[2]}</td><td class="n">${r[3]}</td><td class="n">${r[4]}</td><td class="n">${r[5]}</td><td class="n hide-s">${r[6]}-${r[7]}</td><td class="n"><b>${esc(r[8])}</b></td></tr>`).join('');
/* bronregel onder een stand; tables[s].link (url van de bron, bijv. Delpher) maakt er een link van */
const standBron=t=>{if(!t.src&&!t.link)return '';const ok=t.link&&/^https?:\/\//i.test(t.link)&&!/historie\.vvv-venlo\.nl/i.test(t.link);const tx=esc(t.src||'bron');return `<p class="small muted standsrc">Stand: ${ok?`<a href="${esc(t.link)}" rel="noopener" target="_blank">${tx}</a>`:tx}</p>`};
/* plek van VVV (stats.json → seizoenen[s].plek); met een bron (eindplaats volgens een bron) staat die in de tooltip */
const plekTxt=p=>p?`<b${p.bron?` title="Eindplaats volgens ${esc(p.bron)}"`:''}>${esc(p.plaats)}</b><span class="muted small">/${p.van}</span>${p.bron?'<sup class="muted" aria-hidden="true">*</sup>':''}`:'';
/* kop van een stand: tussenstand (tables[s].tussenstand) of eindstand; eindplaats volgens een bron (tables[s].eindplaats) onder de stand */
const standKop=(t,dflt)=>t&&t.tussenstand?'Tussenstand van '+fds(t.tussenstand):dflt;
const eindNoot=t=>{const e=t&&t.eindplaats;return e&&e.plaats!=null?`<p class="small eindplaats">Eindplaats VVV: <b>${esc(e.plaats)}e</b>${e.clubs?' van '+esc(e.clubs):''}${e.bron?` (bron: ${esc(e.bron)})`:''}</p>`:''};
const STANDKOP='<thead><tr><th scope="col" class="n">#</th><th scope="col">Club</th><th scope="col" class="n">Gs</th><th scope="col" class="n">W</th><th scope="col" class="n">G</th><th scope="col" class="n">V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="n">Ptn</th></tr></thead>';
function standTable(sn){const t=(D.tables||{})[sn];if(!t)return '';const cur=sn===CURS()&&!!(D.fixtures||[]).length;const rnd=Math.max(...t.rows.map(r=>+r[2]||0));
  return `<section class="sec"><h2>${cur?`Tussenstand na speelronde ${rnd}`:standKop(t,'Eindstand')} ${esc(D.levels[sn]||t.competitie||'')}</h2><div class="scroll"><table class="stand">${STANDKOP}<tbody>${standRows(t.rows,sn)}</tbody></table></div>${eindNoot(t)}${puntenNoot(t.rows)}${t.amateur?'<p class="small muted">Amateurcompetitie: telt niet mee in de statistieken van het betaald voetbal.</p>':''}${standBron(t)}${t.notitie?`<p class="small muted standnoot">${esc(t.notitie)}</p>`:''}</section>`}
function standBlock(t,title,noot,sn){return `<section class="sec"><h2>${title}</h2><div class="scroll"><table class="stand">${STANDKOP}<tbody>${standRows(t.rows,sn)}</tbody></table></div>${eindNoot(t)}${noot!=null?noot:puntenNoot(t.rows)}${standBron(t)}${t.notitie?`<p class="small muted standnoot">${esc(t.notitie)}</p>`:''}</section>`}
/* hoofdfoto van een seizoen: eerste teamfoto (hoofdbeeld eerst), anders het eerste beeld dat geen audio/video is */
const HTF={};function hoofdTeamfoto(sn){if(!(sn in HTF)){const tf=beeldenVan('seizoen',sn);HTF[sn]=tf.find(b=>b.soort==='teamfoto')||tf.find(b=>!isMedia(b))||null}return HTF[sn]}
function teamFoto(sn){const main=hoofdTeamfoto(sn);if(!main)return '';return `<section class="sec">${fig(main,'teamfoto')}${rijenHtml(main)}</section>`}
const persoonOpNaam=n=>{if(!n)return null;if(PERS[slug(n)])return slug(n);const t=Object.values(PERS).filter(x=>x.n===n);return t.length===1?t[0].id:null};
/* ---------- seizoen in delen (seizoen_delen: alleen 1954-1955) ---------- */
/* tag amateurseizoen in het seizoensoverzicht: "(A)" plus de bond uit stats.json → seizoenen[s].bond */
const BONDNAAM={LVB:'Limburgsche Voetbalbond',NBVB:'Noord-Brabantsche Voetbalbond',NVB:'Nederlandsche Voetbalbond',KNVB:'Koninklijke Nederlandsche Voetbalbond'};
const aTag=bd=>` <span class="tag k" title="amateurtijd${bd?', '+esc(BONDNAAM[bd]||bd):''}">(A)${bd?' '+esc(bd):''}</span>`;
const delenVan=sn=>{const d=(D.seizoen_delen||{})[sn];return d&&d.length?d:null};
const DEFDEEL='KNVB';
const deelLabel=y=>y.label||(y.fase?`${y.bond} (${y.fase.replace(/ \(afgebroken\)/,'')})`:y.bond);
const Ud=(sn,dk,tab)=>'#/seizoen/'+sn+'/'+dk.toLowerCase()+(tab?'/'+tab:'');
const maandJ=d=>d?MON[+d.slice(5,7)-1]+' '+d.slice(0,4):'';
const snav=(sn,tab)=>{const ks=allSeasons(),i=ks.indexOf(sn);const L=k=>tab==='selectie'?U.sel(k):U.season(k);return `<p class="seanav">${i>0?`<a href="${L(ks[i-1])}" rel="prev">← ${ks[i-1]}</a>`:'<span></span>'}${i<ks.length-1?`<a href="${L(ks[i+1])}" rel="next">${ks[i+1]} →</a>`:''}</p>`};
function pSeizoenDeel(sn,dk,tab){
  const dl=delenVan(sn);const x=dl.find(y=>y.deel===dk)||dl.find(y=>y.deel===DEFDEEL)||dl[0];dk=x.deel;
  /* duels van dit deel: de lijst wedstrijden (wid's) uit seizoen_delen, los van de getoonde ploegnaam */
  const ids=new Set(x.wedstrijden||[]);const all=M.filter(m=>m.s===sn&&ids.has(m.wid));
  const isAm=!!x.amateur;const stand=x.stand==='tables'?(D.tables||{})[sn]:x.stand;const me=stand&&stand.rows&&stand.rows.find(r=>r[9]);
  const coaches=x.trainer?[x.trainer]:trainersOf(all.filter(m=>m.cnt||m.am));
  /* kerncijfers van een deel: de regel van VVV in de stand van dat deel (brongegevens, geen eigen telling) */
  const DL=((SZN(sn)||{}).delen||[]).find(y=>y.deel===dk);const k=[];if(DL){k.push(kpi(DL.wedstrijden,DL.tijdperk==='A'?'officiële duels (amateurs, tellen apart)':'officiële duels'),kpi(blk(DL),'W-G-V'),kpi(dsl(DL),'doelsaldo'));if(me)k.push(kpi(`${me[0]}e`,`in de ${x.stand==='tables'?esc(lvS(sn)||x.competitie):esc(x.bond)}`));const tp=(DL.topscorers||[])[0];if(tp)k.push(kpi(tp.goals,`${esc(tp.naam)}, clubtopscorer`))}else if(me){k.push(kpi(me[2],isAm?'competitieduels (amateurs, tellen apart)':'competitieduels'),kpi(`${me[3]}-${me[4]}-${me[5]}`,'W-G-V in de competitie'),kpi(`${me[6]}-${me[7]}`,'doelsaldo'),kpi(`${me[0]}e`,`in de ${x.stand==='tables'?esc(lvS(sn)||x.competitie):esc(x.bond)}`))}
  const dpm=x.doelpuntenmakers&&Object.entries(x.doelpuntenmakers).sort((a,b)=>b[1]-a[1]);
  if(DL);else if(dpm&&dpm.length)k.push(kpi(dpm[0][1],`${esc(dpm[0][0])}, clubtopscorer`));
  else if(x.deel===DEFDEEL){const z=SZN(sn);const tp=z&&(z.topscorers||[])[0];if(tp)k.push(kpi(tp.goals,`${esc(tp.naam)}, clubtopscorer (heel seizoen)`))}
  const keuze=`<div class="deelkeuze" role="group" aria-label="Kies een deel van het seizoen">${dl.map(y=>`<a href="${Ud(sn,y.deel,tab)}"${y.deel===dk?' aria-current="page"':''}><b>${esc(deelLabel(y))}</b><span>${esc(y.ploeg)} · ${maandJ(y.van)} – ${maandJ(y.tot)}</span></a>`).join('')}</div>`;
  const sub=`${esc(x.ploeg)} · ${esc(x.bond)} · ${esc(x.competitie)}${x.van&&x.tot?' · '+fds(x.van)+' – '+fds(x.tot):''}${coaches.length?' · Trainer'+(coaches.length>1?'s':'')+': '+coaches.map(tlink).join(', '):''}`;
  let body='';
  if(tab==='selectie')body=deelSelectie(x);
  else body=`${x.deel===DEFDEEL?prijzenTrainers(sn):''}${stand?standBlock(stand,x.stand==='tables'?standKop(stand,'Eindstand')+' '+esc(lvS(sn)||x.competitie):(/afgebroken/i.test(x.competitie)?'Stand bij het afbreken · ':standKop(stand,'Eindstand')+' ')+esc(x.competitie),null,sn):''}<section class="sec"><h2>Wedstrijden ${esc(x.bond)}</h2>${all.length?matchFilter('sf',all,{key:'s'+sn+dk,tr:1,lim:1000}):'<p class="muted">Geen wedstrijden.</p>'}</section>${dpm&&dpm.length?`<section class="sec"><h2>Doelpuntenmakers</h2><p class="small muted">Per wedstrijd onbekend; alleen het totaal over dit deel.</p><ol class="rank">${dpm.map(([n,g])=>`<li>${persoonOpNaam(n)?`<a href="${U.person(persoonOpNaam(n))}">${esc(n)}</a>`:esc(n)} <span class="muted">${g} goal${g>1?'s':''}</span></li>`).join('')}</ol></section>`:''}${x.deel===DEFDEEL?seasonPlayers(sn):''}${gallery(opDatum(beeldenVan('seizoen',sn).filter(b=>b.id!==(hoofdTeamfoto(sn)||{}).id)),'Beelden uit dit seizoen')}`;
  return `<section class="hero${kleurHero(sn,x.deel).cls}"${kleurHero(sn,x.deel).st}><div class="wrap"><p class="crumb"><a href="#/seizoenen">Seizoenen</a></p><h1 tabindex="-1" class="clubh">${badge('VVV-Venlo','lg',sn)}<span>Seizoen ${esc(sn)}</span></h1>${kleurHero(sn,x.deel).noot}<p class="labels">${labTags(labS(sn))}</p>${keuze}<p class="sub">${sub}</p>${x.notitie?`<p class="small">${esc(x.notitie)}</p>`:''}<div class="kpis">${k.join('')}</div>${snav(sn,tab)}</div></section>
  <div class="wrap">${teamFoto(sn)}${tabs([[Ud(sn,dk,''),'Wedstrijden en stand',''],[Ud(sn,dk,'selectie'),'Selectie','selectie']],tab||'')}${body}</div>`;
}
const sqImg=(id,n,extra='')=>{const f=id?beeldenVan('persoon',id).find(b=>!isMedia(b)):null;return `<span class="sq-img">${f?`<img loading="lazy" src="${esc(bsrc(f.kthumb||f.thumb||f.bestand))}" alt="">`:`<span class="sq-ph" aria-hidden="true">${esc(String(n||'').split(' ').filter(w=>!TV.has(w.toLowerCase())).map(w=>w[0]).join('').slice(0,3))}</span>`}${extra}</span>`};
const LINIES=[['K','Keepers'],['V','Verdedigers'],['M','Middenvelders'],['A','Aanvallers'],['','Positie onbekend']];
function deelSelectie(x){const rows=x.selectie||[];
  const card=r=>{const p=r.i!=null?P[r.i]:null;const id=(p&&p.id)||r.id||persoonOpNaam(r.naam);const n=(p&&p.n)||r.naam;const tag=id?'a':'div';
    return `<${tag} class="sq"${id?` href="${U.person(id)}"`:''}>${sqImg(id,n)}<b>${esc(n)}${p&&p.dd!=null?' †':''}</b><small>${r.officieel?`${r.officieel} officiële duel${r.officieel>1?'s':''}`:'geen officieel duel'}${r.goals?` · ${r.goals} goal${r.goals>1?'s':''}`:''}${r.oefen?` · ${r.oefen} oefenduel${r.oefen>1?'s':''}`:''}${r.notitie?`<br><em>${esc(r.notitie)}</em>`:''}</small></${tag}>`};
  const lines=LINIES.map(([k,l])=>{const r=rows.filter(y=>(y.pos||'')===k);return r.length?`<h3 class="sqh">${l}</h3><div class="sqgrid">${r.map(card).join('')}</div>`:''}).join('');
  return `<section class="sec"><h2>Selectie ${esc(x.ploeg)} (${esc(x.bond)})</h2><p class="small muted">Alle spelers die in dit deel van het seizoen voor ${esc(x.ploeg)} speelden.${x.selectie_bron?' '+esc(x.selectie_bron):''}</p>${lines}</section>`}
/* prijzen en trainers van een seizoen: stats.json → erelijst, trainers[]/trainers_amateur[].per_seizoen */
const SOORTP={kampioen:'Kampioen',bekerwinnaar:'Bekerwinnaar',periodetitel:'Periodetitel',toernooi:'Toernooi'};
function prijzenTrainers(sn,ploeg){
  const E=(SS().erelijst||[]).filter(e=>e.seizoen===sn);
  const prom=/Promotie/.test(labS(sn))&&!E.some(e=>e.soort==='kampioen');
  const T=[...TRAINERS().map(t=>({t,am:false})),...(SS().trainers_amateur||[]).map(t=>({t,am:true}))].filter(x=>(x.t.per_seizoen||{})[sn]);
  const namen=new Set(T.map(x=>x.t.naam));const zonder=((SZN(sn)||{}).trainers||[]).filter(n=>!namen.has(n));
  if(!E.length&&!prom&&!T.length&&!zonder.length)return '';
  const foto=id=>{const f=id?beeldenVan('persoon',id).find(b=>!isMedia(b)):null;return f?`<img loading="lazy" src="${esc(bsrc(f.kthumb||f.thumb||f.bestand))}" alt="">`:`<span class="sq-ph" aria-hidden="true">${esc(String((PERS[id]||{}).n||'').split(' ').filter(w=>!TV.has(w.toLowerCase())).map(w=>w[0]).join('').slice(0,3))}</span>`};
  const pr=E.map(e=>`<li class="prijs"><span class="ster" aria-hidden="true">★</span><span><b>${esc(e.prijs)}</b> <span class="tag k">${esc(SOORTP[e.soort]||e.soort)}</span>${e.tijdperk==='A'?' <span class="tag k">amateurtijd</span>':''}${e.wedstrijd?`<br><span class="small">Finale: ${wref(e.wedstrijd)} (${fds(e.wedstrijd.d)})</span>`:''}</span></li>`).join('')+(prom?`<li class="prijs"><span class="ster" aria-hidden="true">▲</span><span><b>Promotie</b>${(D.nacompetitie||{})[sn]?' <span class="small">via de nacompetitie</span>':''}</span></li>`:'');
  const tr=T.map(({t,am})=>{const r=t.per_seizoen[sn];const id=t.id||TID[t.naam];return `<a class="trk" href="${id?U.person(id):'#/personen/staf'}"><span class="sq-img">${foto(id)}</span><span><b>${esc(t.naam)}</b><span class="small">${r.wedstrijden} officiële ${am?'amateurduel':'duel'}${r.wedstrijden===1?'':'s'} · ${blk(r)} · ${dsl(r)}</span>${(t.periodes||[]).filter(x=>x.interim&&seasonOf(x.van.d)===sn).length?'<span class="tag k">interim</span>':''}</span></a>`}).join('')+zonder.map(n=>`<span class="trk"><span class="sq-img">${foto(TID[n])}</span><span><b>${tlink(n)}</b><span class="small">geen officieel duel bekend</span></span></span>`).join('');
  return `<section class="sec grid2 pt-blok">${E.length||prom?`<div class="panel"><h2>Prijzen</h2><ul class="prijzen">${pr}</ul><p class="small"><a href="#/palmares">Naar de prijzenkast</a></p></div>`:''}${tr?`<div class="panel"><h2>Trainer${T.length+zonder.length>1?'s':''}</h2><div class="trks">${tr}</div><p class="small muted">W-G-V: officiële duels in dit seizoen met deze trainer.</p></div>`:''}</section>`}
function pSeizoen(sn,tab){
  if(!allSeasons().includes(sn))return notFound();
  const z=SZN(sn)||{};const b=z.betaald,a=z.amateur;const p=z.plek;const coaches=z.trainers||trainersOf(M.filter(m=>m.s===sn&&(m.cnt||m.am)));
  const zv=(SS().voorzitters||{})[sn]||[]; /* stats.json → voorzitters[seizoen] = [{id,naam,rol}] */
  const NC=(D.nacompetitie||{})[sn];if(tab==='nacompetitie'&&!NC)tab='';const XC=(D.extra_competitie||{})[sn];if(tab==='extra'&&!XC)tab='';const PT=(D.periodetitels||{})[sn]||[];
  const k=[];
  if(b){k.push(kpi(b.wedstrijden,'officiële duels'),kpi(blk(b),`W-G-V${b.competitie?' · competitie '+blk(b.competitie):''}`),kpi(dsl(b),'doelsaldo'))}
  if(p)k.push(kpi(`${esc(p.plaats)}e`,`${sn===CURS()&&(D.fixtures||[]).length?'nu, ':''}van ${p.van} in de ${esc(lvS(sn))}`));
  const tp=(z.topscorers||[])[0];if(tp&&tp.goals)k.push(kpi(tp.goals,`${esc(tp.naam)}, clubtopscorer`));
  if(a)k.push(kpi(a.wedstrijden,`amateurduel${a.wedstrijden>1?'s':''} (${blk(a)}, ${dsl(a)})${b?' · tellen apart':''}`));
  if(z.thuispubliek&&z.thuispubliek.gemiddeld)k.push(kpi(nf(z.thuispubliek.gemiddeld),'gemiddeld thuispubliek (competitie)'));
  const cn=(D.clubnamen||[]).find(c=>(c.seizoenen||[]).includes(sn));
  const sub=`${cn?'Clubnaam: '+esc(cn.naam)+' · ':''}${isAmS(sn)?'Amateurtijd · ':''}${esc(lvS(sn))}${coaches.length?' · Trainer'+(coaches.length>1?'s':'')+': '+coaches.map(tlink).join(', '):''}${zv.length?' · '+(zv.length>1?'Voorzitters':'Voorzitter')+': '+zv.map(x=>idlink(x.id,x.naam)+(x.rol&&x.rol!=='voorzitter'?` <span class="muted">(${esc(x.rol)})</span>`:'')).join(', '):''}${z.oefenduels?` · ${z.oefenduels} oefenduel${z.oefenduels>1?'s (tellen':' (telt'} niet mee)`:''}`;
  let body='';
  if(tab==='selectie')body=selectieBody(sn);
  else if(tab==='nacompetitie')body=nacompBody(sn,NC);
  else if(tab==='extra')body=extraBody(sn,XC);
  else{const ncw=new Set([...(NC?ncDuels(sn,NC).map(m=>m.wid):[]),...(XC?(XC.vvv||[]).map(x=>x.w).filter(Boolean):[])]);const all=M.filter(m=>m.s===sn&&!ncw.has(m.wid));
    body=`${prijzenTrainers(sn)}${periodeBlok(PT)}${standTable(sn)}<section class="sec"><h2>Wedstrijden</h2>${XC?`<p class="small muted">De duels in de ${esc(XC.naam||'extra competitie').replace(/^E/,'e')} staan onder <a href="${U.season(sn)}/extra">Extra competitie</a>.</p>`:''}${NC?`<p class="small muted">De duels van VVV in de ${esc(NC.naam||'nacompetitie').replace(/^N/,'n')} staan onder <a href="${U.season(sn)}/nacompetitie">Nacompetitie</a>.</p>`:''}${all.length?matchFilter('sf',all,{key:'s'+sn,tr:1,lim:1000}):'<p class="muted">'+(sn>=CURS()?'Nog geen wedstrijden gespeeld.':'Van dit seizoen zijn (nog) geen wedstrijden van VVV ingevoerd; alleen de eindstand.')+'</p>'}</section>${seasonPlayers(sn)}${gallery(opDatum(beeldenVan('seizoen',sn).filter(b=>b.id!==(hoofdTeamfoto(sn)||{}).id)),'Beelden uit dit seizoen')}`}
  return `<section class="hero${kleurHero(sn).cls}"${kleurHero(sn).st}><div class="wrap"><p class="crumb"><a href="#/seizoenen">Seizoenen</a></p><h1 tabindex="-1" class="clubh">${badge('VVV-Venlo','lg',sn)}<span>Seizoen ${esc(sn)}</span></h1>${kleurHero(sn).noot}<p class="labels">${labTags(labS(sn))}</p><p class="sub">${sub}</p><div class="kpis">${k.join('')}</div>${snav(sn,tab)}</div></section>
  <div class="wrap">${teamFoto(sn)}${tabs([[U.season(sn),NC?'Competitie':'Wedstrijden en stand',''],...(NC?[[U.season(sn)+'/nacompetitie',ncLabel(NC),'nacompetitie']]:[]),...(XC?[[U.season(sn)+'/extra','Extra competitie','extra']]:[]),[U.sel(sn),'Selectie','selectie']],tab||'')}${body}</div>`;
}
/* periodetitels (data.json → periodetitels[seizoen]) */
const RANG=['','eerste','tweede','derde','vierde'];
function periodeBlok(PT){if(!PT.length)return '';return `<section class="sec"><div class="panel periode"><h2>Periodetitel${PT.length>1?'s':''}</h2>${PT.map(x=>{const w=x.beslist&&M.find(m=>m.d===x.beslist);return `<p><b>VVV won de ${RANG[x.periode]||x.periode+'e'} periode</b>${x.beslist?`, beslist op ${w?mlink(w,fds(x.beslist)):fds(x.beslist)}`:''}.${x.notitie?` ${esc(x.notitie)}`:''}</p>${(x.bronnen||[]).length?`<p class="small muted">Bron: ${x.bronnen.map(esc).join('; ')}</p>`:''}`}).join('')}</div></section>`}
/* spelers van een seizoen: stats.json → seizoenen[s].selectie (+ kaarten uit spelers[id].<blok>.per_seizoen) */
const minTxt=(min,bek,n)=>bek?nf(min)+(bek<n?'*':''):'';
function seizoenRijen(sn){const z=SZN(sn);if(!z)return [];const blok=z.betaald?'betaald':'amateur';
  return (z.selectie||[]).filter(r=>r.wedstrijden||r.goals).map(r=>{const ps=((SPL(r.id)||{})[blok]||{}).per_seizoen||{};const x=ps[sn]||{};return {...r,geel:x.geel,rood:x.rood}})}
function seasonPlayers(sn){const rows=seizoenRijen(sn);if(!rows.length)return '';SPROWS=rows;const am=!SZN(sn).betaald;
  return `<section class="sec"><h2>Spelers in officiële duels${am?' (amateurtijd)':''}</h2>${am?'<p class="small muted">De opstellingen uit de amateurtijd komen uit krantenverslagen en zijn vaak onvolledig.</p>':''}<p class="small muted">Sorteer met de kolomkoppen. Een * bij de minuten: niet van elk duel bekend.</p><div id="spl">${spTable()}</div></section>`}
/* sorteerbare spelerstabel bij een seizoen */
let SPROWS=[],SPS={k:'a',d:-1};
function spTable(){const key={n:r=>r.naam,a:r=>r.wedstrijden,st:r=>r.basis,min:r=>r.minuten_bekend?r.minuten:-1,g:r=>r.goals,y:r=>r.geel||0,r:r=>r.rood||0};
  const rows=[...SPROWS].sort((x,y)=>{const a=key[SPS.k](x),b=key[SPS.k](y);return ((a<b?-1:a>b?1:0)*SPS.d)||(y.wedstrijden-x.wedstrijden)||(y.goals-x.goals)||x.naam.localeCompare(y.naam)});
  const th=(k,l,c='n')=>`<th scope="col" class="${c}" aria-sort="${SPS.k===k?(SPS.d<0?'descending':'ascending'):'none'}"><button type="button" class="sortbtn" data-ssort="${k}">${l}${SPS.k===k?(SPS.d<0?' ↓':' ↑'):''}</button></th>`;
  return `<div class="scroll"><table><thead><tr>${th('n','Speler','')}${th('a','Duels')}${th('st','Basis','n hide-s')}${th('min','Minuten','n hide-s')}${th('g','Goals')}${th('y','Geel')}${th('r','Rood')}</tr></thead><tbody>${rows.map(r=>`<tr><td>${idlink(r.id,r.naam)}</td><td class="n">${r.wedstrijden}</td><td class="n hide-s">${r.basis}</td><td class="n hide-s">${minTxt(r.minuten,r.minuten_bekend,r.wedstrijden)}</td><td class="n">${r.goals||''}</td><td class="n">${r.geel||''}</td><td class="n">${r.rood||''}</td></tr>`).join('')}</tbody></table></div>`}
function selectieBody(sn){const z=SZN(sn)||{};const rows=z.selectie||[];const isCur=sn===(D.squads&&D.squads.cur);
  const opLijst=new Set(isCur&&D.squad&&D.squad.p?D.squad.p.map(q=>(P[q.i]||{}).id):[]);
  const gone=r=>!!r.vertrokken||(isCur&&opLijst.size>0&&!opLijst.has(r.id));
  const pos=r=>r.pos||((PERS[r.id]||{}).p||{}).pos||'';
  const card=r=>{const pp=(PERS[r.id]||{}).p;
    return `<a class="sq${gone(r)?' gone':''}" href="${U.person(r.id)}"${r.zonder_duel&&(r.bronnen||[]).length?` title="Bron: ${esc(r.bronnen.join('; '))}"`:''}>${sqImg(r.id,r.naam,r.nr?`<span class="sq-nr"><span class="sr">rugnummer </span>${esc(r.nr)}</span>`:'')}<b>${esc(r.naam)}${pp&&pp.dd!=null?' †':''}</b><small>${r.wedstrijden?`${r.wedstrijden} duel${r.wedstrijden>1?'s':''}${r.goals?` · ${r.goals} goal${r.goals>1?'s':''}`:''}`:r.zonder_duel?'geen duel bekend · volgens een bron':(isCur?'nog geen officieel duel':'geen officieel duel dit seizoen')}${gone(r)&&isCur?' · vertrokken':''}${r.niet_op_lijst?' · niet op de selectielijst':''}</small></a>`};
  const lines=LINIES.map(([k,l])=>{const r=rows.filter(x=>!gone(x)&&pos(x)===k);return r.length?`<h3 class="sqh">${l}</h3><div class="sqgrid">${r.map(card).join('')}</div>`:''}).join('');
  const weg=rows.filter(gone);
  if(!rows.length)return `<section class="sec"><h2>Selectie ${esc(sn)}</h2><p class="muted">Van dit seizoen is geen selectie bekend.</p></section>`;
  return `<section class="sec"><h2>Selectie ${esc(sn)}</h2><p class="small muted">${z.selectie_officieel?(isCur?'De officiële selectie per linie, met rugnummers. Spelers die dit seizoen speelden maar niet meer in de selectie staan, staan onder ‘Vertrokken’.':'De selectie per linie, aangevuld met alle spelers die dit seizoen een officieel duel speelden.'):'Van dit seizoen is geen officiële selectielijst ingevoerd; hier staan alle spelers die in een officieel duel speelden.'}</p>${lines}${(()=>{const zb=[...new Set(rows.filter(x=>x.zonder_duel).flatMap(x=>x.bronnen||[]))];return zb.length?`<p class="small muted">Spelers zonder bekend duel staan erbij volgens: ${zb.map(esc).join('; ')}.</p>`:''})()}${weg.length&&isCur?`<h3 class="sqh">Vertrokken</h3><div class="sqgrid">${weg.map(card).join('')}</div>`:''}${z.selectie_officieel?`<p class="small muted">Bron selectie: ${isCur?esc((D.squad||{}).src||''):esc(((D.squads&&D.squads.srcs)||{})[sn]||'ESPN')}.${(((D.squads||{}).bronnen||{})[sn]||[]).length?` Aanvullende bron${D.squads.bronnen[sn].length>1?'nen':''}: ${D.squads.bronnen[sn].map(b=>b.link&&/^https?:/.test(b.link)&&!/historie\.vvv-venlo\.nl/.test(b.link)?`<a href="${esc(b.link)}" rel="noopener" target="_blank">${esc(b.naam)}</a>`:esc(b.naam)).join('; ')}.`:''} Posities: voetbal.com.</p>`:''}</section>`}

/* ---------- WEDSTRIJDEN ---------- */
function pWedstrijden(){return head('Wedstrijden','Alle wedstrijden, nieuwste eerst. De keuzes tonen tussen haakjes hoeveel wedstrijden er overblijven.')+`<section class="sec wrap">${matchFilter('mf',M,{season:1,newest:1,bron:1,ph:'bijv. Roda, Graef of 1959'})}</section>`}
/* nacompetitie in poulevorm (data.json → nacompetitie[seizoen]): per groep stand en uitslagen, finale alleen uitslagen */
/* duels van VVV in een nacompetitie: de lijst wedstrijden, plus duels van dat seizoen met de naam van een groep als
   competitie (bijv. een ongeldig verklaard duel, type X, in de promotiecompetitie 1923 of de degradatiecompetitie 1914) */
function ncDuels(sn,NC){const ids=new Set(NC.wedstrijden||[]);const gn=new Set([NC.naam,...(NC.groepen||[]).map(g=>g.naam)].filter(Boolean));
  return M.filter(m=>m.s===sn&&(ids.has(m.wid)||(m.competitie&&gn.has(m.competitie))))}
/* naam van de tab: promotie- of degradatiecompetitie als de naam dat zegt, anders nacompetitie */
const ncLabel=NC=>/degradatie/i.test(NC.naam||'')?'Degradatiecompetitie':/promotie/i.test(NC.naam||'')?'Promotiecompetitie':'Nacompetitie';
function nacompBody(sn,NC){const vvvM=ncDuels(sn,NC);
  const isV=c=>/^(VVV|FC VVV|VVV-Venlo|SC VVV '03)$/.test(c);
  const noot=NC.punten_winst===2?'<p class="small ptnoot"><b>Tweepuntensysteem:</b> 2 punten voor een overwinning, 1 voor een gelijkspel.</p>':'';
  const club=c=>`<span class="clubcell">${badge(c)}${isV(c)?`<b>${esc(c)}</b>`:clink(c)}</span>`;
  const vvvDuel=(g,u)=>{const v=isV(u[0])?0:isV(u[1])?1:-1;if(v<0)return null;const o=u[1-v];return (g.wedstrijden||[]).map(w=>MID[w]).find(m=>m&&m.o===o&&!!m.h===(v===0)&&m.gf===u[2+v]&&m.ga===u[3-v])||null};
  const groep=g=>{const ux=g.uitslagen||[];
    const tab=`<div class="scroll"><table class="ncuit"><thead><tr><th scope="col">Thuis</th><th scope="col" class="n">Uitslag</th><th scope="col">Uit</th></tr></thead><tbody>${ux.map(u=>{const m=vvvDuel(g,u);const sc2=`${u[2]}-${u[3]}`;return `<tr${m?` class="me" data-href="${U.match(m)}"`:''}><td>${club(u[0])}</td><td class="n score">${m?mlink(m,sc2):sc2}${m&&m.pen?` <span class="small">(${penSc(m)})</span>`:''}</td><td>${club(u[1])}</td></tr>`}).join('')}</tbody></table></div>`;
    return g.finale||!g.stand?`<section class="sec"><h2>${esc(g.naam)}</h2>${tab}</section>`:standBlock({...g.stand,rows:g.stand.rows},esc(g.naam),noot).replace(/<\/section>$/,`<h3>Uitslagen</h3>${tab}</section>`)};
  const per=NC.van&&NC.tot?`${fds(NC.van)} – ${fds(NC.tot)}`:'';
  return `<section class="sec"><h2>${esc(NC.naam||'Nacompetitie')}</h2>${NC.opzet?`<p>${esc(NC.opzet)}</p>`:''}${per?`<p class="small muted">Gespeeld ${per}.</p>`:''}${NC.notitie?`<p class="small muted">${esc(NC.notitie)}</p>`:''}${isAmS(sn)?'<p class="small muted">Amateurtijd: deze duels tellen apart en niet mee in de cijfers van het betaald voetbal.</p>':''}</section>
  ${(NC.groepen||[]).map(groep).join('')}
  ${vvvM.length?`<section class="sec"><h2>Duels van VVV</h2>${matchFilter('sfnc',vvvM,{key:'nc'+sn,lim:100})}</section>`:''}
  ${(NC.bronnen||[]).length?`<p class="small muted">Bron: ${NC.bronnen.map(esc).join('; ')}. Standen berekend uit de uitslagen.</p>`:''}`}
/* extra (nood)competitie (data.json → extra_competitie[seizoen]); telt niet mee */
function extraBody(sn,X){const isV=c=>/VVV/.test(c);
  const vvv=(X.vvv||[]).map(x=>({...x,m:x.w&&MID[x.w]}));const wn=X.winnaar;
  return `<section class="sec"><h2>${esc(X.naam||'Extra competitie')}</h2>${X.periode?`<p class="small muted">${esc(X.periode)}</p>`:''}${X.uitleg?`<p>${esc(X.uitleg)}</p>`:''}
  ${X.telt_mee===false?`<p class="kader-tekst"><b>Telt niet mee:</b> deze duels staan niet in de officiële statistieken van VVV (geen jubilea, mijlpalen of records).</p>`:''}</section>
  ${wn?`<section class="sec"><div class="panel"><h2>Winnaar</h2><p><span class="clubcell">${badge(wn.club)}<b>${clink(wn.club)}</b></span>${wn.doelpunten!=null?` · ${wn.doelpunten} doelpunten`:''}${wn.duels?` in ${wn.duels} duels`:''}</p>${wn.notitie?`<p class="small">${esc(wn.notitie)}</p>`:''}${(wn.bronnen||[]).length?`<p class="small muted">Bron: ${wn.bronnen.map(esc).join('; ')}${wn.een_bron?' (één bron)':''}</p>`:''}</div></section>`:''}
  ${vvv.length?`<section class="sec"><h2>Duels van VVV</h2><div class="scroll"><table><thead><tr><th scope="col">Datum</th><th scope="col">Wedstrijd</th><th scope="col">Bijzonderheid</th></tr></thead><tbody>${vvv.map(x=>`<tr${x.m?` data-href="${U.match(x.m)}"`:''}><td class="small nw">${fds(x.d)}</td><td>${x.m?mlink(x.m,esc(x.uitslag||x.o)):esc(x.uitslag||x.o)}</td><td class="small">${esc(x.notitie||'')}</td></tr>`).join('')}</tbody></table></div></section>`:''}
  ${(X.programma||[]).length?`<section class="sec"><h2>Programma</h2><div class="scroll"><table class="ncuit"><thead><tr><th scope="col">Speeldag</th><th scope="col">Thuis</th><th scope="col" class="n">Uitslag</th><th scope="col">Uit</th></tr></thead><tbody>${X.programma.map(r=>`<tr${isV(r.thuis)||isV(r.uit)?' class="me"':''}><td class="small nw">${esc(r.datum||'')}</td><td><span class="clubcell">${badge(r.thuis)}${isV(r.thuis)?`<b>${esc(r.thuis)}</b>`:esc(r.thuis)}</span></td><td class="n score">${esc(r.uitslag||'–')}</td><td><span class="clubcell">${badge(r.uit)}${isV(r.uit)?`<b>${esc(r.uit)}</b>`:esc(r.uit)}</span>${r.notitie?`<br><span class="small muted">${esc(r.notitie)}</span>`:''}</td></tr>`).join('')}</tbody></table></div><p class="small muted">– = uitslag niet bekend.</p></section>`:''}
  ${(X.bronnen||[]).length?`<p class="small muted">Bronnen: ${X.bronnen.map(esc).join('; ')}.</p>`:''}`}
/* stadion per wedstrijd (stats.json → stadion_per_wedstrijd[wid] = {st, naam?, afgeleid?, neutraal?}) */
function stadionVan(m){const x=(SS().stadion_per_wedstrijd||{})[m.wid];if(!x)return '';const st=(SS().stadions||{})[x.st]||{};
  const nm=x.naam||st.naam||x.st;return `<a href="${U.stadion(x.st)}">${esc(nm)}</a>${st.plaats?', '+esc(st.plaats):''}${x.neutraal?' <span class="small muted">(neutraal terrein)</span>':''}${x.afgeleid?' <span class="small muted" title="Niet per wedstrijd bevestigd; afgeleid uit het thuisstadion van de thuisclub in die periode">(vermoedelijk)</span>':''}`}
function pWedstrijd(wid){
  const m=MID[wid];if(!m)return notFound();const id=m.id;const cs=m.s;
  const vvvName=m.n.split(' - ')[m.h?0:1];const home=m.h?vvvName:m.opp,away=m.h?m.opp:vvvName;
  const vSide=m.h?'home':'away';const sideOf=e=>e.v?vSide:(vSide==='home'?'away':'home');
  const evs=m.ev||[],cds=m.cd||[],mps=m.mp||[];
  const who=e=>e.i!=null?plink(P[e.i]):esc(e.p||'onbekend');const whoT=e=>e.i!=null?P[e.i].n:(e.p||'onbekend');
  const glab=e=>`${e.f==='pen'?' <span class="tagx">strafschop</span>':''}${e.f==='ed'?' <span class="tagx">eigen doelpunt</span>':''}`;
  const scorers=side=>{const l=evs.filter(e=>sideOf(e)===side);return l.length?`<ul class="scorers">${l.map(e=>`<li>${who(e)}${e.f==='pen'?' (str.)':''}${e.f==='ed'?' (e.d.)':''} <span class="muted">${e.m?esc(e.m)+"'":''}</span></li>`).join('')}</ul>`:''};
  const mpTxt=e=>e.k==='s'?'strafschop gestopt':'strafschop gemist';
  const ht=m.ht||null;
  /* tijdbalk (positie op de balk = minuut; weergave) */
  const hasMin=[...evs,...cds,...mps].some(e=>/^\d/.test(e.m||''));
  /* lengte van de balk = speelduur van deze wedstrijd: duur (standaard 90) + verlenging (DATAMODEL; zonder veld:
     30 als de notitie verlenging noemt of er een minuut na de reguliere tijd + 5 valt) */
  const DUUR=m.duur||90;const laatste=Math.max(0,...[...evs,...cds,...mps].map(e=>parseInt(e.m)||0));
  const VERL=m.verlenging!=null?+m.verlenging:((m.note&&/n\.v\.|verlenging/i.test(m.note))||laatste>DUUR+5?30:0);
  const maxMin=DUUR+VERL;const TICKS=[0,DUUR/2,DUUR,...(VERL?[DUUR+VERL/2,DUUR+VERL]:[])];
  const pos=s=>{const a=String(s).match(/(\d+)(?:\+(\d+))?/);return Math.min(100,((+a[1])+(a[2]?Math.min(+a[2],9)/10:0))/maxMin*100)};
  const marks=[];
  for(const e of evs)if(parseInt(e.m))marks.push({x:pos(e.m),side:sideOf(e),cls:'goal'+(e.v?' vvv':'')+(e.f==='ed'?' og':''),inner:`<b>${e.s?e.s[0]+'-'+e.s[1]:''}</b>`,tip:`${e.m}' ${whoT(e)}${e.f==='pen'?' (strafschop)':''}${e.f==='ed'?' (eigen doelpunt)':''}${e.s?' · '+e.s[0]+'-'+e.s[1]:''}`});
  for(const c of cds)if(parseInt(c.m))marks.push({x:pos(c.m),side:sideOf(c),cls:'crd k-'+c.k,inner:'',tip:`${c.m}' ${cardTxt(c.k)}: ${whoT(c)}`});
  for(const c of mps)if(parseInt(c.m))marks.push({x:pos(c.m),side:sideOf(c),cls:'mp',inner:'<span aria-hidden="true">✕</span><em>gemist</em>',tip:`${c.m}' ${mpTxt(c)}: ${whoT(c)}`});
  marks.sort((a,b)=>a.x-b.x);const lanes={home:[],away:[]};
  for(const k of marks){const L=lanes[k.side];let ln=0;while(L[ln]!=null&&k.x-L[ln]<4.5)ln++;L[ln]=k.x;k.ln=Math.min(ln,3)}
  const track=hasMin?`<div class="trackwrap"><div class="track" style="--lh:${Math.max(1,...marks.filter(k=>k.side==='home').map(k=>k.ln+1))};--la:${Math.max(1,...marks.filter(k=>k.side==='away').map(k=>k.ln+1))}"><span class="tlab home">${esc(home)}</span><span class="tlab away">${esc(away)}</span><div class="line"></div>${TICKS.map(x=>`<span class="tick" style="left:${x/maxMin*100}%">${x}'</span>`).join('')}${marks.map(k=>`<span class="mk ${k.side} ${k.cls}" style="left:${k.x}%;--ln:${k.ln}" tabindex="0" role="img" aria-label="${esc(k.tip)}" data-tip="${esc(k.tip)}">${k.inner}</span>`).join('')}</div><p class="small muted tlegend"><span class="mk goal demo"></span> doelpunt · <i class="card y"></i> geel · <i class="card yr"></i> tweede geel · <i class="card r"></i> rood · <span class="mk mp demo"><span aria-hidden="true">✕</span></span> strafschop gemist of gestopt</p></div>`:'';
  /* scoreverloop in tekst */
  const rows=[...evs.map((e,ix)=>({t:'g',e,ix,mn:mnum(e.m)})),...cds.map((e,ix)=>({t:'c',e,ix:100+ix,mn:mnum(e.m)})),...mps.map((e,ix)=>({t:'p',e,ix:200+ix,mn:mnum(e.m)}))];
  if(cds.length||mps.length)rows.sort((a,b)=>a.mn-b.mn||a.ix-b.ix);
  const trow=r=>{const e=r.e,side=sideOf(e);let c;
    if(r.t==='g')c=`<span class="ball" aria-hidden="true">⚽</span> ${who(e)}${glab(e)}${e.s?` <b class="ts">${e.s[0]}-${e.s[1]}</b>`:''}`;
    else if(r.t==='p')c=`<span class="tagx mpx">✕ ${mpTxt(e)}</span> ${who(e)}`;
    else c=`${cardIco(e.k)}<span class="sr">${cardTxt(e.k)}</span> ${who(e)}`;
    return `<li class="${side}${r.t==='g'&&e.v?' vvv':''}"><span class="t-m">${e.m?esc(e.m)+"'":'–'}</span><span class="t-h">${side==='home'?c:''}</span><span class="t-a">${side==='away'?c:''}</span></li>`};
  const timeline=rows.length?`<ol class="tl" aria-label="Scoreverloop">${rows.map(trow).join('')}</ol>`:(m.raw?`<p>${esc(m.raw)}</p><p class="muted small">Minuten en tussenstanden onbekend.</p>`:(m.gf===0&&m.ga===0?'<p class="muted">Geen doelpunten.</p>':'<p class="muted">Doelpuntenmakers onbekend.</p>'));
  /* opstelling; speelminuten uit stats.json → minuten_per_wedstrijd (zelfde volgorde als lu; null = onbekend) */
  const MN=(SS().minuten_per_wedstrijd||{})[m.wid]||[];
  const cardBy={};for(const c of cds)if(c.v&&c.i!=null)(cardBy[c.i]=cardBy[c.i]||[]).push(c);
  const pcards=l=>{const cs2=cardBy[l[0]];if(cs2&&cs2.length)return cs2.map(c=>`${cardIco(c.k)}<span class="sr">${cardTxt(c.k)}</span><span class="cmin">${c.m?esc(c.m)+"'":''}</span>`).join('');return `${l[3]?`<i class="card ${l[3]>1?'yr':'y'}" aria-hidden="true"></i><span class="sr">${l[3]>1?'twee keer geel':'geel'}</span>`:''}${l[4]?'<i class="card r" aria-hidden="true"></i><span class="sr">rood</span>':''}`};
  const balls=l=>l[2]?`<span class="balls"><span aria-hidden="true">${'⚽'.repeat(Math.min(l[2],5))}${l[2]>5?'+':''}</span><span class="sr">${l[2]} doelpunt${l[2]>1?'en':''}</span></span>`:'';
  const subTxt=l=>{const w=wissel(l);return `${w.in?`<span class="swap in">▲ in ${w.in}'</span>`:w.inZ&&!l[1]?'<span class="swap in">▲ in</span>':''}${w.uit?`<span class="swap out">▼ uit ${w.uit}'</span>`:w.uitZ?'<span class="swap out">▼ gewisseld</span>':''}`};
  const lu=(m.lu||[]).map((l,ix)=>({l,mn:MN[ix]}));
  const prow=({l,mn})=>`<tr><td>${plink(P[l[0]])} ${balls(l)} ${pcards(l)}</td><td class="small">${subTxt(l)}</td><td class="n">${mn!=null?mn+"'":''}</td></tr>`;
  const st=lu.filter(x=>x.l[1]),bn=lu.filter(x=>!x.l[1]);
  const lutab=(t,ls)=>`<h3>${t}</h3><div class="scroll"><table class="lu"><thead><tr><th scope="col">Speler</th><th scope="col">Wissel</th><th scope="col" class="n">Minuten</th></tr></thead><tbody>${ls.map(prow).join('')}</tbody></table></div>`;
  const lut=lu.length?`${lutab('Basis',st)}${bn.length?lutab('Invallers',bn):''}${m.cnt&&!MN.length?'<p class="small muted">Speelminuten van dit duel onbekend.</p>':''}`:`<p class="muted">${m.fr?'Van oefenwedstrijden zijn geen opstellingen ingevoerd.':'Opstelling onbekend.'}</p>`;
  const bronL=m.bronnen&&m.bronnen.length?`<div class="panel"><h2>Bronnen</h2><ul class="small">${m.bronnen.map(b=>`<li>${esc(b)}</li>`).join('')}</ul>${m.een_bron?'<p class="small muted">Eén bron (amateurtijd).</p>':''}</div>`:'';
  /* info */
  const info=[['Datum',fd(m.d)+(m.t?' · '+esc(m.t):'')],['Seizoen',`<a href="${U.season(m.s)}">${esc(m.s)}</a>`],['Soort',m.am?esc(soortTxt(m))+' (amateurs)':m.gestaakt?esc(D.types[m.c_orig]||'')+(D.levels[m.s]&&m.c_orig==='C'?' · '+esc(D.levels[m.s]):'')+' · gestaakt':esc(soortTxt(m))+(D.levels[m.s]&&m.c==='C'?' · '+esc(D.levels[m.s]):'')]];
  if(m.teruggetrokken)info[2][1]+=' · VVV trok zich terug';/* label (besluit Dave 22-12-2026); telt als nederlaag */
  /* gestaakt ↔ overgespeeld (restant: optioneel veld restant bij het gestaakte duel) */
  if(m.gestaakt&&m.overgespeeld){const og=M.find(x=>x.wid===m.overgespeeld);const w=m.restant?'restant gespeeld op':'overgespeeld op';info.push(['Gestaakt',og?`${w} ${mlink(og,fd(og.d))}`:w+' '+esc(fds(m.overgespeeld))])}
  {const gs=M.find(x=>x.gestaakt&&x.overgespeeld&&x.overgespeeld===m.wid);if(gs)info.push([gs.restant?'Restant':'Overgespeeld',`${gs.restant?'restant van':'overspeling van'} het gestaakte duel van ${mlink(gs,fd(gs.d))}`])}
  if(m.prijs)info.push(['Prijs',`<b>${esc(m.prijs)}</b>`]);
  if((m.duur&&m.duur!==90)||m.verlenging)info.push(['Speelduur',[m.duur&&m.duur!==90?`${m.duur%2?m.duur+' minuten':'2x'+m.duur/2}`:'',m.verlenging?'na verlenging'+(m.verlenging!==30?` (${m.verlenging} min.)`:''):''].filter(Boolean).join(', ')]);
  const sd=stadionVan(m);if(sd)info.push(['Stadion',sd]);else if(m.plaats)info.push(['Plaats',esc(m.plaats)]);
  if(m.zonder_publiek)info.push(['Toeschouwers',esc(zpTxt(m))]);else if(m.a)info.push(['Toeschouwers',nf(m.a)]);if(m.tr)info.push(['Trainer VVV',tlink(m.tr)]);if(m.rf)info.push(['Scheidsrechter',esc(m.rf)]);
  const prev=M[id-1],next=M[id+1];const tg=TEG(m.o);const tb=tg&&(m.am?tg.amateur:tg.betaald);
  const earlier=M.filter(x=>x.o===m.o&&x.d<m.d&&(m.am?x.am:x.cnt)).slice(-5).reverse();
  return `<section class="hero match${m.fr?' isfr':''}"><div class="wrap">
   <p class="crumb"><a href="${U.season(m.s)}">${esc(m.s)}</a> · ${esc(soortTxt(m))} · ${fd(m.d)}</p>
   <h1 tabindex="-1" class="sr">${esc(m.n)} ${m.gf==null?'':sc(m)}</h1>
   <div class="mh"><div class="side">${badge(m.h?home:m.o,'xl',cs)}${penDots(m,!!m.h)}<div class="tn">${m.h?esc(home):clink(home)}</div>${scorers('home')}</div>
    <div class="mid">${ht?`<div class="ht">rust ${esc(ht)}</div>`:''}${m.pen&&!penNa(m)?`<div class="ht pens">(strafschoppen ${penSc(m)})</div>`:''}<div class="big" aria-hidden="true">${m.gf==null?'–':sc(m)}</div>${m.gestaakt?`<div class="rl k" title="telt niet mee">gestaakt</div>`:m.c==='X'&&m.res?`<div class="rl k">telt niet mee</div>`:m.res?`<div class="rl ${m.res}">${m.res==='W'?'VVV wint':m.res==='V'?'VVV verliest':m.pen&&!penNa(m)?(penWin(m)?'VVV wint na strafschoppen':'VVV verliest na strafschoppen'):'gelijkspel'}</div>${penNa(m)?`<div class="rl k">${esc(penNaTxt(m))}</div>`:m.pen&&m.res!=='G'?`<div class="rl k">serie ${penWin(m)?'gewonnen':'verloren'}</div>`:''}`:''}${m.fr?`<div class="rl fr">${m.soort==='toernooi'?esc(m.toernooi||'toernooi'):'oefenduel'} · telt niet mee</div>`:''}${m.am?'<div class="rl fr">amateurduel · telt apart</div>':''}</div>
    <div class="side">${badge(m.h?m.o:away,'xl',cs)}${penDots(m,!m.h)}<div class="tn">${m.h?clink(away):esc(away)}</div>${scorers('away')}</div></div>
   ${track}</div></section>
  <div class="wrap"><section class="sec grid2">
   <div><h2>Scoreverloop</h2>${timeline}${penSerie(m,home,away)}<h2>Opstelling VVV</h2>${lut}</div>
   <div><div class="panel"><h2 class="sr">Gegevens</h2><dl class="info">${info.map(([k,v])=>`<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl></div>
    ${m.note?`<div class="panel note"><h2>Bijzonderheden</h2><p>${esc(m.note)}</p></div>`:''}${(m.bronnenlijst||[]).length?bronnenPanel(m):m.am?bronL:''}
    ${tg?`<div class="panel"><h2>VVV tegen ${esc(m.o)}</h2>${tb?`<p>${nf(tb.wedstrijden)} officiële ${m.am?'amateurduels':'duels'}: ${tb.W} gewonnen, ${tb.G} gelijk, ${tb.V} verloren (${dsl(tb)}).</p>`:''}<p><a href="${U.club(m.o)}">Alle duels tegen ${esc(m.o)}</a></p>${earlier.length?`<h3>Vorige ontmoetingen</h3><ul class="list dated">${earlier.map(x=>`<li><span class="small nw">${fds(x.d)}</span><span>${mlink(x)}</span><span class="r"><span class="score">${sc(x)}</span> ${resPill(x)}</span></li>`).join('')}</ul>`:''}</div>`:''}
    <p class="seanav">${prev?`<a href="${U.match(prev)}" rel="prev">← ${fds(prev.d)} ${esc(prev.o)}</a>`:'<span></span>'}${next?`<a href="${U.match(next)}" rel="next">${fds(next.d)} ${esc(next.o)} →</a>`:''}</p></div>
  </section>${(()=>{const L=beeldenVan('wedstrijd',m.wid);return gallery(L,L.some(isMedia)?'Beeld en geluid van deze wedstrijd':'Beelden van deze wedstrijd')})()}</div>`;
}
const mnum=x=>{const a=String(x||'').match(/(\d+)(?:\+(\d+))?/);return a?+a[1]+(a[2]?+a[2]/100:0):999};
const cardTxt=k=>k==='r'?'rode kaart':k==='yr'?'tweede gele kaart (rood)':'gele kaart';
const cardIco=k=>`<i class="card ${k==='r'?'r':k==='yr'?'yr':'y'}" aria-hidden="true"></i>`;
function penSerie(m,home,away){if(!m.pen)return '';const pv=m.pv;
  const res=penNa(m)?`<p>Na elk duel in de extra competitie namen beide ploegen strafschoppen voor extra doelpunten. Die serie had geen invloed op de uitslag (${sc(m)}): <b class="ts">${esc(home)} ${penSc(m)} ${esc(away)}</b>.</p>`:`<p>${penWin(m)?'VVV wint':'VVV verliest'} de strafschoppenserie: <b class="ts">${esc(home)} ${penSc(m)} ${esc(away)}</b>.${m.res&&m.res!=='G'?' De wedstrijd zelf eindigde '+sc(m)+'; de serie volgde op de tweede wedstrijd van het tweeluik.':''}</p>`;
  if(!pv)return `<h2>${penNa(m)?'Strafschoppen na afloop':'Strafschoppen'}</h2>${res}<p class="small muted">Nemers en volgorde onbekend.</p>`;
  const who=x=>{const l=(m.lu||[]).find(l=>P[l[0]].n===x.p);return l?plink(P[l[0]]):esc(x.p)};
  const uit=x=>x.r?'<span class="pk ok"><span aria-hidden="true">✓</span> benut</span>':`<span class="pk mis"><span aria-hidden="true">✕</span> ${esc(x.hoe||'gemist')}</span>`;
  const V=pv.vvv||[],T=pv.tegen||[];const hS=m.h?V:T,aS=m.h?T:V;const hV=!!m.h;
  let rows=[];
  if(pv.begin){const first=pv.begin==='vvv'?V:T,second=pv.begin==='vvv'?T:V;const fV=pv.begin==='vvv';let a=0,b=0;
    for(let i=0;i<Math.max(first.length,second.length);i++){for(const [list,isV] of [[first,fV],[second,!fV]]){const x=list[i];if(!x)continue;if(x.r){if(isV)a++;else b++}
      const sv=hV?[a,b]:[b,a];const side=(isV===hV)?'home':'away';const c=`${who(x)} ${uit(x)}`;rows.push(`<li class="${side}${isV?' vvv':''}"><span class="t-m">${sv[0]}-${sv[1]}</span><span class="t-h">${side==='home'?c:''}</span><span class="t-a">${side==='away'?c:''}</span></li>`)}}}
  else for(let i=0;i<Math.max(hS.length,aS.length);i++){const h=hS[i],a=aS[i];rows.push(`<li><span class="t-m">${i+1}</span><span class="t-h">${h?who(h)+' '+uit(h):''}</span><span class="t-a">${a?who(a)+' '+uit(a):''}</span></li>`)}
  return `<h2>${penNa(m)?'Strafschoppen na afloop':'Strafschoppenserie'}</h2>${res}<ol class="tl pen" aria-label="Strafschoppenserie">${rows.join('')}</ol>${pv.begin?'':'<p class="small muted">Volgorde tussen de ploegen onbekend; per ploeg in volgorde van nemen.</p>'}`}

/* ---------- PERSONEN ---------- */
let PS={k:'apps',d:-1};
/* spelersrij voor de lijst: getallen uit stats.json → spelers[id] (betaald, amateur) */
function spelerRij(p){const s=SPL(p.id)||{};const b=s.betaald||null,a=s.amateur||null;const ss=[...((b&&b.seizoenen)||[]),...((a&&a.seizoenen)||[])].sort();
  return {p,id:p.id,n:p.n,b:p.b||'',pos:p.pos,B:b,A:a,j:ss.length?[+ss[0].slice(0,4),+ss[ss.length-1].slice(0,4)+1]:null}}
function pPersonen(tab){
  const t=tab||'spelers';
  const tb=tabs([['#/personen','Spelers','spelers'],['#/personen/staf','Trainers en staf','staf'],['#/personen/bestuur','Bestuur','bestuur'],['#/personen/amateur-prof','Van amateur naar prof','ap']],t==='amateur-prof'?'ap':t);
  let body='';
  if(t==='spelers'){const sq=new Set(((D.squad&&D.squad.p)||[]).map(x=>x.i));const items=P.filter(p=>SPL(p.id)||sq.has(p.i)).map(spelerRij);
    const decs=[...new Set(items.filter(r=>r.j).map(r=>Math.floor(r.j[0]/10)*10))].sort();
    const inDec=(r,d)=>!!r.j&&r.j[0]<d+10&&r.j[1]>=d;
    body=filterBlock('pf',{key:'pf',label:'Spelers zoeken',items,lim:300,
      preds:{pos:(r,v)=>(r.pos||'?')===v,dec:(r,v)=>inDec(r,+v),tp:(r,v)=>v==='b'?!!r.B:v==='a'?!!r.A:v==='ab'?!!r.B&&!!r.A:true,q:(r,v)=>{const q=v.trim().toLowerCase().replace(/[./]/g,'-').replace(/\s+/g,' ');return r.n.toLowerCase().includes(q)||bmatch(r.p,q)}},
      facets:[{key:'pos',label:'Positie',opts:()=>[['','Alle posities'],...['K','V','M','A'].map(k=>[k,POS[k],r=>r.pos===k]),['?','Onbekend',r=>!r.pos]]},{key:'dec',label:'Actief in',opts:()=>[['','Alle periodes'],...decs.map(d=>[String(d),`jaren ${String(d).slice(2)}`,r=>inDec(r,d)])]},{key:'tp',label:'Tijdperk',opts:()=>[['','Betaald en amateur'],['b','Betaald voetbal (vanaf 1954)',r=>!!r.B],['a','Amateurtijd (tot 1954)',r=>!!r.A],['ab','Allebei',r=>!!r.B&&!!r.A]]}],
      search:{label:'Zoek op naam of geboortedatum',ph:'bijv. Graef of 12-3-1965'},render:renderPlayers});
  }else if(t==='staf'){const items=trainerLijst();
    body=filterBlock('tf',{key:'tf',label:'Trainers zoeken',items,preds:{tp:(r,v)=>v==='b'?!!r.t:v==='a'?!!r.ta:true,q:(r,v)=>{const q=v.trim().toLowerCase().replace(/[./]/g,'-').replace(/\s+/g,' ');const b=r.info||{};return r.n.toLowerCase().includes(q)||bmatch(b,q)||(!b.b&&b.by&&String(b.by)===q)}},
      facets:[{key:'tp',label:'Tijdperk',opts:()=>[['','Alle trainers'],['b','Betaald voetbal',r=>!!r.t],['a','Amateurtijd',r=>!!r.ta]]}],
      search:{label:'Zoek op naam of geboortedatum',ph:'bijv. Silz of 6-12-1958'},render:renderTrainers});
    const SS2=ST.filter(x=>x.f==='S');if(SS2.length)body+=`<h2>Ondersteunende staf</h2>${clubmensFilter('sf2',SS2,'<p class="small muted">Assistent-trainers, keeperstrainers, masseurs en andere staf.</p>')}`;
  }else if(t==='amateur-prof')body=amateurProfBody();
  else body=bestuurBody();
  return head('Spelers en clubmensen','Alle spelers die een officieel duel speelden (betaald voetbal of amateurtijd) of in de huidige selectie staan, alle trainers en het bestuur.')+`<div class="wrap">${tb}<section class="sec">${body}</section></div>`;
}
const vB=(r,k)=>r.B?r.B[k]:null,vA=(r,k)=>r.A?r.A[k]:null;
function renderPlayers(rows,lim,id){
  const key={n:r=>r.n,b:r=>r.b||'9',apps:r=>vB(r,'wedstrijden')??-1,st:r=>vB(r,'basis')??-1,inv:r=>vB(r,'invaller')??-1,min:r=>r.B&&r.B.minuten_bekend?r.B.minuten:-1,g:r=>vB(r,'goals')??-1,y:r=>vB(r,'geel')??-1,r:r=>vB(r,'rood')??-1,first:r=>r.j?r.j[0]:9999,am:r=>vA(r,'wedstrijden')??-1,amg:r=>vA(r,'goals')??-1};
  rows=[...rows].sort((a,b)=>{const x=key[PS.k](a),y=key[PS.k](b);return ((x<y?-1:x>y?1:0)*PS.d)||a.n.localeCompare(b.n)});
  const th=(k,l,c='n')=>`<th scope="col" class="${c}" aria-sort="${PS.k===k?(PS.d<0?'descending':'ascending'):'none'}"><button type="button" class="sortbtn" data-sort="${k}">${l}${PS.k===k?(PS.d<0?' ↓':' ↑'):''}</button></th>`;
  const v=x=>x==null?'':x;
  return `${rijen(rows.length,'speler','spelers')}<p class="small muted">Duels en Goals: officiële duels in het betaald voetbal (vanaf 1954). Amat.: officiële duels in de amateurtijd (tot 1954, plus het afgebroken KNVB-najaar 1954); die tellen apart en zijn alleen bekend als een krantenverslag de speler noemt. Sorteer met de kolomkoppen.</p><div class="scroll"><table><thead><tr>${th('n','Speler','')}${th('b','Geboren','hide-s')}<th scope="col" class="hide-s">Positie</th>${th('apps','Duels')}${th('am','Amat.')}${th('st','Basis','n hide-s')}${th('inv','Inval','n hide-s')}${th('min','Minuten','n hide-s')}${th('g','Goals')}${th('amg','Am. goals','n hide-s')}${th('y','Geel','n hide-s')}${th('r','Rood','n hide-s')}${th('first','Periode','')}</tr></thead><tbody>${rows.slice(0,lim).map(r=>`<tr data-href="${U.person(r.id)}"><td>${plink(r.p)}</td><td class="small hide-s nw">${r.b?fds(r.b):'<span class="muted">onbekend</span>'}</td><td class="small hide-s">${POS[r.pos]||''}</td><td class="n">${v(vB(r,'wedstrijden'))}</td><td class="n">${v(vA(r,'wedstrijden'))}</td><td class="n hide-s">${v(vB(r,'basis'))}</td><td class="n hide-s">${v(vB(r,'invaller'))}</td><td class="n hide-s">${r.B?minTxt(r.B.minuten,r.B.minuten_bekend,r.B.wedstrijden):''}</td><td class="n">${v(vB(r,'goals'))}</td><td class="n hide-s">${r.A&&r.A.goals?r.A.goals:''}</td><td class="n hide-s">${r.B&&r.B.geel?r.B.geel:''}</td><td class="n hide-s">${r.B&&r.B.rood?r.B.rood:''}</td><td class="small nw">${r.j?(r.j[1]-r.j[0]===1?r.j[0]+'–'+String(r.j[1]).slice(2):r.j[0]+'–'+r.j[1]):'nog geen duel'}</td></tr>`).join('')}</tbody></table></div>${rows.length>lim?`<p><button type="button" class="btn" data-more="${id}">Toon alle spelers</button></p>`:''}`}
/* trainers: stats.json → trainers (betaald) en trainers_amateur, aangevuld met trainers uit staff zonder officieel duel */
function trainerLijst(){const L=new Map();
  for(const t of TRAINERS()){const id=t.id||slug(t.naam);L.set(id,{id,n:t.naam,t,info:(PERS[id]||{st:[]}).st.find(x=>x.f==='T')||((PERS[id]||{}).p)||{}})}
  for(const t of SS().trainers_amateur||[]){const id=t.id||slug(t.naam);const r=L.get(id)||{id,n:t.naam,info:(PERS[id]||{st:[]}).st.find(x=>x.f==='T')||((PERS[id]||{}).p)||{}};r.ta=t;L.set(id,r)}
  for(const x of ST.filter(x=>x.f==='T'))if(!L.has(x.id))L.set(x.id,{id:x.id,n:x.n,info:x});
  return [...L.values()].map(r=>({...r,van:((r.t&&r.t.eerste)||(r.ta&&r.ta.eerste)||{}).d||((r.info.s||[])[0])||''}))}
/* trainers: sorteerbaar met de gedeelde tabel; standaard op periode, nieuwste eerst. Doelsaldo sorteert op stats.json → doelsaldo */
function renderTrainers(rows){const vt=(r,k)=>r.t&&r.t[k]!=null?r.t[k]:null;
  const cols=[{k:'n',l:'Trainer',key:r=>r.n},{k:'b',l:'Geboren',c:'hide-s',key:r=>{const b=r.info||{};return b.b||(b.by?String(b.by):null)}},{k:'van',l:'Periode',key:r=>r.van||null,d:-1},
    {k:'apps',l:'Duels',c:'n',key:r=>vt(r,'wedstrijden'),d:-1},{k:'W',l:'W-G-V',c:'n',key:r=>vt(r,'W'),d:-1},{k:'pct',l:'Winst %',c:'n hide-s',key:r=>vt(r,'winst_pct'),d:-1},{k:'ds',l:'Doelsaldo',c:'n hide-s',key:r=>vt(r,'doelsaldo'),d:-1}];
  return `${rijen(rows.length,'trainer','trainers')}<p class="small muted">Hoofdtrainers in officiële wedstrijden (inclusief interim), standaard nieuwste eerst. Duels en W-G-V: betaald voetbal; amateurduels staan op de pagina van de trainer. Sorteer met de kolomkoppen (W-G-V op het aantal zeges).</p>${sTable('tf',{rows,cols,def:{k:'van',d:-1},tie:(a,b)=>a.n.localeCompare(b.n),row:r=>{const b=r.info||{};const t=r.t;const ss=[...((t&&t.seizoenen)||[]),...((r.ta&&r.ta.seizoenen)||[])];
    return `<tr data-href="${U.person(r.id)}"><td>${idlink(r.id,r.n)}${!t&&r.ta?' <span class="tag k">amateur</span>':''}</td><td class="small hide-s nw">${b.b?fds(b.b):b.by?esc(String(b.by)):'<span class="muted">onbekend</span>'}</td><td class="small">${ss.length?rng(ss):(b.s&&b.s.length?rng(b.s):'')}</td><td class="n">${t?t.wedstrijden:''}</td><td class="n">${t?blk(t):''}</td><td class="n hide-s">${t&&t.winst_pct!=null?String(t.winst_pct).replace('.',',')+'%':''}</td><td class="n hide-s">${t?dsl(t):''}</td></tr>`}})}`}
/* bestuur en ondersteunende staf: data.json → staff (f Z/B, en S voor ondersteunende staf), rol als die bekend is (veld rol) */
const FUNCT={Z:'Voorzitter',B:'Bestuur en management',S:'Ondersteunende staf',T:'Trainer'};
/* meerdere functies per persoon: staff[].rollen = [{rol, f, s:[seizoenen]}]; zonder rollen telt de regel zelf (rol of f, s) */
const rollenVan=x=>(x.rollen&&x.rollen.length?x.rollen.map(r=>({rol:r.rol||FUNCT[r.f||x.f]||x.f,f:r.f||x.f,s:r.s||[]})):[{rol:x.rol||FUNCT[x.f]||x.f,f:x.f,s:x.s||[]}]);
const rolVan=x=>[...new Set(rollenVan(x).map(r=>r.rol))].join(', ');
const sVan=x=>x.s&&x.s.length?x.s:[...new Set(rollenVan(x).flatMap(r=>r.s))].sort();
const isBestuur=x=>x.f==='Z'||x.f==='B'||rollenVan(x).some(r=>r.f==='Z'||r.f==='B');
function clubmensFilter(id,items,uitleg){
  const decs=[...new Set(items.flatMap(x=>sVan(x).map(s=>Math.floor(+s.slice(0,4)/10)*10)))].sort();
  const rollen=[...new Set(items.flatMap(x=>rollenVan(x).map(r=>r.rol)))].sort();
  const first=x=>sVan(x)[0]||'9999';const heeft=(x,r)=>rollenVan(x).some(y=>y.rol===r);
  return filterBlock(id,{key:id,label:'Clubmensen zoeken',items,
    preds:{rol:(x,v)=>heeft(x,v),dec:(x,v)=>sVan(x).some(s=>Math.floor(+s.slice(0,4)/10)*10===+v),q:(x,v)=>{const q=v.trim().toLowerCase().replace(/[./]/g,'-').replace(/\s+/g,' ');return x.n.toLowerCase().includes(q)||bmatch(x,q)||(!x.b&&x.by&&String(x.by)===q)}},
    facets:[...(rollen.length>1?[{key:'rol',label:'Functie',opts:()=>[['','Alle functies'],...rollen.map(r=>[r,r,x=>heeft(x,r)])]}]:[]),{key:'dec',label:'Actief in',opts:()=>[['','Alle periodes'],...decs.map(d=>[String(d),`jaren ${String(d).slice(2)}`,x=>sVan(x).some(s=>Math.floor(+s.slice(0,4)/10)*10===d)])]}],
    search:{label:'Zoek op naam of geboortedatum',ph:'bijv. Hovers of 1935'},
    render:rows=>{rows=[...rows].sort((a,b)=>first(a)<first(b)?-1:first(a)>first(b)?1:a.n.localeCompare(b.n));
      const cols=[{k:'n',l:'Naam',key:x=>x.n},{k:'f',l:'Functie',key:x=>rolVan(x)||null},{k:'p',l:'Periode',key:x=>sVan(x)[0]||null},{k:'b',l:'Geboren – overleden',c:'hide-s',key:x=>x.b||(x.by?String(x.by):null)}];
      return `${rijen(rows.length,'persoon','personen')}${uitleg}${sTable(id,{rows,cols,tie:(a,b)=>a.n.localeCompare(b.n),row:x=>`<tr data-href="${U.person(x.id)}"><td>${slink(x)}</td><td class="small">${rollenVan(x).length>1?rollenVan(x).map(r=>`${esc(r.rol)}${r.s.length?` <span class="muted nw">${rng(r.s)}</span>`:''}`).join('<br>'):esc(rolVan(x))}</td><td class="small">${sVan(x).length?rng(sVan(x)):'<span class="muted">onbekend</span>'}</td><td class="small hide-s">${x.b?fds(x.b):x.by?esc(String(x.by)):''}${x.dd?(x.b||x.by?' – ':'† ')+fds(x.dd):''}</td></tr>`})}`}})}
function bestuurBody(){
  return clubmensFilter('bf',ST.filter(isBestuur),'<p class="small muted">Voorzitters en bestuur en management. De functie staat erbij als die bekend is; anders alleen voorzitter of bestuur. Wie meerdere functies had, staat één keer in de lijst met alle functies en hun periodes. Bron: VVV-Venlo clubarchief, tot en met 2013-2014. Een periode als 1977–1990 betekent van seizoen 1977-1978 tot en met 1989-1990.</p>')}
/* spelers in beide tijdperken: stats.json → amateur_en_betaald */
function amateurProfBody(){const L=SS().amateur_en_betaald||[];
  const per=x=>x?`${fds(x.van)}${x.tot&&x.tot!==x.van?' – '+fds(x.tot):''}`:'';
  return `<h2>Van amateur naar prof</h2><p class="small muted">Spelers die zowel in de amateurtijd (tot 1954, plus het afgebroken KNVB-najaar 1954) als in het betaald voetbal voor VVV speelden. De opstellingen uit de amateurtijd zijn vaak onvolledig; deze lijst groeit naarmate er opstellingen bijkomen.</p>${L.length?sTable('ap',{rows:L,tie:(a,b)=>a.naam.localeCompare(b.naam),cols:[{k:'n',l:'Speler',key:x=>x.naam},{k:'ad',l:'Amateur',c:'n',key:x=>x.amateur.wedstrijden,d:-1},{k:'ag',l:'Goals',c:'n',key:x=>x.amateur.goals??null,d:-1},{k:'ap',l:'Periode amateur',c:'hide-s',key:x=>x.amateur.van||null},
    {k:'bd',l:'Betaald',c:'n',key:x=>x.betaald.wedstrijden,d:-1},{k:'bg',l:'Goals',c:'n',key:x=>x.betaald.goals??null,d:-1},{k:'bp',l:'Periode betaald',c:'hide-s',key:x=>x.betaald.van||null},{k:'td',l:'Totaal',c:'n',key:x=>x.totaal.wedstrijden,d:-1},{k:'tg',l:'Goals',c:'n hide-s',key:x=>x.totaal.goals??null,d:-1}],
    row:x=>`<tr data-href="${U.person(x.id)}"><td>${idlink(x.id,x.naam)}</td><td class="n">${x.amateur.wedstrijden}</td><td class="n">${x.amateur.goals??''}</td><td class="small hide-s">${per(x.amateur)}</td><td class="n">${x.betaald.wedstrijden}</td><td class="n">${x.betaald.goals??''}</td><td class="small hide-s">${per(x.betaald)}</td><td class="n"><b>${x.totaal.wedstrijden}</b></td><td class="n hide-s">${x.totaal.goals??''}</td></tr>`}):'<p class="muted">Nog geen spelers bekend.</p>'}`}

/* ---------- PERSOON ---------- */
const TYPEN={B:'Eerste bekerduel',E:'Eerste Europese duel',P:'Eerste duel in play-offs of nacompetitie'};
/* wat de speler deed bij debuut/afscheid (stats.json): rol, erin/eruit, goals, leeftijd */
function deedTxt(r){if(!r)return '';const x=[];
  if(r.rol==='invaller')x.push(`als invaller${r.erin&&r.erin!=='?'?` (${esc(r.erin)}')`:''}`);else if(r.rol==='basis')x.push('in de basis');
  if(r.eruit)x.push(r.eruit==='?'?'gewisseld':`gewisseld in de ${esc(r.eruit)}e minuut`);
  if(r.goals)x.push(`${r.goals} doelpunt${r.goals>1?'en':''}`);
  if(r.leeftijd)x.push(`op ${lft(r.leeftijd)}`);
  return x.join(', ')}
const zekerNoot=r=>r&&r.zeker===false?' <span class="small muted">(volgens bekende opstellingen)</span>':'';
function mijlLijst(s){if(!s)return '';const L=[];
  if(s.debuut)L.push(['Debuut',`${wref(s.debuut)} op ${fds(s.debuut.d)}${deedTxt(s.debuut)?' · '+deedTxt(s.debuut):''}${zekerNoot(s.debuut)}`]);
  const ed=s.eerste_doelpunt;if(ed)L.push(['Eerste doelpunt',`${wref(ed)} op ${fds(ed.d)}${ed.minuut?` · ${esc(ed.minuut)}e minuut`:''}${ed.strafschop?' · uit een strafschop':''}${ed.leeftijd?' · op '+lft(ed.leeftijd):''}${zekerNoot(ed)}`]);
  for(const [k,l] of Object.entries(TYPEN)){const r=(s.eerste_per_type||{})[k];if(r)L.push([l,`${wref(r)} op ${fds(r.d)}${deedTxt(r)?' · '+deedTxt(r):''}`])}
  if(s.afscheid)L.push(['Laatste duel',`${wref(s.afscheid)} op ${fds(s.afscheid.d)}${deedTxt(s.afscheid)?' · '+deedTxt(s.afscheid):''}${zekerNoot(s.afscheid)}`]);
  return L.length?`<dl class="info mijl">${L.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl>`:''}
/* levensloop: data.json → players[]/staff[].levensloop {d, tekst, bronnen[], een_bron?, notitie?}, al op datum gesorteerd */
const LMAAND=['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december'];
function llDatum(d){d=String(d||'');if(/^\d{4}-\d{2}-\d{2}$/.test(d))return fds(d);const m=d.match(/^(\d{4})-(\d{2})$/);if(m&&+m[2]>=1&&+m[2]<=12)return LMAAND[+m[2]-1]+' '+m[1];
  const r=d.match(/^(\d{4})-(\d{4})$/);if(r)return r[1]+'–'+r[2];return esc(d)||'datum onbekend'}
function levensloop(L){if(!L.length)return '';
  return `<section class="sec"><h2>Levensloop</h2><ol class="tijdpad ll">${L.map(e=>`<li><span class="tp-j">${llDatum(e.d)}</span><div class="ll-t">${esc(e.tekst||'')}${e.notitie?`<div class="small muted">Noot: ${esc(e.notitie)}</div>`:''}<div class="small muted">Bron${(e.bronnen||[]).length>1?'nen':''}: ${(e.bronnen||[]).map(esc).join('; ')||'onbekend'}${e.een_bron?' <span class="eenbron">één bron</span>':''}</div></div></li>`).join('')}</ol></section>`}
/* tijdpad "Loopbaan bij VVV": alle functies van een persoon als beschrijving op volgorde van tijd (speler, trainer, bestuur, staf) */
function loopbaan(id,S,st,ta){
  const rows=[];const sp=[...((S.betaald||{}).seizoenen||[]),...((S.amateur||{}).seizoenen||[])];
  if(sp.length)rows.push({rol:'Speler',s:sp});
  const tr=[...st.filter(s=>s.f==='T').flatMap(s=>s.s||[]),...((ta&&ta.seizoenen)||[])];
  if(tr.length)rows.push({rol:'Trainer',s:tr});
  for(const s of st.filter(s=>s.f!=='T'))for(const r of rollenVan(s))if(r.s.length)rows.push({rol:r.rol,s:r.s});
  if(!rows.length||(rows.length<2&&!st.some(s=>s.f!=='T')))return '';
  const sz=y=>`${y}-${y+1}`;const stap=[];
  for(const r of rows){const yy=[...new Set(r.s.map(s=>+String(s).slice(0,4)))].sort((x,y)=>x-y);let cur=null;
    for(const y of yy){if(cur&&cur.tot===y-1)cur.tot=y;else stap.push(cur={rol:r.rol,van:y,tot:y})}}
  stap.sort((x,y)=>x.van-y.van||x.tot-y.tot);
  return `<section class="sec"><h2>Loopbaan bij VVV</h2><ol class="tijdpad">${stap.map(x=>`<li><span class="tp-j">${x.van===x.tot?`seizoen ${sz(x.van)}`:`${sz(x.van)} t/m ${sz(x.tot)}`}</span> <span class="tp-r">${esc(x.rol[0].toUpperCase()+x.rol.slice(1))}</span></li>`).join('')}</ol></section>`}
function pPersoon(id){
  const x=PERS[id];if(!x)return notFound();const p=x.p,st=x.st;const t=x.t,ta=x.ta;const info=st.find(s=>s.f==='T')||st[0]||{};
  const S=SPL(id)||{};const B=S.betaald,A=S.amateur;
  const imgs=beeldenVan('persoon',id);const por=imgs.find(b=>!isMedia(b));const rest=imgs.filter(b=>b!==por);
  const b=(p&&p.b)||info.b;const by=info.by;const gp=(p&&p.gp)||info.gp,dp=(p&&p.dp)||info.dp,ll=(p&&p.l)||info.l,fn=(p&&p.fn)||info.fn;
  const dead=(p&&p.dd!=null)||st.some(s=>s.dd);const dd=(p&&p.dd)||(st.find(s=>s.dd)||{}).dd||'';
  const life=[];
  life.push(b?`Geboren ${fds(b)}${gp?' in '+esc(gp):''}`:by?`Geboren in ${esc(String(by))}${gp?', '+esc(gp):''}`:`Geboortedatum onbekend${gp?' · geboren in '+esc(gp):''}`);
  const ol=(SS().overlijdensleeftijd||{})[id];if(dead)life.push(dd?`Overleden ${fds(dd)}${dp?' in '+esc(dp):''}${ol?` (${ol.jaren} jaar)`:''}${p&&p.du?' (datum onzeker)':''}`:'Overleden (datum onbekend)');
  if(p&&p.pos)life.push(POS[p.pos]);if(ll)life.push(esc(ll.replace('/',', ')));
  const inSq=p&&D.squad&&(D.squad.p||[]).some(q=>q.i===p.i);
  const roles=[];if(p&&(B||A||inSq||p.zonder_duel))roles.push('Speler');if(t||ta||st.some(s=>s.f==='T'))roles.push('Trainer');if(st.some(s=>s.f==='Z'))roles.push('Voorzitter');for(const s of st.filter(s=>s.f!=='T'))for(const r of rollenVan(s))if(!roles.includes(r.rol))roles.push(r.rol);
  let html=`<section class="hero person"><div class="wrap phead">${por?`<figure class="portrait"><button type="button" class="imgbtn" data-beeld="${esc(por.id)}" aria-label="Vergroot portret"><img src="${esc(bsrc(por.kthumb||por.thumb||por.bestand))}" alt="${esc(x.n)}"></button><figcaption>${bron(por)}</figcaption></figure>`:''}<div><p class="crumb"><a href="#/personen">Spelers en clubmensen</a></p><h1 tabindex="-1">${esc(x.n)}${dead?' <span aria-hidden="true">†</span>':''}</h1>${fn?`<p class="small">Volledige naam: ${esc(fn)}</p>`:''}<p class="labels">${roles.map(r=>`<span class="tag">${r}</span>`).join(' ')}${S.beide_tijdperken?' <span class="tag k">amateur en prof</span>':''}</p><p class="sub">${life.join(' · ')}</p>${p&&p.dn?`<p class="small">${esc(p.dn)}</p>`:''}${info.bnote?`<p class="small">${esc(info.bnote)}</p>`:''}`;
  if(B){html+=`<div class="kpis">${kpi(B.wedstrijden,`officiële duels${A?' betaald voetbal':''} (${B.basis} basis, ${B.invaller} ingevallen)`)}${kpi(B.minuten_bekend?nf(B.minuten):'?',`speelminuten${B.minuten_bekend&&B.minuten_bekend<B.wedstrijden?` (bekend van ${B.minuten_bekend} duels)`:''}`)}${kpi(B.goals,'doelpunten')}${kpi(`${B.geel} / ${B.rood}`,'gele / rode kaarten')}${(B.seizoenen||[]).length?kpi(rng(B.seizoenen),'seizoenen'):''}${A?kpi(`${A.wedstrijden} / ${A.goals}`,'amateurduels / goals (tellen apart)'):''}</div>`}
  else if(A){html+=`<div class="kpis">${kpi(A.wedstrijden,`officiële amateurduels bekend (${A.basis} basis${A.invaller?`, ${A.invaller} ingevallen`:''})`)}${kpi(A.goals,'doelpunten')}${(A.seizoenen||[]).length?kpi(rng(A.seizoenen),'seizoenen'):''}</div><p class="sub">Speelde in de amateurtijd (vóór het betaald voetbal).</p>`}
  else if(inSq)html+=`<p class="sub">Speler van de selectie ${esc(D.squad.s)}; nog geen officieel duel voor VVV gespeeld.</p>`;
  else if(p&&p.zonder_duel){/* alleen via een bron bij de selectie (selectie_extra; stats.json → seizoenen[s].selectie[] met zonder_duel en bronnen) */
    const zs=Object.entries(SS().seizoenen||{}).map(([s,z])=>[s,(z.selectie||[]).find(q=>q.id===id)]).filter(([,q])=>q);const bs=[...new Set(zs.flatMap(([,q])=>q.bronnen||[]))];
    html+=`<p class="sub">Stond bij de selectie van ${zs.length?zs.map(([s])=>`<a href="${U.sel(s)}">${esc(s)}</a>`).join(', '):'VVV'}; geen officieel duel bekend.</p>${bs.length?`<p class="small muted">Bron: ${bs.map(esc).join('; ')}.</p>`:''}`}
  html+='</div></div></section><div class="wrap">';
  const LL=(p&&p.levensloop&&p.levensloop.length?p.levensloop:(st.find(s=>s.levensloop&&s.levensloop.length)||{}).levensloop)||[];
  html+=levensloop(LL);
  html+=loopbaan(id,S,st,ta);
  const EW=S.eerste_wedstrijd;const ewTxt=EW?`<dl class="info mijl"><dt>Eerste wedstrijd</dt><dd>${wref(EW)} op ${fds(EW.d)} · ${EW.soort==='toernooi'&&EW.toernooi?esc(EW.toernooi):'oefenduel'}${deedTxt(EW)?' · '+deedTxt(EW):''}${EW.tijdperk==='A'?' (amateurtijd)':''}<br><span class="small muted">Telt niet mee; het officiële debuut staat hieronder.</span></dd></dl>`:'';
  if(B||A)html+=`<section class="sec"><h2>Mijlpalen als speler</h2>${ewTxt}${B?mijlLijst(B):''}${A?`${B?'<h3>Amateurtijd</h3>':''}${mijlLijst(A)}`:''}${!B&&!A?'':`<p class="small muted">Alleen officiële duels.${p&&!p.b?' Geboortedatum onbekend, dus geen leeftijden.':''}</p>`}</section>`;
  if(B&&A)html+=splitSection(S);
  if(B||A)html+=playerSections(p,S);
  if(t)html+=trainerSections(t,id);
  if(ta)html+=trainerAmateur(ta);
  for(const x2 of st.filter(s=>s.f==='T'&&!t))html+=staffSection(x2,LL.length>0);
  for(const s of st.filter(s=>s.f!=='T'))html+=staffSection(s,LL.length>0);
  html+=gallery(rest,'Fotogalerij',id)+'</div>';
  return html;
}
/* betaald voetbal en amateurtijd naast elkaar, met het gecombineerde totaal (stats.json → betaald, amateur, totaal) */
function splitSection(S){const yr=ss=>{const x=[...(ss||[])].sort();return x.length?(x[0]===x[x.length-1]?x[0]:x[0].slice(0,4)+'–'+x[x.length-1].slice(5)):''};
  const row=(l,b,c='')=>b?`<tr${c}><th scope="row">${l}</th><td class="n">${b.wedstrijden}</td><td class="n">${b.basis}</td><td class="n">${b.invaller||''}</td><td class="n">${b.goals}</td><td class="small nw hide-s">${yr(b.seizoenen)}</td></tr>`:'';
  return `<section class="sec"><h2>Betaald voetbal en amateurtijd</h2><div class="scroll"><table class="split"><thead><tr><th scope="col">Tijdperk</th><th scope="col" class="n">Duels</th><th scope="col" class="n">Basis</th><th scope="col" class="n">In</th><th scope="col" class="n">Goals</th><th scope="col" class="hide-s">Periode</th></tr></thead><tbody>${row('Betaald voetbal',S.betaald)}${row('Amateurtijd',S.amateur)}${row('Totaal',S.totaal,' class="tot"')}</tbody></table></div><p class="small muted">Officiële duels (competitie, beker, nacompetitie, Europees). Amateurduels tellen apart en niet mee voor jubilea, mijlpalen en records. In de amateurtijd is de opstelling vaak onvolledig: een duel telt alleen als een krantenverslag de speler noemt, dus het echte aantal kan hoger zijn.</p></section>`}
/* doet de speler mee in deze wedstrijd? (lijst tonen, niet tellen) */
const inLu=(m,i)=>(m.lu||[]).findIndex(x=>x[0]===i);
/* doelpunten in één wedstrijd: uit de opstelling (lu[2]); zonder opstelling de minuten uit het scoreverloop */
const evVan=(m,i)=>!(m.lu||[]).length&&m.ev?m.ev.filter(e=>e.v&&e.i===i&&e.f!=='ed'):[];
const scoorde=(m,i)=>{const k=inLu(m,i);return k>=0?(m.lu[k][2]||0)>0:evVan(m,i).length>0};
const gTxt=(m,i)=>{const k=inLu(m,i);if(k>=0)return m.lu[k][2]||'';const e=evVan(m,i);return e.length?e.map(x=>x.m?esc(x.m)+"'":'⚽').join(', '):''};
function playerSections(p,S){const B=S.betaald,A=S.amateur;
  /* carrière per seizoen (stats.json → carriere): elk seizoen met een opstelling, per tijdperk een regel;
     'overig' (oefen-, toernooi- en niet-meegetelde duels) apart, niet opgeteld bij de officiële cijfers */
  const rows=(S.carriere||[]).map(c=>({s:c.seizoen,r:c.officieel||null,o:c.overig||null,am:c.tijdperk==='A'}));
  if(!rows.length)for(const [s,r] of [...Object.entries((B&&B.per_seizoen)||{}).map(x=>[...x,false]),...Object.entries((A&&A.per_seizoen)||{}).map(x=>[...x,true])])rows.push({s,r,o:null,am:false});
  rows.sort((a,b)=>a.s<b.s?-1:a.s>b.s?1:b.am-a.am);
  const mx=Math.max(1,...rows.map(x=>x.r?x.r.wedstrijden:0));
  const ovTxt=o=>{if(!o)return '';const sr=(o.soort||[]);const alleenOefen=sr.length===1&&sr[0]==='oefenduel';return `${o.wedstrijden} ${alleenOefen?(o.wedstrijden>1?'oefenduels':'oefenduel'):(o.wedstrijden>1?'duels':'duel')+(sr.length?' ('+sr.map(esc).join(', ')+')':'')}${o.goals?`, ${o.goals} goal${o.goals>1?'s':''}`:''}`};
  const heeftOv=rows.some(x=>x.o);
  const gm=M.filter(m=>(m.cnt||(m.am&&OFF.has(m.c)))&&scoorde(m,p.i)).map(m=>{const k=inLu(m,p.i);return [m,k>=0?m.lu[k][2]:0]});
  const games=M.filter(m=>m.cnt&&inLu(m,p.i)>=0).reverse();
  const amG=M.filter(m=>m.am&&(inLu(m,p.i)>=0||scoorde(m,p.i))).reverse();
  const vr=Object.entries((B&&B.per_tegenstander)||{});
  const mins=m=>{const k=inLu(m,p.i);const v=((SS().minuten_per_wedstrijd||{})[m.wid]||[])[k];return v==null?'':v};
  return `<section class="sec"><h2>Carrière per seizoen</h2><div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col" class="hide-s"><span class="sr">Grafiek</span></th><th scope="col" class="n">Duels</th><th scope="col" class="n">Basis</th><th scope="col" class="n">In</th><th scope="col" class="n">Min.</th><th scope="col" class="n">Goals</th><th scope="col" class="n">Geel</th><th scope="col" class="n">Rood</th>${heeftOv?'<th scope="col">Niet officieel</th>':''}</tr></thead><tbody>${rows.map(({s,r,o,am})=>`<tr${am?' class="am"':''}><td class="nw"><a href="${U.season(s)}">${esc(s)}</a>${am?' <span class="tag k">amateur</span>':''}</td><td class="hide-s">${r?`<div class="bar" style="width:${Math.round(r.wedstrijden*100/mx)}%"></div>`:''}</td><td class="n">${r?r.wedstrijden:''}</td><td class="n">${r?r.basis:''}</td><td class="n">${r&&r.invaller||''}</td><td class="n">${r?minTxt(r.minuten,r.minuten_bekend,r.wedstrijden):''}</td><td class="n">${r&&r.goals||''}</td><td class="n">${r&&r.geel||''}</td><td class="n">${r&&r.rood||''}</td>${heeftOv?`<td class="small">${ovTxt(o)}</td>`:''}</tr>`).join('')}</tbody></table></div><p class="small muted">${A||rows.some(x=>x.am)?'Amateurseizoenen (gemarkeerd) tellen apart en niet mee in de cijfers van het betaald voetbal. ':''}${heeftOv?'Niet officieel: oefen- en toernooiduels; die staan erbij maar tellen nergens mee.':''}</p></section>
  <section class="sec"><h2>Doelpunten</h2>${gm.length?`<ul class="list">${gm.slice().reverse().map(([m,g])=>`<li${m.am?' class="am"':''}><span class="yr">${m.y}</span><span>${mlink(m)}<br><span class="muted small">${fds(m.d)}${m.am?' · amateurduel':''}</span></span><span class="r">${g>1?`<span class="tag">${g}×</span> `:''}<span class="score">${sc(m)}</span></span></li>`).join('')}</ul>`:'<p class="muted">Geen doelpunten in officiële wedstrijden bekend.</p>'}</section>
  ${vr.length?`<section class="sec"><h2>Per tegenstander</h2><details${vr.length<=12?' open':''}><summary>Toon de tegenstanders (betaald voetbal)</summary>${sTable('pvt',{rows:vr,tie:(a,b)=>a[0].localeCompare(b[0]),cols:[{k:'o',l:'Tegenstander',key:([o])=>o},{k:'n',l:'Duels',c:'n',key:([,r])=>r.wedstrijden??null,d:-1},{k:'W',l:'W-G-V',c:'n',key:([,r])=>r.W??null,d:-1},{k:'g',l:'Goals',c:'n',key:([,r])=>r.goals??null,d:-1}],
    row:([o,r])=>`<tr><td><span class="clubcell">${badge(o)}${clink(o)}</span></td><td class="n">${r.wedstrijden}</td><td class="n">${blk(r)}</td><td class="n">${r.goals||''}</td></tr>`})}</details></section>`:''}
  ${games.length?`<section class="sec"><h2>Alle officiële wedstrijden</h2><details><summary>Toon de wedstrijden (betaald voetbal)</summary><p class="small muted">Standaard nieuwste eerst; sorteer met de kolomkoppen. Bij een rode kaart zonder bekende minuut of een wissel zonder minuut is het aantal minuten onbekend.</p>${sTable('pgm',{rows:games,cols:[{k:'d',l:'Datum',key:m=>m.d,d:-1},{k:'o',l:'Wedstrijd',key:m=>m.o},{k:'u',l:'Uitslag',c:'n',key:uitslagKey,d:-1},{k:'r',l:'Rol',key:m=>rol(m.lu[inLu(m,p.i)])||null},{k:'m',l:'Min.',c:'n',key:m=>{const v=mins(m);return v===''?null:v},d:-1},{k:'g',l:'Goals',c:'n',key:m=>m.lu[inLu(m,p.i)][2]||null,d:-1},{k:'k',l:'Kaart',c:'hide-s'}],
    row:m=>{const l=m.lu[inLu(m,p.i)];return `<tr data-href="${U.match(m)}"><td class="small nw">${fds(m.d)}</td><td>${mlink(m)}</td><td class="n score">${sc(m)}</td><td class="small">${rol(l)}</td><td class="n">${mins(m)}</td><td class="n">${l[2]||''}</td><td class="hide-s">${l[3]>=2?'<i class="card yr"></i><span class="sr">twee keer geel</span>':l[4]?'<i class="card r"></i><span class="sr">rood</span>':l[3]?'<i class="card y"></i><span class="sr">geel</span>':''}</td></tr>`}})}</details></section>`:''}
  ${amG.length?`<section class="sec"><h2>Amateurtijd</h2><p class="small muted">Vóór het betaald voetbal (tot 1954, plus de negen duels in het afgebroken KNVB-najaar 1954). Deze duels tellen apart. De opstellingen komen uit krantenverslagen en zijn vaak onvolledig.</p><details${amG.length<=12?' open':''}><summary>Toon de amateurwedstrijden</summary><div class="scroll"><table><thead><tr><th scope="col">Datum</th><th scope="col">Wedstrijd</th><th scope="col" class="hide-s">Soort</th><th scope="col" class="n">Uitslag</th><th scope="col">Rol</th><th scope="col" class="n">Goals</th></tr></thead><tbody>${amG.map(m=>{const k=inLu(m,p.i);const l=k>=0?m.lu[k]:null;const g=gTxt(m,p.i);return `<tr data-href="${U.match(m)}"><td class="small nw">${fds(m.d)}</td><td>${mlink(m)}</td><td class="small hide-s">${esc(soortTxt(m))}${OFF.has(m.c)?'':' <span class="muted">(telt niet)</span>'}</td><td class="n score">${m.gf==null?'':sc(m)}</td><td class="small">${l?rol(l):'<span class="muted">alleen als doelpuntenmaker genoemd</span>'}</td><td class="n">${g||''}</td></tr>`}).join('')}</tbody></table></div></details></section>`:''}`;
}
/* amateurduels als trainer (stats.json → trainers_amateur): apart blok, telt nergens mee */
const TSOORT={C:'competitie',B:'beker',P:'nacompetitie',E:'Europees'};
const perType=pt=>Object.entries(pt||{}).map(([k,v])=>typeof v==='number'?`${TSOORT[k]||k}: ${v}`:`${TSOORT[k]||k}: ${v.wedstrijden} duels (${blk(v)})`).join(' · ');
function trainerAmateur(a){
  return `<section class="sec"><h2>Trainer in de amateurtijd</h2><p class="small muted">Officiële duels vóór het betaald voetbal (tot 1954, plus het afgebroken KNVB-najaar 1954). Ze tellen apart en niet mee in ranglijsten en records.</p>
  <div class="kpis light">${kpi(a.wedstrijden,'officiële amateurduels')}${kpi(blk(a),'W-G-V')}${a.winst_pct!=null?kpi(String(a.winst_pct).replace('.',',')+'%','gewonnen'):''}${kpi(dsl(a),'doelsaldo')}</div>
  <p>${a.eerste?`Eerste duel: ${wref(a.eerste,fds(a.eerste.d)+' '+wtxt(a.eerste))}`:''}${a.laatste&&a.laatste.w!==(a.eerste||{}).w?` · laatste: ${wref(a.laatste,fds(a.laatste.d)+' '+wtxt(a.laatste))}`:''}</p>
  <p class="small">${perType(a.per_type)}${(a.seizoenen||[]).length?' · seizoenen '+a.seizoenen.map(x=>`<a href="${U.season(x)}">${esc(x)}</a>`).join(', '):''}</p></section>`}
/* trainer in het betaald voetbal: stats.json → trainers[] */
function trainerSections(t,id){
  const ms=M.filter(m=>m.cnt&&m.tr===t.naam);const ps=t.per_seizoen||{};
  const dl=[];if(t.grootste_zege)dl.push(['Grootste zege',`${wref(t.grootste_zege)} (${fds(t.grootste_zege.d)})`]);if(t.zwaarste_nederlaag)dl.push(['Zwaarste nederlaag',`${wref(t.zwaarste_nederlaag)} (${fds(t.zwaarste_nederlaag.d)})`]);
  if(t.debutanten!=null)dl.push(['Debutanten',`${t.debutanten} speler${t.debutanten===1?'':'s'} debuteerde${t.debutanten===1?'':'n'} onder deze trainer`]);
  const per=(t.periodes||[]);
  const rank=(L,k,l)=>(L||[]).length?`<div class="panel"><h3>${l}</h3><ol class="rank">${L.map(x=>`<li>${idlink(x.id,x.naam)} <span class="muted">${x[k]}${k==='goals'?' goal'+(x[k]>1?'s':''):' duels'}</span></li>`).join('')}</ol></div>`:'';
  return `<section class="sec"><h2>Trainer van VVV</h2><div class="kpis light">${kpi(t.wedstrijden,'officiële duels')}${kpi(blk(t),'W-G-V')}${t.winst_pct!=null?kpi(String(t.winst_pct).replace('.',',')+'%','gewonnen'):''}${kpi(dsl(t),'doelsaldo')}</div>${nsNoot(t)?`<p>${nsNoot(t)}</p>`:''}
  <p>${t.eerste?`Eerste duel: ${wref(t.eerste,fds(t.eerste.d)+' '+wtxt(t.eerste))}`:''}${t.laatste?` · laatste: ${wref(t.laatste,fds(t.laatste.d)+' '+wtxt(t.laatste))}`:''}</p>
  <p class="small">${perType(t.per_type)}</p>${dl.length?`<dl class="info">${dl.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl>`:''}</section>
  ${per.length>1||per.some(x=>x.interim)?`<section class="sec"><h3>Periodes</h3><div class="scroll"><table><thead><tr><th scope="col">Van</th><th scope="col">Tot en met</th><th scope="col" class="n">Duels</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n hide-s">Doelsaldo</th></tr></thead><tbody>${per.map(x=>`<tr><td class="small">${wref(x.van,fds(x.van.d))}${x.interim?' <span class="tag k">interim</span>':''}</td><td class="small">${wref(x.tot,fds(x.tot.d))}</td><td class="n">${x.wedstrijden}</td><td class="n">${blk(x)}</td><td class="n hide-s">${dsl(x)}</td></tr>`).join('')}</tbody></table></div></section>`:''}
  <section class="sec"><h3>Seizoenen</h3><div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col">Niveau</th><th scope="col" class="hide-s">Bijzonder</th><th scope="col" class="n">Plek</th><th scope="col" class="n">Duels</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n hide-s">Doelsaldo</th><th scope="col" class="hide-s">Trainer(s) dat seizoen</th></tr></thead><tbody>${(t.seizoenen||[]).map(sn=>{const z=SZN(sn)||{};const p=z.plek;const r=ps[sn];return `<tr data-href="${U.season(sn)}"><td class="nw"><a href="${U.season(sn)}">${esc(sn)}</a></td><td class="small">${esc(lvS(sn))}</td><td class="hide-s">${labTags(labS(sn))}</td><td class="n">${p?esc(p.plaats)+'<span class="muted small">/'+p.van+'</span>':''}</td><td class="n">${r?r.wedstrijden:''}</td><td class="n">${r?blk(r):''}</td><td class="n hide-s">${r?dsl(r):''}</td><td class="small hide-s">${(z.trainers||[]).map(tlink).join(', ')}</td></tr>`}).join('')}</tbody></table></div><p class="small muted">Duels en W-G-V: alleen de officiële duels met deze trainer.</p></section>
  ${(t.meest_gebruikt||[]).length||(t.topscorers||[]).length?`<section class="sec grid2">${rank(t.meest_gebruikt,'wedstrijden','Meest gebruikte spelers')}${rank(t.topscorers,'goals','Topscorers onder deze trainer')}</section>`:''}
  ${ms.length?`<section class="sec"><h3>Wedstrijden als trainer</h3><details><summary>Toon de wedstrijden</summary>${matchTable([...ms].reverse())}</details></section>`:''}`;
}
function staffSection(x,metLevensloop){const fn=esc(rolVan(x));
  return `<section class="sec"><h2>${fn}${x.s.length?' · '+rng(x.s):''}</h2>${x.s.length?`<div class="scroll"><table><thead><tr><th scope="col">Seizoen</th><th scope="col">Niveau</th><th scope="col" class="hide-s">Bijzonder</th><th scope="col">Trainer(s)</th><th scope="col" class="n">W-G-V</th></tr></thead><tbody>${x.s.map(sn=>{const z=SZN(sn)||{};return `<tr><td class="nw"><a href="${U.season(sn)}">${esc(sn)}</a></td><td class="small">${esc(lvS(sn))}</td><td class="hide-s">${labTags(labS(sn))}</td><td class="small">${(z.trainers||[]).map(tlink).join(', ')}</td><td class="n">${z.betaald?blk(z.betaald):z.amateur?`<span class="muted">${blk(z.amateur)}</span>`:''}</td></tr>`}).join('')}</tbody></table></div>`:'<p class="muted">Seizoenen in functie onbekend.</p>'}${x.notitie&&!metLevensloop?`<p>${esc(x.notitie)}</p>`:''}${x.f==='T'?'':'<p class="small muted">Bron: VVV-Venlo clubarchief.</p>'}</section>`}

/* ---------- TEGENSTANDERS (stats.json → tegenstanders) ---------- */
function pTegenstanders(){
  const items=Object.entries(SS().tegenstanders||{}).map(([o,v])=>({o,B:v.betaald||null,A:v.amateur||null,land:v.land||cmeta(o)[0]||''}));
  const lands=[...new Set(items.map(x=>x.land).filter(Boolean))].sort((a,b)=>a==='Nederland'?-1:b==='Nederland'?1:a.localeCompare(b));
  const blkV=(x,tp)=>tp==='a'?x.A:x.B;
  return head('Tegenstanders','Alle clubs waartegen VVV officieel speelde, gesorteerd op aantal duels. Clubs die later fuseerden of hun naam wijzigden staan onder de naam van toen.')+`<section class="sec wrap">${filterBlock('of',{key:'of',label:'Tegenstanders filteren',items,init:{tp:'b'},
    preds:{tp:(x,v)=>!!blkV(x,v),land:(x,v)=>x.land===v,st:(x,v)=>v==='?'?!['b','o'].includes(cmeta(x.o)[1]):cmeta(x.o)[1]===v,q:(x,v)=>x.o.toLowerCase().includes(v.trim().toLowerCase())},
    facets:[{key:'tp',label:'Tijdperk',opts:()=>[['b','Betaald voetbal',x=>!!x.B],['a','Amateurtijd',x=>!!x.A]]},{key:'land',label:'Land',opts:()=>[['','Alle landen'],...lands.map(l=>[l,l,x=>x.land===l])]},{key:'st',label:'Bestaat de club nog?',opts:()=>[['','Alle clubs'],['b','Bestaat nog',x=>cmeta(x.o)[1]==='b'],['o','Opgeheven of opgegaan',x=>cmeta(x.o)[1]==='o'],['?','Onbekend',x=>!['b','o'].includes(cmeta(x.o)[1])]]}],
    search:{label:'Zoek club',ph:'bijv. Fortuna'},
    render:(rows,lim,id)=>{const tp=FS[id].tp||'b';rows=[...rows].sort((a,b)=>(blkV(b,tp)||{}).wedstrijden-(blkV(a,tp)||{}).wedstrijden||a.o.localeCompare(b.o));
      const bv=(x,k)=>{const b=blkV(x,tp);return b&&b[k]!=null?b[k]:null};
      return rows.length?`${sTable(id,{rows,tie:(a,b)=>a.o.localeCompare(b.o),cols:[{k:'o',l:'Club',key:x=>x.o},{k:'land',l:'Land',c:'hide-s',key:x=>x.land||null},{k:'n',l:'Duels',c:'n',key:x=>bv(x,'wedstrijden'),d:-1},{k:'W',l:'W-G-V',c:'n',key:x=>bv(x,'W'),d:-1},{k:'ds',l:'Doelsaldo',c:'n hide-s',key:x=>bv(x,'doelsaldo'),d:-1},{k:'l',l:'Laatste duel',c:'hide-s',key:x=>{const b=blkV(x,tp);return b&&b.laatste?b.laatste.d:null},d:-1}],
        row:x=>{const b=blkV(x,tp);return `<tr data-href="${U.club(x.o)}"><td><span class="clubcell">${badge(x.o)}${clink(x.o)}</span></td><td class="hide-s small">${esc(x.land)}</td><td class="n">${b.wedstrijden}</td><td class="n">${blk(b)}</td><td class="n hide-s">${dsl(b)}</td><td class="hide-s small">${b.laatste?fds(b.laatste.d):''}</td></tr>`}})}${rijen(rows.length,'club','clubs')}`:'<p class="empty">Geen clubs gevonden.</p>'}})}</section>`;
}
function clubBlok(name,b,am){if(!b)return '';const th=b.thuis,ui=b.uit;
  const dl=[];if(b.grootste_zege)dl.push(['Grootste zege',`${wref(b.grootste_zege)} (${b.grootste_zege.d.slice(0,4)})`]);if(b.grootste_nederlaag)dl.push(['Zwaarste nederlaag',`${wref(b.grootste_nederlaag)} (${b.grootste_nederlaag.d.slice(0,4)})`]);
  if(b.eerste)dl.push(['Eerste officiële duel',`${wref(b.eerste)} (${fds(b.eerste.d)})`]);if(b.laatste)dl.push(['Laatste',`${wref(b.laatste)} (${fds(b.laatste.d)})`]);
  if(b.meeste_publiek)dl.push(['Meeste publiek',`${wref(b.meeste_publiek)} · ${nf(b.meeste_publiek.a)} toeschouwers (${b.meeste_publiek.d.slice(0,4)})`]);
  const pt=b.per_type?Object.entries(b.per_type).map(([k,v])=>`${TSOORT[k]||k}: ${typeof v==='number'?v:v.wedstrijden}`).join(' · '):'';
  return `<section class="sec"><h2>${am?'Amateurtijd':'Betaald voetbal'}</h2><div class="kpis light">${kpi(b.wedstrijden,am?'officiële amateurduels':'officiële duels')}${kpi(blk(b),'W-G-V')}${th&&th.wedstrijden?kpi(blk(th),'thuis (W-G-V)'):''}${ui&&ui.wedstrijden?kpi(blk(ui),'uit (W-G-V)'):''}${kpi(dsl(b),'doelsaldo')}</div>${nsNoot(b)?`<p>${nsNoot(b)}</p>`:''}${pt?`<p class="small muted">${pt}</p>`:''}
   <div class="grid2"><div class="panel"><h3>Uitschieters</h3><dl class="info">${dl.map(([a,c])=>`<dt>${a}</dt><dd>${c}</dd>`).join('')}</dl></div>
   <div class="panel"><h3>VVV-topscorers tegen ${esc(name)}</h3>${(b.topscorers||[]).length?`<ol class="rank">${b.topscorers.map(x=>`<li>${idlink(x.id,x.naam)} <span class="muted">${x.goals} goal${x.goals>1?'s':''}</span></li>`).join('')}</ol>`:'<p class="muted">Geen doelpuntenmakers bekend.</p>'}</div></div></section>`}
/* beelden bij een tegenstander: gekoppeld aan de club zelf of aan een wedstrijd tegen die club (geen logo's), nieuwste eerst */
function clubBeelden(name){const seen=new Set(),L=[];const add=b=>{if(b&&!seen.has(b.id)&&b.soort!=='logo'){seen.add(b.id);L.push(b)}};
  beeldenVan('club',name).forEach(add);for(const m of [...M].reverse())if(m.o===name)beeldenVan('wedstrijd',m.wid).forEach(add);return L}
/* logo's door de jaren: clublogos.json → [club].periodes ({bestand,van?,tot?}; zonder van = vanaf het begin) en standaard (huidig) */
function clubLogoKey(n){const ck=vvvKey(n);const base=ck.replace(/^Jong /,'').replace(/ 2$/,'');return [ck,LALIAS[ck],base,LALIAS[base]].filter(Boolean).find(k=>CLOGO[k])}
function clubLogos(name,stdTxt='huidig logo'){const k=clubLogoKey(name);const c=k&&CLOGO[k];if(!c||!(c.periodes||[]).length)return '';
  const P=c.periodes.slice().sort((a,b)=>(a.van||'').localeCompare(b.van||''));
  const per=x=>x.van&&x.tot?`${esc(x.van)} t/m ${esc(x.tot)}`:x.van?`vanaf ${esc(x.van)}`:x.tot?`tot en met ${esc(x.tot)}`:'periode onbekend';
  const tegel=(f,t,nu)=>`<figure class="${nu?'nu':''}"><img loading="lazy" src="${esc(bsrc(f))}" alt="Logo ${esc(name)}, ${t.replace(/<[^>]+>/g,'')}"><figcaption>${t}</figcaption></figure>`;
  const L=[...P.map(x=>tegel(x.bestand,per(x),!x.tot&&!c.standaard)),...(c.standaard&&!P.some(x=>x.bestand===c.standaard)?[tegel(c.standaard,stdTxt,true)]:[])];
  return `<section class="sec"><h2>Logo's door de jaren heen</h2><div class="logohist">${L.join('')}</div><p class="small muted">Periodes in seizoenen. Bij een wedstrijd staat het logo van dat seizoen.</p></section>`}
function pClub(name){
  const tg=TEG(name);const all=M.filter(m=>m.o===name);if(!all.length&&!tg)return notFound();
  const [l,s,nt]=cmeta(name);
  return `<section class="hero"><div class="wrap"><p class="crumb"><a href="#/tegenstanders">Tegenstanders</a></p><h1 tabindex="-1" class="clubh">${badge(name,'lg')}<span>VVV tegen ${esc(name)}</span></h1>${l?`<p class="sub">${esc(l)} · ${s==='b'?'bestaat nog':s==='o'?'bestaat niet meer onder deze naam':'status onbekend'}${nt?' · '+esc(nt):''}</p>`:''}${tg&&tg.betaald?`<div class="kpis">${kpi(tg.betaald.wedstrijden,'officiële duels')}${kpi(blk(tg.betaald),'W-G-V')}${kpi(dsl(tg.betaald),'doelsaldo')}</div>`:!tg?'<p class="sub">Nog geen officiële wedstrijd tegen deze club; alleen oefenduels.</p>':''}</div></section>
  <div class="wrap">${clubLogos(name)}${tg?clubBlok(name,tg.betaald,false)+clubBlok(name,tg.amateur,true):''}<section class="sec"><h2>Alle duels</h2>${matchFilter('cf',all,{key:'c'+name,newest:1,lim:1000})}</section>${(()=>{const L=clubBeelden(name);return gallery(L,L.some(isMedia)?`Beeld en geluid van duels tegen ${esc(name)}`:`Beelden van duels tegen ${esc(name)}`)})()}</div>`;
}

/* ---------- RECORDS (stats.json → ranglijsten, records, doelpunten) ---------- */
function records(arg){
  const lv=LVS.find(l=>lslug(l)===arg)||'';const RL=SS().ranglijsten||{};const R=RL[lv||'alle'];if(!R)return '<p class="empty">Geen ranglijsten beschikbaar.</p>';
  const chips=`<p class="chips">${[['','Alle niveaus',RL.alle],...LVS.map(l=>[lslug(l),l,RL[l]])].filter(x=>x[2]).map(([k,t,r])=>`<a class="chip${k===(lv?lslug(lv):'')?' on':''}" href="#/records${k?'/'+k:''}">${esc(t)}${k?' ('+r.seizoenen+')':''}</a>`).join('')}</p>`;
  const tbl=(title,rows,hd,noot='')=>rows&&rows.length?`<div class="panel"><h3>${title}</h3><div class="scroll"><table><thead><tr>${hd.map(h=>`<th scope="col"${h[1]?' class="n"':''}>${h[0]}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table></div>${noot}</div>`:'';
  const mrow=(r,v)=>`<tr><td>${wref(r,r.naam)}</td><td class="small nw">${fds(r.d)}</td><td class="n score" style="font-size:17px">${v??esc(r.uitslag)}</td></tr>`;
  const prow=(k,k2)=>(x,i)=>`<tr><td class="n">${i+1}</td><td>${idlink(x.id,x.naam)}</td><td class="n">${nf(x[k])}</td><td class="n">${x[k2]??''}</td></tr>`;
  const lrow=x=>`<tr><td>${idlink(x.id,x.naam)}${x.huidige_selectie?' <span class="tag k">speelt nog</span>':''}</td><td class="small">${wref(x.wedstrijd,fds(x.wedstrijd.d))}</td><td class="n nw">${lftK(x.leeftijd)}</td></tr>`;
  const rk=R.reeksen||{};const RS=[['zonder_nederlaag','Zonder nederlaag'],['overwinningen','Overwinningen op rij'],['zonder_overwinning','Zonder overwinning'],['nederlagen','Nederlagen op rij']].filter(([k])=>rk[k]).map(([k,l])=>`<tr><td>${l}</td><td class="small">${wref(rk[k].van,fds(rk[k].van.d))} – ${wref(rk[k].tot,fds(rk[k].tot.d))}</td><td class="n">${rk[k].wedstrijden}</td></tr>`);
  const g2=(a,b)=>a||b?`<div class="grid2" style="margin-bottom:24px">${a}${b}</div>`:'';
  const REC=SS().records||{},DG=SS().doelpunten||{};
  return `<section class="band"><div class="wrap"><h2>Records${lv?' · '+esc(lv):''}</h2>${chips}<p class="muted small">${lv?`Alle officiële wedstrijden (ook beker en nacompetitie) in de ${R.seizoenen} seizoenen waarin VVV in de ${esc(lv)} speelde: ${nf(R.duels)} duels. Reeksen lopen door over de seizoenen heen.`:`Alle ${nf(R.duels)} officiële wedstrijden in het betaald voetbal (competitie, beker, nacompetitie, Europees), ${R.seizoenen} seizoenen.`}</p>
  ${g2(tbl('Topscorers aller tijden',(R.topscorers||[]).map(prow('goals','wedstrijden')),[['#',1],['Speler'],['Goals',1],['Duels',1]]),tbl('Meeste wedstrijden',(R.meeste_wedstrijden||[]).map(prow('wedstrijden','goals')),[['#',1],['Speler'],['Duels',1],['Goals',1]]))}
  ${g2(tbl('Meeste speelminuten',(R.meeste_minuten||[]).map(prow('minuten','wedstrijden')),[['#',1],['Speler'],['Minuten',1],['Duels',1]]),tbl('Vaakst ingevallen',(R.vaakst_ingevallen||[]).map(prow('invaller','wedstrijden')),[['#',1],['Speler'],['Invalbeurten',1],['Duels',1]]))}
  ${g2(tbl('Grootste overwinningen',(R.grootste_zeges||[]).map(r=>mrow(r)),[['Wedstrijd'],['Datum'],['Uitslag',1]]),tbl('Zwaarste nederlagen',(R.zwaarste_nederlagen||[]).map(r=>mrow(r)),[['Wedstrijd'],['Datum'],['Uitslag',1]]))}
  ${g2(tbl('Meeste doelpunten in één duel',(R.meeste_doelpunten_duel||[]).map(r=>mrow(r)),[['Wedstrijd'],['Datum'],['Uitslag',1]]),tbl('Hoogste toeschouwersaantallen thuis',(R.meeste_publiek_thuis||[]).map(r=>mrow(r,nf(r.a))),[['Wedstrijd'],['Datum'],['Publiek',1]]))}
  ${g2(tbl('Meeste goals in één seizoen',(R.meeste_goals_seizoen||[]).map(x=>`<tr><td>${idlink(x.id,x.naam)}</td><td><a href="${U.season(x.seizoen)}">${esc(x.seizoen)}</a></td><td class="n">${x.goals}</td></tr>`),[['Speler'],['Seizoen'],['Goals',1]]),tbl('Reeksen',RS,[['Reeks'],['Periode'],['Duels',1]]))}
  ${g2(tbl('Jongste debutanten',(R.jongste_debutanten||[]).map(lrow),[['Speler'],['Debuut'],['Leeftijd',1]]),tbl('Oudste spelers (laatste duel)',(R.oudste_spelers||[]).map(lrow),[['Speler'],['Laatste duel'],['Leeftijd',1]]))}
  ${lv?'':g2(tbl('Oudste debutanten',(REC.oudste_debutanten||[]).map(lrow),[['Speler'],['Debuut'],['Leeftijd',1]]),tbl('Jongste doelpuntenmakers',(REC.jongste_doelpuntenmakers||[]).map(lrow),[['Speler'],['Eerste doelpunt'],['Leeftijd',1]]))}
  ${lv?'':g2(tbl('Snelste doelpunten',(DG.snelste||[]).map(x=>`<tr><td>${x.id?idlink(x.id,x.naam):esc(x.naam||'')}</td><td class="small">${wref(x.wedstrijd)}</td><td class="n">${esc(x.minuut)}'</td></tr>`),[['Speler'],['Wedstrijd'],['Minuut',1]]),tbl('Scorende invallers',(DG.invallers||[]).slice(0,10).map(x=>`<tr><td>${idlink(x.id,x.naam)}</td><td class="n">${x.goals}</td><td class="n">${x.invalbeurten}</td></tr>`),[['Speler'],['Goals als invaller',1],['Invalbeurten',1]]))}
  ${tbl('Trainers (minstens 20 duels)',(R.trainers||[]).map(c=>`<tr><td>${c.id?idlink(c.id,c.naam):esc(c.naam)}</td><td class="small">${esc(String(c.van).slice(0,4))}–${esc(String(c.tot).slice(0,4))}</td><td class="n">${c.wedstrijden}</td><td class="n">${blk(c)}</td><td class="n">${c.winst_pct!=null?String(c.winst_pct).replace('.',',')+'%':''}</td></tr>`),[['Trainer'],['Periode'],['Duels',1],['W-G-V',1],['Winst %',1]])}
  ${lv?'':`<p class="small muted">Leeftijdsrecords alleen voor spelers met een volledige geboortedatum.${(REC.zonder_geboortedatum||[]).length?' Nog zonder geboortedatum: '+REC.zonder_geboortedatum.map(i=>idlink(i)).join(', ')+'.':''}</p>`}
  </div></section>`;
}
function pRecords(arg){return `<div class="rp">${head('Records en palmares','Alle records tellen alleen officiële wedstrijden in het betaald voetbal: competitie, KNVB-beker, nacompetitie en Europees.')}<div class="wrap">${tabs([['#/records','Records','r'],['#/palmares','Palmares','p']],'r')}${records(arg)}</div></div>`}

/* trainer bij een prijs: de trainer van de finale; anders, in een seizoen met delen, de trainer van het deel uit
   hetzelfde tijdperk (Zilveren Bal 1954: dezelfde trainer als het KNVB-najaar, Arend Koolen; opgave Dave 10-12-2026) */
function prijsTrainer(e){const m=e.wedstrijd&&MID[e.wedstrijd.w];if(m&&m.tr)return m.tr;
  const dl=delenVan(e.seizoen);if(!dl)return '';const x=dl.find(y=>(e.tijdperk==='A')===!!y.amateur&&y.trainer);return x?x.trainer:''}
/* ---------- PALMARES (stats.json → erelijst, met tijdperk A/B) ---------- */
function palmares(){
  const E=SS().erelijst||[];/* de Zilveren Bal 1954 telt als hoofdprijs (besluit Dave 10-12-2026): vooraan, niet in de amateurtabel */const ISHOOFD=e=>/^Zilveren Bal/.test(e.prijs||'');const H=E.filter(ISHOOFD);const B=E.filter(e=>e.tijdperk!=='A'&&!ISHOOFD(e)),A=E.filter(e=>e.tijdperk==='A'&&!ISHOOFD(e));
  const sl=s=>`<a href="${U.season(s)}">${esc(s)}</a>`;
  const trs=s=>((SZN(s)||{}).trainers||[]);const tk=n=>TID[n]?`<a href="${U.person(TID[n])}">${esc(n)}</a>`:esc(n);
  const foto=s=>{const f=hoofdTeamfoto(s);return f&&!isMedia(f)?`<a href="${U.sel(s)}"><img loading="lazy" src="${esc(bsrc(f.kthumb||f.thumb||f.bestand))}" alt="Selectie ${esc(s)}" style="width:100%;border-radius:4px;margin-bottom:8px"></a>`:''};
  const card=(s,title,body)=>`<div class="kpi" style="padding:14px">${foto(s)}<span>${esc(title)}</span><b>★ ${esc(s)}</b><div class="small" style="margin-top:6px">${body}</div><p class="small" style="margin:8px 0 0"><a href="${U.season(s)}">Naar het seizoen →</a></p></div>`;
  const rec=s=>{const z=SZN(s)||{};const c=(z.betaald||z.amateur||{}).competitie;return c?`${c.wedstrijden} competitieduels · ${blk(c)} · doelsaldo ${dsl(c)}`:''};
  const plek=s=>{const p=plekS(s);return p?`Plek ${esc(p.plaats)} van ${p.van}<br>`:''};
  const cupCard=e=>{const s=e.seizoen;const ms=M.filter(m=>m.s===s&&m.c==='B');const t=trs(s);
    return card(s,e.prijs,`${e.wedstrijd?`Finale ${fds(e.wedstrijd.d)}: ${wref(e.wedstrijd)}`:''}${t.length?`<br>Trainer: ${t.map(tk).join(', ')}`:''}${ms.length?`<details style="margin-top:6px"><summary>Weg naar de beker</summary><ul style="margin:6px 0 0;padding-left:18px">${ms.map(m=>`<li>${esc(m.rd||'')}: ${mlink(m,m.n+' '+sc(m))}</li>`).join('')}</ul></details>`:''}`)};
  const kampCard=e=>{const s=e.seizoen,t=trs(s);return card(s,e.prijs,`${plek(s)}${rec(s)}${t.length?`<br>Trainer: ${t.map(tk).join(', ')}`:''}`)};
  const toerCard=e=>card(e.seizoen,e.prijs,`${e.wedstrijd?`Finale ${fds(e.wedstrijd.d)}: ${wref(e.wedstrijd)}`:''}`);
  const row=(s,extra)=>`<tr class="click" data-href="${U.season(s)}"><td>${sl(s)}</td><td class="small">${esc(lvS(s))}</td><td class="n">${(()=>{const p=plekS(s);return plekTxt(p)})()}</td><td class="small">${extra(s)}</td></tr>`;
  const tbl=(l,f,h)=>`<div class="scroll"><table><thead><tr><th>Seizoen</th><th>Niveau</th><th class="n">Plek</th><th>${h}</th></tr></thead><tbody>${l.slice().reverse().map(s=>row(s,f)).join('')}</tbody></table></div>`;
  const beker=B.filter(e=>e.soort==='bekerwinnaar'),kamp=B.filter(e=>e.soort==='kampioen'),per=B.filter(e=>e.soort==='periodetitel').map(e=>e.seizoen),toerB=B.filter(e=>e.soort==='toernooi');
  const has=(s,x)=>labS(s).split('|').includes(x);
  const prom=Object.keys(D.labels||{}).filter(s=>has(s,'Promotie')).sort();
  const viaNC=s=>!!(D.nacompetitie||{})[s]||M.some(m=>m.s===s&&m.c==='P');
  const promTxt=s=>{const nxt=Object.keys(D.levels).sort().find(k=>k>s);return `naar ${esc(D.levels[nxt]||'?')}${viaNC(s)?' (via nacompetitie)':''}${has(s,'Periodetitel')?' · ook periodetitel':''}`};
  const tile=(l,lijst)=>lijst.length?`<div class="kpi"><span>${l}</span><b>${lijst.map(s=>esc(s.replace(/^(\d{4})-\d{2}(\d{2})$/,'$1-$2'))).join(' · ')}</b></div>`:'';
  return `<section class="hero band"><div class="wrap"><h1>Palmares</h1><p>De prijzenkast van VVV-Venlo: de prijzen in het betaald voetbal (vanaf 1954) en, apart, die uit de amateurtijd.</p>
  <div class="kpis palmtiles">${H.map(e=>tile(e.prijs.replace(/ \d{4}$/,''),[e.seizoen])).join('')}${tile('KNVB-beker',beker.map(e=>e.seizoen))}${tile('Kampioen Eerste Divisie',kamp.map(e=>e.seizoen))}${tile('Periodetitels',per)}${tile('Prijzen amateurtijd',A.map(e=>e.seizoen))}</div></div></section>
  <section class="band"><div class="wrap"><h2>Hoofdprijzen</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px">${H.map(e=>card(e.seizoen,e.prijs+(e.tijdperk==='A'?' · amateurtijd':''),`${e.wedstrijd?`Finale ${fds(e.wedstrijd.d)}: ${wref(e.wedstrijd)}`:''}${(()=>{const t=prijsTrainer(e);return t?`<br>Trainer: ${tk(t)}`:''})()}`)).join('')}${beker.map(cupCard).join('')}${kamp.slice().reverse().map(kampCard).join('')}${toerB.map(toerCard).join('')}</div></div></section>
  <section class="band"><div class="wrap"><h2>Periodetitels</h2>${tbl(per,s=>has(s,'Promotie')?'promotie'+(viaNC(s)?' via nacompetitie':''):'','Bijzonderheden')}</div></section>
  <section class="band"><div class="wrap"><h2>Promoties</h2><p class="small muted">Zonder kampioenschap; de kampioensjaren staan hierboven.</p>${tbl(prom,promTxt,'Bijzonderheden')}</div></section>
  ${A.length?`<section class="band am-prijzen"><div class="wrap"><h2>Amateurtijd <span class="tag k">vóór 1954</span></h2><p class="small muted">Kampioenschappen en gewonnen toernooien uit de amateurtijd (tot het betaald voetbal in 1954, ook de Zilveren Bal 1954). Toernooien waren geen officiële duels; ze staan hier wel in de prijzenkast.</p><div class="scroll"><table><thead><tr><th>Seizoen</th><th>Prijs</th><th class="n">Plek</th><th>Finale</th></tr></thead><tbody>${A.slice().reverse().map(e=>`<tr class="click am" data-href="${U.season(e.seizoen)}"><td>${sl(e.seizoen)}</td><td><b>${esc(e.prijs)}</b> <span class="tag k">${e.soort==='toernooi'?'toernooi':'kampioen'}</span></td><td class="n">${(()=>{const p=plekS(e.seizoen);return e.soort==='kampioen'&&plekTxt(p)})()}</td><td class="small">${e.wedstrijd?wref(e.wedstrijd)+' ('+fds(e.wedstrijd.d)+')':''}</td></tr>`).join('')}</tbody></table></div></div></section>`:''}`;
}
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
  return head('Beeldbank',`${items.length} beelden en fragmenten: ${['portret','teamfoto','wedstrijdfoto','video','audio'].map(k=>[k,items.filter(b=>b.soort===k).length]).filter(x=>x[1]).map(([k,n])=>`${n} ${({portret:'portretten',teamfoto:"teamfoto's",wedstrijdfoto:"wedstrijdfoto's",video:"video's",audio:'radiofragmenten'})[k]}`).join(', ')}. Bij elk beeld staat de bron.`)+`<section class="sec wrap"><p class="bij-oproep">Heb je zelf foto's, video's of programmaboekjes van VVV? <a href="#/contact">Stuur ze in</a>.</p>${filterBlock('bf',{key:'bf',label:'Beelden filteren',items,lim:60,
    preds:{soort:(b,v)=>b.soort===v,s:(b,v)=>beeldMeta(b).ss.includes(v),p:(b,v)=>beeldMeta(b).ps.includes(v),tag:(b,v)=>(b.tags||[]).includes(v),q:(b,v)=>beeldMeta(b).txt.includes(v.trim().toLowerCase())},
    facets:[{key:'soort',label:'Soort',opts:()=>[['','Alle soorten'],...SOORT.map(s=>[s,s,b=>b.soort===s])]},{key:'s',label:'Seizoen',opts:()=>[['','Alle seizoenen'],...seasons.map(s=>[s,s,b=>beeldMeta(b).ss.includes(s)])]},{key:'p',label:'Persoon',opts:()=>[['','Alle personen'],...persons.map(i=>[i,PERS[i].n,b=>beeldMeta(b).ps.includes(i)])]},...(tags.length?[{key:'tag',label:'Tag',opts:()=>[['','Alle tags'],...tags.map(t=>[t,t,b=>(b.tags||[]).includes(t)])]}]:[])],
    search:{label:'Zoek in bijschrift, bron of tag',ph:'bijv. beker of Cruijff'},
    render:(rows,lim,id)=>rows.length?`<p class="summary" role="status">${rows.length} beeld${rows.length>1?'en':''}</p><div class="gal bank">${rows.slice(0,lim).map(b=>fig({...b,cap:b.bijschrift||''},'mini')).join('')}</div>${rows.length>lim?`<p><button type="button" class="btn" data-more="${id}">Toon alle ${rows.length} beelden</button></p>`:''}`:'<p class="empty">Geen beelden met deze keuze.</p>'})}</section>`;
}
/* groepsfoto: personen per rij uit koppelingen[].positie ("<rij>, <n>e van links" of alleen "<n>e van links"; DATAMODEL, Beelden).
   Rijen van achter naar voor; binnen een rij van links naar rechts. Vrije posities ("links") blijven bij de gewone koppelingen. */
const POSRE=/^(?:(.*?),\s*)?(\d+)e van links$/i;
const rijRang=l=>{l=l.toLowerCase();let m=l.match(/(\d+)e rij van achteren/);if(m)return 10+ +m[1];m=l.match(/(\d+)e rij van voren/);if(m)return 90-m[1];
  if(/voorste|liggend/.test(l))return 85;if(/voor/.test(l))return 80;if(/gehurkt|geknield|knielend/.test(l))return 70;if(/zittend/.test(l))return 60;if(/midden/.test(l))return 50;if(/achter|staand/.test(l))return 10;return 55};
function fotoRijen(b){const R=new Map();for(const k of b.koppelingen||[]){if(k.type!=='persoon'||!PERS[k.id]||!k.positie)continue;const m=String(k.positie).trim().match(POSRE);if(!m)continue;
    const l=(m[1]||'').trim();if(!R.has(l))R.set(l,[]);R.get(l).push({id:k.id,n:+m[2]})}
  return [...R].map(([l,p],i)=>({l,i,p:p.sort((a,b)=>a.n-b.n)})).sort((a,b)=>rijRang(a.l)-rijRang(b.l)||a.i-b.i)}
const inRij=(b,k)=>k.type==='persoon'&&PERS[k.id]&&k.positie&&POSRE.test(String(k.positie).trim());
function rijenHtml(b){const R=fotoRijen(b);if(!R.length)return '';
  return `<div class="oprij"><p class="small"><b>Op de foto</b> <span class="muted">(van links naar rechts; alleen wie in de beeldbank is gekoppeld)</span></p><dl>${R.map(r=>`<dt>${r.l?esc(r.l[0].toUpperCase()+r.l.slice(1)):'Van links naar rechts'}</dt><dd>${r.p.map(x=>`<a href="${U.person(x.id)}">${esc(PERS[x.id].n)}</a>`).join(', ')}</dd>`).join('')}</dl></div>`}
function koppelLinks(b){return (b.koppelingen||[]).filter(k=>!inRij(b,k)).map(k=>k.type==='persoon'&&PERS[k.id]?`<a href="${U.person(k.id)}">${esc(PERS[k.id].n)}</a>${k.positie?` <span class="muted">(${esc(k.positie)})</span>`:''}`:k.type==='wedstrijd'&&MID[k.id]?mlink(MID[k.id],MID[k.id].n+' '+(MID[k.id].gf==null?'':sc(MID[k.id]))):k.type==='seizoen'?`<a href="${U.season(k.id)}">seizoen ${esc(k.id)}</a>`:k.type==='club'?clink(k.id):'').filter(Boolean)}
/* bladeren in de vergroting: lijst = de beelden van dezelfde galerij (of van de hele pagina) in schermvolgorde */
let VLIST=[],VIDX=-1;
function viewerLijst(el){const box=el.closest('.gal')||$('#main');
  if(box.classList.contains('bank')&&REG.bf&&REG.bf._rows)return REG.bf._rows.map(b=>b.id); /* beeldbank: alle beelden van de huidige keuze, ook die nog niet getoond zijn */const ids=[];for(const x of box.querySelectorAll('[data-beeld]')){const i=x.dataset.beeld;if(!ids.includes(i))ids.push(i)}return ids}
function viewerStap(d){if(VLIST.length<2)return;VIDX=(VIDX+d+VLIST.length)%VLIST.length;openViewer(VLIST[VIDX],true);const f=$(d<0?'#viewerprev':'#viewernext');if(f)f.focus()}
function openViewer(id,blader){const b=BMAP[id];if(!b)return;const dlg=$('#viewer');const links=koppelLinks(b);
  if(!blader){VIDX=VLIST.indexOf(id);if(VIDX<0){VLIST=[id];VIDX=0}}
  const nav=VLIST.length>1?`<button type="button" class="vnav prev" id="viewerprev" aria-label="Vorige">‹</button><button type="button" class="vnav next" id="viewernext" aria-label="Volgende">›</button><p class="vteller" aria-live="polite">${VIDX+1} / ${VLIST.length}</p>`:'';
  $('#viewerbody').innerHTML=`${isMedia(b)?videoPlayer(b):`<img src="${esc(bsrc(b.bestand))}" alt="${esc(b.bijschrift||b.soort)}">`}<p>${esc(b.bijschrift||'')}</p><p class="small">${b.datum?datumTxt(b.datum)+' · ':''}${esc(b.soort)} · ${bron(b)}</p>${rijenHtml(b)}${links.length?`<p class="small">${fotoRijen(b).length?'Verder gekoppeld aan':'Gekoppeld aan'}: ${links.join(', ')}</p>`:''}${(b.tags||[]).length?`<p class="small">Tags: ${b.tags.map(t=>`<span class="tag">${esc(t)}</span>`).join(' ')}</p>`:''}`;
  $('#viewerbody').insertAdjacentHTML('afterbegin',nav);
  if(!dlg.open){if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','')}}

/* ---------- OVER VVV: oprichting (data.json → oprichting, Delpher) en clubfeiten ---------- */
const datumVrij=d=>{if(!d)return '';const m=String(d).match(/^(\d{4})-(\d{2})-(\d{2})(?:\/(\d{2}))?$/);if(m)return m[4]?`${+m[3]}–${+m[4]} ${MON[+m[2]-1]} ${m[1]}`:fd(m[1]+'-'+m[2]+'-'+m[3]);if(/^\d{4}-\d{2}$/.test(d))return datumTxt(d);return esc(d)}; /* ook een los jaartal ('1985') blijft staan */
function bronRefs(ids){const B=(D.oprichting&&D.oprichting.bronnen)||[],BK=(D.oprichting&&D.oprichting.boeken)||[];const L=(ids||[]).map(id=>B.find(b=>b.id===id)||BK.find(b=>b.id===id)).filter(Boolean);
  return L.length?`<span class="refs">${L.map(b=>b.titel&&b.jaar&&!b.krant?`<span title="${esc(b.notitie||'')}">${esc(b.titel)} (${b.jaar})</span>`:b.url?`<a href="${esc(b.url)}" rel="noopener" target="_blank" title="${esc(b.titel||'')} (Delpher)">${esc(b.krant)} ${fds(b.datum)}</a>`:`${esc(b.krant)} ${fds(b.datum)}`).join(' · ')}</span>`:''}
const wedOp=(d,o)=>M.find(m=>m.d===d&&(!o||m.o===o||m.opp===o||m.n.includes(o)));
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
function pOver(tab){const t=['oprichting','tijdlijn','stadions'].includes(tab)?tab:'feiten';
  const tb=tabs([['#/vvv','Clubfeiten','feiten'],['#/vvv/tijdlijn','Tijdlijn','tijdlijn'],['#/vvv/stadions','Stadions','stadions'],['#/vvv/oprichting','Oprichting','oprichting']],t);
  const body=t==='oprichting'?oprichtingBody():t==='tijdlijn'?tijdlijnBody():t==='stadions'?stadionsBody():feitenBody();
  return head('Over VVV',`Venlosche Voetbal Vereniging, opgericht op ${D.oprichting?fd(D.oprichting.datum):'7 februari 1903'} in Venlo.`)+`<div class="wrap">${tb}${body}</div>`}
/* clubfeiten: stats.json → totalen */
function feitenBody(){
  const t=SS().totalen||{};const b=t.betaald,a=t.amateur;const op=D.oprichting&&D.oprichting.datum||'1903-02-07';
  const CJ=WEEK&&WEEK.club;const k=[kpi(fds(op),'opgericht in Venlo'),CJ&&CJ.jaren_sinds_oprichting!=null?kpi(CJ.jaren_sinds_oprichting,'jaar sinds de oprichting'):'',t.seizoenen_betaald!=null?kpi(t.seizoenen_betaald,'seizoenen betaald voetbal'):'',b?kpi(nf(b.wedstrijden),'officiële duels betaald voetbal'):'',b?kpi(`${nf(b.W)}-${nf(b.G)}-${nf(b.V)}`,'W-G-V'):'',b?kpi(nf(b.voor),'doelpunten'):'',a?kpi(nf(a.wedstrijden),'officiële amateurduels (tellen apart)'):'',t.oefenduels!=null?kpi(nf(t.oefenduels),'oefenduels (tellen niet mee)'):'',t.spelers_betaald!=null?kpi(nf(t.spelers_betaald),'spelers in het betaald voetbal'):''].filter(Boolean);
  const r=x=>x?`${wref(x)} (${fds(x.d)})`:'';const pl=(x,v,l)=>x?`${idlink(x.id,x.naam)} (${nf(x[v])}${l?' '+l:''})`:'';
  const rows=[['Opgericht',`${fd(op)} in Venlo, als Venlosche Voetbal Vereniging · <a href="#/vvv/oprichting">het verhaal</a>`],
    ...(D.oprichting&&D.oprichting.plaats?[['Plaats van oprichting',`${esc(D.oprichting.plaats.naam.charAt(0).toUpperCase()+D.oprichting.plaats.naam.slice(1))}${D.oprichting.plaats.adres?', '+esc(D.oprichting.plaats.adres):''} ${bronRefs(D.oprichting.plaats.bronnen)}`]]:[]),
    ['Eerste bekende duel',r(t.eerste_bekende_wedstrijd)],['Eerste officiële duel betaald voetbal',r(t.eerste_officiele_betaald)],
    ['Niveau nu',esc(t.huidig_niveau||'')],
    ['Seizoenen per niveau',Object.entries(t.seizoenen_per_niveau||{}).map(([l,n])=>`${esc(l)}: ${n}`).join(' · ')],
    ['Meeste officiële duels',pl(t.meeste_wedstrijden,'wedstrijden')],['Topscorer aller tijden',pl(t.topscorer,'goals','goals')],
    ['Meeste speelminuten',pl(t.meeste_minuten,'minuten')],['Meeste duels als trainer',t.trainer_meeste_wedstrijden?`${t.trainer_meeste_wedstrijden.id?idlink(t.trainer_meeste_wedstrijden.id,t.trainer_meeste_wedstrijden.naam):esc(t.trainer_meeste_wedstrijden.naam)} (${t.trainer_meeste_wedstrijden.wedstrijden})`:''],
    ['Trainers in het betaald voetbal',t.trainers_betaald!=null?nf(t.trainers_betaald):''],
    ['Grootste zege',r(t.grootste_zege)],['Publieksrecord',t.meeste_publiek?`${wref(t.meeste_publiek,t.meeste_publiek.naam)} · ${nf(t.meeste_publiek.a)} toeschouwers (${fds(t.meeste_publiek.d)})`:'']].filter(x=>x[1]);
  const nv=SS().niveaus||[];const cn=D.clubnamen||[];
  return `<section class="sec"><div class="kpis light">${k.join('')}</div><div class="panel"><dl class="info">${rows.map(([x,y])=>`<dt>${x}</dt><dd>${y}</dd>`).join('')}</dl></div><p class="small muted">De cijfers tellen officiële duels: competitie, KNVB-beker, nacompetitie en Europees. Betaald voetbal (vanaf 1954) en amateurtijd tellen apart. Meer in <a href="#/records">Records</a>, <a href="#/palmares">Palmares</a> en de <a href="#/vvv/tijdlijn">Tijdlijn</a>.</p></section>
  ${nv.length?`<section class="sec"><h2>Duels per niveau</h2><div class="scroll"><table><thead><tr><th scope="col">Niveau</th><th scope="col" class="n">Seizoenen</th><th scope="col" class="hide-s">Periode</th><th scope="col" class="n">Competitie</th><th scope="col" class="n">W-G-V</th><th scope="col" class="n">Officieel</th><th scope="col" class="n hide-s">W-G-V</th><th scope="col" class="n hide-s">Volgend jubileum</th></tr></thead><tbody>${nv.map(x=>`<tr><td>${LVS.includes(x.niveau)?`<a href="#/records/${lslug(x.niveau)}">${esc(x.niveau)}</a>`:esc(x.niveau)}</td><td class="n">${x.seizoenen}</td><td class="small hide-s">${esc(x.van||'')} – ${esc(x.tot||'')}</td><td class="n">${x.competitie?nf(x.competitie.wedstrijden):''}</td><td class="n">${blk(x.competitie)}</td><td class="n">${x.officieel?nf(x.officieel.wedstrijden):''}</td><td class="n hide-s">${blk(x.officieel)}</td><td class="n hide-s">${x.volgend_jubileum_competitie?nf(x.volgend_jubileum_competitie)+'e':''}</td></tr>`).join('')}</tbody></table></div><p class="small muted">Volgend jubileum: het eerstvolgende ronde aantal competitieduels op dat niveau.</p></section>`:''}
  ${cn.length?`<section class="sec"><h2>De naam van de club</h2><div class="scroll"><table><thead><tr><th scope="col">Naam</th><th scope="col">Voluit</th><th scope="col">Periode</th><th scope="col" class="hide-s">Toelichting</th></tr></thead><tbody>${cn.map(c=>`<tr><td><b>${esc(c.naam)}</b></td><td class="small">${esc(c.volledig||'')}</td><td class="small nw">${datumVrij(c.van)} – ${c.tot?datumVrij(c.tot):'nu'}</td><td class="small hide-s">${esc(c.notitie||'')}</td></tr>`).join('')}</tbody></table></div></section>`:''}
  ${clubLogos('VVV-Venlo','overige seizoenen · huidig logo')}${kleurenBlok()}`}
/* clubkleuren van VVV (data.json → clubkleuren): alleen vastgelegde periodes, met een kleurstaal uit de tekst (bijv. rood-wit); niets aangevuld of geraden */
const KLEUR={rood:'var(--rood)',wit:'#ffffff',geel:'var(--geel)',zwart:'#111111',blauw:'#1f4fa3',groen:'#2e7d32'};
function kleurenBlok(){const K0=D.clubkleuren||[];if(!K0.length)return '';const volg=x=>x.deel?(delenVan(x.van)||[]).findIndex(y=>y.deel===x.deel):-1;
  const K=K0.map((x,i)=>[x,i]).sort((a,b)=>a[0].van.localeCompare(b[0].van)||volg(a[0])-volg(b[0])||a[1]-b[1]).map(x=>x[0]);
  const staal=t=>{const c=String(t||'').toLowerCase().split(/[-\s/]+/).map(w=>KLEUR[w]).filter(Boolean);return c.length?`<span class="kstaal" aria-hidden="true">${c.map(x=>`<span style="background:${x}"></span>`).join('')}</span>`:''};
  const per=x=>x.van&&x.tot&&x.van===x.tot?esc(x.van):x.van&&x.tot?`${esc(x.van)} t/m ${esc(x.tot)}`:x.van?`vanaf ${esc(x.van)}`:x.tot?`tot en met ${esc(x.tot)}`:'';
  return `<section class="sec"><h2>Clubkleuren door de jaren heen</h2><div class="kleurhist">${K.map(x=>`<div class="kleurtegel">${staal(x.tekst)}<b>${esc(x.tekst)}</b><span class="small">${per(x)}${x.deel?` · ${esc(deelPloeg(x.van,x.deel)||x.deel)} (${esc(x.deel)})`:''}</span>${x.notitie?`<span class="small muted">${esc(x.notitie)}</span>`:''}${(x.bronnen||[]).length?`<span class="small muted">Bron: ${x.bronnen.map(esc).join('; ')}</span>`:''}</div>`).join('')}</div>${kleurOpen().length?'<p class="small muted">Andere periodes nog niet vastgelegd.</p>':''}</section>`}
/* tijdlijn (stats.json → tijdlijn, beide tijdperken): filter op tijdperk en soort, bronnen zichtbaar */
const TLS={oprichting:'Oprichting',naam:'Naam',club:'Club',begin:'Begin',stadion:'Stadion',niveau:'Niveau',promotie:'Promotie',degradatie:'Degradatie',prijs:'Prijs',europa:'Europa',record:'Record',trainer:'Trainer',jubileum:'Jubileum',spelers:'Spelers',bestuur:'Bestuur',overig:'Overig'};
function tlItem(x){const w=x.w&&MID[x.w];const st=x.stadion&&(SS().stadions||{})[x.stadion];
  const extra=[x.id?idlink(x.id):'',(x.ids||[]).length?x.ids.map(i=>idlink(i)).join(', '):'',st?`<a href="${U.stadion(x.stadion)}">${esc(st.naam)}</a>`:''].filter(Boolean).join(' · ');
  return `<li data-soort="${esc(x.soort)}" data-tp="${esc(x.tijdperk||'')}"${x.tijdperk==='A'?' class="am"':''}><span class="td">${datumVrij(x.d)}</span><span><span class="tag k">${esc(TLS[x.soort]||x.soort)}</span>${x.tijdperk==='A'?' <span class="tag k">amateurtijd</span>':''} ${w?`<a href="${U.match(w)}">${esc(x.tekst)}</a>`:esc(x.tekst)}${x.zeker===false?' <span class="small muted">(niet zeker)</span>':''}${extra?`<br><span class="small">${extra}</span>`:''}${x.notitie?`<br><span class="small muted">${esc(x.notitie)}</span>`:''}${(x.bronnen||[]).length?`<br><span class="small muted">Bron: ${x.bronnen.map(esc).join('; ')}</span>`:''}</span></li>`}
function tijdlijnBody(){const TL=SS().tijdlijn||[];if(!TL.length)return '<p class="empty">Geen tijdlijn beschikbaar.</p>';
  const soorten=[...new Set(TL.map(x=>x.soort))];
  return `<section class="sec"><h2>Tijdlijn van de club</h2><p class="small muted">Van de oprichting in 1903 tot nu, in beide tijdperken: de amateurtijd (tot 1954) en het betaald voetbal.</p>${filterBlock('tlf',{key:'tlf',label:'Tijdlijn filteren',items:TL,lim:1e9,
    preds:{tp:(x,v)=>x.tijdperk===v,soort:(x,v)=>x.soort===v,q:(x,v)=>(x.tekst+' '+(x.bronnen||[]).join(' ')).toLowerCase().includes(v.trim().toLowerCase())},
    facets:[{key:'tp',label:'Tijdperk',opts:()=>[['','Beide tijdperken'],['A','Amateurtijd',x=>x.tijdperk==='A'],['B','Betaald voetbal',x=>x.tijdperk==='B']]},{key:'soort',label:'Soort',opts:()=>[['','Alle soorten'],...soorten.map(s=>[s,TLS[s]||s,x=>x.soort===s])]}],
    search:{label:'Zoek in de tijdlijn',ph:'bijv. De Koel of beker'},
    render:rows=>rows.length?`${rijen(rows.length,'moment','momenten')}<ol class="tlijn" id="tl">${rows.map(tlItem).join('')}</ol>`:'<p class="empty">Niets gevonden met deze keuze.</p>'})}</section>`}
/* stadions: stats.json → stadions en stadion_per_wedstrijd */
const dKort=d=>/^\d{4}-\d{2}-\d{2}$/.test(d)?fds(d):datumVrij(d);const perTxt=(van,tot)=>`${van?dKort(van):'?'} – ${tot?dKort(tot):'nu'}`;
function stadionsBody(){const S2=Object.entries(SS().stadions||{});if(!S2.length)return '<p class="empty">Geen stadions bekend.</p>';
  const isV=([,x])=>!!(x.thuisstadion_vvv||[]).length;
  const rij=([id,x])=>{const b=x.betaald,a=x.amateur;return `<tr data-href="${U.stadion(id)}"><td><a href="${U.stadion(id)}">${esc(x.naam)}</a></td><td class="small">${esc(x.plaats||'')}</td><td class="small hide-s">${(x.thuisstadion_vvv||[]).map(p=>perTxt(p.van,p.tot)).join(', ')||(x.clubs||[]).map(esc).join(', ')}</td><td class="n">${b?nf(b.wedstrijden):''}</td><td class="n">${b?blk(b):''}</td><td class="n hide-s">${a?nf(a.wedstrijden):''}</td></tr>`};
  const sv=(x,b,k)=>x[b]&&x[b][k]!=null?x[b][k]:null;
  const tb=(L,id)=>sTable(id,{rows:L,row:rij,tie:(p,q)=>p[1].naam.localeCompare(q[1].naam),cols:[{k:'n',l:'Stadion',key:([,x])=>x.naam},{k:'pl',l:'Plaats',key:([,x])=>x.plaats||null},
    {k:'th',l:'Thuishaven',c:'hide-s',key:([,x])=>(x.thuisstadion_vvv||[]).length?(x.thuisstadion_vvv[0].van||null):((x.clubs||[]).join(', ')||null)},{k:'b',l:'Duels betaald',c:'n',key:([,x])=>sv(x,'betaald','wedstrijden'),d:-1},{k:'W',l:'W-G-V',c:'n',key:([,x])=>sv(x,'betaald','W'),d:-1},{k:'a',l:'Amateur',c:'n hide-s',key:([,x])=>sv(x,'amateur','wedstrijden'),d:-1}]});
  const vv=S2.filter(isV),an=S2.filter(x=>!isV(x)).sort((p,q)=>((q[1].betaald||{}).wedstrijden||0)-((p[1].betaald||{}).wedstrijden||0)||p[1].naam.localeCompare(q[1].naam));
  return `<section class="sec"><h2>Thuisstadions van VVV</h2>${tb(vv,'stv')}</section><section class="sec"><h2>Andere stadions</h2><p class="small muted">Stadions van tegenstanders en andere speelplaatsen waar VVV speelde. Het stadion is niet van elke wedstrijd bekend.</p>${tb(an,'sta')}</section>`}
function pStadion(id){const x=(SS().stadions||{})[id];if(!x)return notFound();
  const SPW=SS().stadion_per_wedstrijd||{};const ms=M.filter(m=>SPW[m.wid]&&SPW[m.wid].st===id);
  const blok=(b,l)=>b?`<div class="panel"><h3>${l}</h3><div class="kpis light">${kpi(nf(b.wedstrijden),'officiële duels')}${kpi(blk(b),'W-G-V')}${kpi(dsl(b),'doelsaldo')}${b.thuis!=null?kpi(`${b.thuis} / ${b.uit}`,'thuis / uit'):''}</div>${nsNoot(b)}<dl class="info">${b.eerste?`<dt>Eerste duel</dt><dd>${wref(b.eerste)} (${fds(b.eerste.d)})</dd>`:''}${b.laatste?`<dt>Laatste duel</dt><dd>${wref(b.laatste)} (${fds(b.laatste.d)})</dd>`:''}${b.meeste_publiek?`<dt>Meeste publiek</dt><dd>${wref(b.meeste_publiek)} · ${nf(b.meeste_publiek.a)} toeschouwers (${fds(b.meeste_publiek.d)})</dd>`:''}</dl></div>`:'';
  const sub=[x.plaats?esc(x.plaats):'',x.geopend?'geopend '+fds(x.geopend):'',x.gesloten?'gesloten '+fds(x.gesloten):''].filter(Boolean).join(' · ');
  return `<section class="hero"><div class="wrap"><p class="crumb"><a href="#/vvv/stadions">Stadions</a></p><h1 tabindex="-1">${esc(x.naam)}</h1>${sub?`<p class="sub">${sub}</p>`:''}${(x.thuisstadion_vvv||[]).length?`<p class="labels"><span class="tag">Thuisstadion van VVV</span> ${x.thuisstadion_vvv.map(p=>esc(perTxt(p.van,p.tot))).join(', ')}</p>`:''}${(x.clubs||[]).length?`<p class="small">Thuishaven van ${x.clubs.map(clink).join(', ')}</p>`:''}</div></section>
  <div class="wrap">${(x.namen||[]).length?`<section class="sec"><h2>Namen door de jaren</h2><ul class="list dated">${x.namen.map(n=>`<li><span class="small nw">${esc(perTxt(n.van,n.tot))}</span><span>${esc(n.naam)}</span></li>`).join('')}</ul></section>`:''}
  <section class="sec grid2">${blok(x.betaald,'Betaald voetbal')}${blok(x.amateur,'Amateurtijd')}</section>${x.oefenduels?`<p class="small muted">Daarnaast ${x.oefenduels} oefenduel${x.oefenduels>1?'s':''} (tellen niet mee).</p>`:''}
  ${x.notitie?`<p>${esc(x.notitie)}</p>`:''}${(x.bronnen||[]).length?`<p class="small muted">Bron: ${x.bronnen.map(esc).join('; ')}</p>`:''}${x.uit_wedstrijddata?'<p class="small muted">Alleen bekend uit de wedstrijdgegevens; nog niet in het stadionregister.</p>':''}
  ${ms.length?`<section class="sec"><h2>Wedstrijden in dit stadion</h2><p class="small muted">Bij een thuisduel van de thuisclub is het stadion vaak afgeleid uit de periode waarin de club er speelde (vermoedelijk).</p>${matchFilter('stf',ms,{key:'st'+id,newest:1,lim:300})}</section>`:''}${gallery(beeldenVan('stadion',id),'Beelden')}</div>`}

/* ---------- ONTDEKKEN: startpagina (opzet van de ontdekpagina van het ChatGPT-ontwerp, stijl van site/) ---------- */
const BV=id=>{const b=BMAP[id];return b?{...b,cap:b.bijschrift||''}:null};
const kortCap=t=>{t=String(t||'').split('\n')[0];return t.length>110?t.slice(0,107).replace(/\s+\S*$/,'')+'…':t};
/* beelden van de dag: wisselt per kalenderdag (keuze, geen telling) */
function dagBeelden(n){const L=BB.beelden.filter(b=>!isMedia(b)&&(b.thumb||b.bestand)&&['wedstrijdfoto','teamfoto','portret'].includes(b.soort)&&b.bijschrift);if(!L.length)return [];
  const d=new Date();let s=d.getFullYear()*372+d.getMonth()*31+d.getDate();const out=[];const seen=new Set();
  while(out.length<Math.min(n,L.length)){s=(s*1103515245+12345)%2147483648;const b=L[s%L.length];if(!seen.has(b.id)){seen.add(b.id);out.push({...b,cap:kortCap(b.bijschrift)})}}return out}
const nieuwsteBeelden=n=>BB.beelden.filter(b=>b.toegevoegd).sort((a,b)=>a.toegevoegd<b.toegevoegd?1:a.toegevoegd>b.toegevoegd?-1:a.id<b.id?1:-1).slice(0,n).map(b=>({...b,cap:kortCap(b.bijschrift)}));
function pHome(){
  const W=WEEK||{};const vw=W.volgende_wedstrijd;
  const hb=hoofdTeamfoto('1958-1959')||BV('b0065');
  const hero=`<section class="ux-hero"><div class="wrap ux-hero-grid"><div>
    <p class="eyebrow">VVV-Venlo · het historisch archief</p>
    <h1 tabindex="-1">Onze club.<br>Jouw herinneringen.</h1>
    <p class="ux-lead">Van De Kraal naar De Koel. Vind die ene speler, herbeleef een wedstrijd en ontdek verhalen die je nog niet kende.</p>
    <form class="ux-search" role="search" data-zoek><label class="sr" for="ux-q">Zoek in het hele archief</label><input id="ux-q" type="search" name="q" placeholder="Speler, tegenstander, seizoen of foto" autocomplete="off"><button type="submit">Zoeken</button></form>
    <p class="ux-examples">Probeer <a href="#/zoeken/Honda">Honda</a> <a href="${U.season('1958-1959')}">Bekerjaar 1959</a> <a href="${U.stadion('de-kraal')}">De Kraal</a></p></div>
   ${hb?`<figure class="ux-photo"><button type="button" class="imgbtn" data-beeld="${esc(hb.id)}" aria-label="Vergroot de teamfoto van 1958-1959"><img src="${esc(bsrc(hb.kthumb||hb.thumb||hb.bestand))}" alt="Elftal van VVV 1958-1959 met de KNVB-beker"></button><figcaption><b>Een elftal. Een beker. Een herinnering voor altijd.</b><small>1958–1959 · ${bron(hb)}</small></figcaption></figure>`:''}
  </div></section>`;
  const komt=vw?`<section class="ux-upcoming"><div class="wrap"><div><p class="eyebrow">De volgende wedstrijd, met een verleden</p><h2>${esc(vw.n)}</h2><p>${fd(vw.d)} · ${vw.t?esc(vw.t):'tijd nog niet bekend'}${vw.dagen===0?' · vandaag':vw.dagen===1?' · morgen':''}</p>${W.tellers&&W.tellers.volgende_officiele_wedstrijd&&vw.c!=='V'?`<p class="ux-teller">Officieel duel nummer ${nf(W.tellers.volgende_officiele_wedstrijd)} in het betaald voetbal</p>`:''}<small>Volgens het programma. Wijzigingen voorbehouden.</small></div>${TEG(vw.o)?`<a class="ux-button" href="${U.club(vw.o)}">Duik in de onderlinge historie</a>`:''}</div></section>`:'';
  const vb=vw?clubBeelden(vw.o):[];
  const tegenBeeld=vb.length?`<section class="ux-band"><div class="wrap"><div class="ux-title"><div><p class="eyebrow">Uit het archief</p><h2>Eerder tegen ${esc(vw.o)}</h2></div>${TEG(vw.o)?`<a href="${U.club(vw.o)}">Alle duels en beelden</a>`:''}</div><div class="gal ux-gal">${vb.slice(0,6).map(b=>fig(b)).join('')}</div></div></section>`:'';
  const deuren=`<nav class="ux-doors" aria-label="Snel naar"><div class="wrap">${[[ '#/wedstrijden','Wedstrijden','Vind dat ene duel'],['#/seizoenen','Seizoenen & selecties','Jaar voor jaar'],['#/personen','Spelers','De gezichten van VVV'],['#/palmares','Palmares','De prijzen en promoties'],['#/beeldbank','Beeldarchief','Duik in de collectie']].map(([h,t,s])=>`<a href="${h}"><b>${t}</b><span>${s}</span></a>`).join('')}</div></nav>`;
  const vk=VERH.filter(x=>!x.concept).slice(0,3);
  const themas=vk.length?`<section class="ux-band ux-light"><div class="wrap"><div class="ux-title"><div><p class="eyebrow">De verhalen achter de cijfers</p><h2>Duik in een verhaal</h2></div><a href="#/verhalen">Alle verhalen</a></div><div class="ux-cards">${vk.map(verhaalKaart).join('')}</div></div></section>`:'';
  const dag=dagBeelden(3);
  const kast=dag.length?`<section class="ux-band"><div class="wrap"><div class="ux-title"><div><p class="eyebrow">Elke dag iets te ontdekken</p><h2>Uit de archiefkast</h2></div><a href="#/beeldbank">Alle beelden</a></div><div class="gal ux-gal">${dag.map(b=>fig(b)).join('')}</div></div></section>`:'';
  const week=`<section class="ux-band ux-light"><div class="wrap grid2"><div class="panel jarig">${W.jarigen_nu?(jarigenBlok(W.jarigen_nu,'Jarig')||'<h2>Jarig</h2><p class="muted">Gisteren, vandaag en morgen is niemand jarig.</p>'):(jarigenBlok(W.jarigen)||'<h2>Jarig deze week</h2><p class="muted">Deze week is er niemand jarig.</p>')}</div>
    <div class="ux-side"><div><p class="eyebrow">Ontdek een andere kant</p><h2>Hoe begon het allemaal?</h2><p>Ontmoet de oprichters, blader door de clubgeschiedenis en ontdek hoe VVV door de jaren veranderde.</p><a class="ux-button dark" href="#/vvv/oprichting">Het verhaal van VVV</a></div>
     <div><p class="eyebrow">Toeval bestaat</p><h2>Een duel dat je nog niet kende</h2><p>Laat je verrassen door een wedstrijd uit het archief.</p><button type="button" class="ux-button dark" data-verras>Verras me</button></div>
     <div><p class="eyebrow">Help het archief</p><h2>Heb jij iets van VVV?</h2><p>Foto's, programmaboekjes, knipsels of een verhaal: stuur het in, dan zoeken we het uit.</p><a class="ux-button dark" href="#/contact">Iets insturen</a></div>
     </div></div></section>`;
  const nw=nieuwsteBeelden(3);
  const nieuw=nw.length?`<section class="ux-band"><div class="wrap"><div class="ux-title"><h2>Onlangs toegevoegd</h2><a href="#/beeldbank">Alle beelden</a></div><div class="gal ux-gal">${nw.map(b=>fig(b)).join('')}</div></div></section>`:'';
  const meer=`<details class="ux-details wrap"><summary>Meer weekweetjes, mijlpalen en seizoenstatistieken</summary>${homeMeer()}</details>`;
  return hero+komt+deuren+tegenBeeld+themas+kast+week+nieuw+meer;
}
/* zoeken in het hele archief (#/zoeken/<tekst>): alleen filteren, de aantallen zijn rijen van de zoekresultaten */
function pZoeken(q){q=String(q||'').trim();const ql=q.toLowerCase(),qn=NRM(q);
  const form=`<form class="ux-search big" role="search" data-zoek><label class="sr" for="zq">Zoek in het hele archief</label><input id="zq" type="search" name="q" value="${esc(q)}" placeholder="Speler, tegenstander, seizoen of foto" autocomplete="off"><button type="submit">Zoeken</button></form>`;
  if(qn.length<2)return head('Zoeken','Zoek op speler, trainer, tegenstander, seizoen, wedstrijd of foto.')+`<section class="sec wrap">${form}</section>`;
  const pers=Object.values(PERS).filter(x=>NRM(x.n).includes(qn)).sort((a,b)=>a.n.localeCompare(b.n));
  const clubs=Object.keys(SS().tegenstanders||{}).filter(o=>NRM(o).includes(qn)).sort();
  const ss=allSeasons().filter(s=>s.includes(q)).reverse();
  const ms=M.filter(qMatch(q)).reverse();
  const bs=BB.beelden.filter(b=>NRM(b.bijschrift).includes(qn)).map(b=>({...b,cap:kortCap(b.bijschrift)}));
  const sec=(t,n,body)=>n?`<section class="sec"><h2>${t}</h2>${body}</section>`:'';
  const niets=!pers.length&&!clubs.length&&!ss.length&&!ms.length&&!bs.length;
  return head(`Zoeken: ${esc(q)}`)+`<div class="wrap"><section class="sec">${form}</section>${niets?'<p class="empty">Niets gevonden. Probeer een andere schrijfwijze of een deel van de naam.</p>':''}
   ${sec('Personen',pers.length,`<ul class="ux-chips">${pers.slice(0,60).map(x=>`<li>${idlink(x.id)}</li>`).join('')}</ul>${pers.length>60?rijen(pers.length,'persoon','personen'):''}`)}
   ${sec('Tegenstanders',clubs.length,`<ul class="ux-chips">${clubs.map(o=>`<li><span class="clubcell">${badge(o)}${clink(o)}</span></li>`).join('')}</ul>`)}
   ${sec('Seizoenen',ss.length,`<ul class="ux-chips">${ss.map(s=>`<li><a href="${U.season(s)}">${esc(s)}</a></li>`).join('')}</ul>`)}
   ${sec('Wedstrijden',ms.length,matchTable(ms,{lim:30})+rijen(ms.length,'wedstrijd gevonden','wedstrijden gevonden')+(ms.length>30?`<p class="small"><a href="#/wedstrijden">Verder zoeken bij Wedstrijden</a> (zoekveld).</p>`:''))}
   ${sec('Beelden',bs.length,`<div class="gal">${bs.slice(0,12).map(b=>fig(b)).join('')}</div>${rijen(bs.length,'beeld gevonden','beelden gevonden')}${bs.length>12?'<p class="small"><a href="#/beeldbank">Verder zoeken in de beeldbank</a>.</p>':''}`)}</div>`}

/* ---------- VERHALEN (site/verhalen/verhalen.json; zie LEESMIJ.md daar) ---------- */
let VERH=[];
const verhaalHref=x=>'#/verhaal/'+encodeURIComponent(x.id);
function verhaalKaart(x){const b=BV(x.beeld);return `<article class="ux-card"><a href="${verhaalHref(x)}">${b?`<img loading="lazy" src="${esc(bsrc(b.thumb||b.bestand))}" alt="">`:''}<div><p class="eyebrow">${esc(x.kop||'')}</p><h3>${esc(x.titel)}</h3><p>${esc(x.samenvatting||'')}</p><span class="ux-more">${x.audio&&x.audio.bestand?'♪ Lees of beluister het verhaal':'Lees het verhaal'} →</span></div></a>${b?`<p class="ux-credit">Foto: ${esc(b.bron||'onbekend')}</p>`:''}</article>`}
/* links en beelden in de tekst: [[w:id|tekst]] [[p:id]] [[s:seizoen]] [[c:club]] [[st:stadion]] [[b:beeld]] */
function vLink(t,id,lab){id=String(id).trim();
  if(t==='w'){const m=MID[id];return m?`<a href="${U.match(m)}">${esc(lab||m.n+' '+sc(m))}</a>`:esc(lab||id)}
  if(t==='p'){const x=PERS[id];return x?`<a href="${U.person(id)}">${esc(lab||x.n)}</a>`:esc(lab||id)}
  if(t==='s')return allSeasons().includes(id)?`<a href="${U.season(id)}">${esc(lab||id)}</a>`:esc(lab||id);
  if(t==='c')return TEG(id)?`<a href="${U.club(id)}">${esc(lab||id)}</a>`:esc(lab||id);
  if(t==='st'){const s=(SS().stadions||{})[id];return s?`<a href="${U.stadion(id)}">${esc(lab||s.naam)}</a>`:esc(lab||id)}
  return esc(lab||id)}
function vInline(s){return esc(s).replace(/\s?\[(\d{1,2})\](?!\])/g,(a,n)=>`<sup class="vnoot"><button type="button" data-vb="${n}" aria-label="Bron ${n}">${n}</button></sup>`).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\[\[(w|p|s|c|st):([^\]|]+)(?:\|([^\]]+))?\]\]/g,(a,t,id,lab)=>vLink(t,id.replace(/&#39;/g,"'").replace(/&amp;/g,'&'),lab&&lab.replace(/&#39;/g,"'").replace(/&amp;/g,'&')))}
function vBeeld(x,id){const b=BV(id),cap=x&&x.beeldbijschriften&&x.beeldbijschriften[id];return b&&cap?{...b,cap}:b}
/* bronnen bij een verhaal: "[n] Vermelding | https://…" of "| beeld:<id>" (adres uit beelden.json) wordt gegroepeerd per voetnoot n; de lijst staat standaard dicht */
function vBronnen(L){if(!(L||[]).length)return '';
  const it=L.map(s=>{s=String(s);const n=(s.match(/^\[(\d+)\]\s*/)||[])[1];s=s.replace(/^\[\d+\]\s*/,'');const m=s.match(/^(.*?) \| (https?:\/\/\S+|beeld:\w+)$/);
    const bb=m&&m[2].startsWith('beeld:')?BMAP[m[2].slice(6)]:null;const u=bb?bsrc(bb.bestand):m&&!m[2].startsWith('beeld:')?m[2]:'';
    const t=m?m[1]:s;const h=u&&!/historie\.vvv-venlo\.nl/.test(u)?u:'';return {n,html:h?`<a href="${esc(h)}" target="_blank" rel="noopener noreferrer">${esc(t)}</a>`:esc(t)}});
  if(L.length<=3&&!it.some(x=>x.n))return `<p class="small muted">Bron${L.length>1?'nen':''}: ${it.map(x=>x.html).join('; ')}</p>`;
  const groepen=[];for(const x of it){const g=groepen.find(g=>g.n===x.n);if(g)g.l.push(x.html);else groepen.push({n:x.n,l:[x.html]})}
  groepen.sort((a,b)=>(+a.n||0)-(+b.n||0));
  return `<section class="sec"><details class="vbron"><summary>Bronnen bekijken</summary>${groepen.some(g=>g.n)?`<ol class="vbron-l">${groepen.map(g=>`<li id="vb-${esc(g.n||'x')}" value="${esc(g.n||'')}">${g.l.join('<span class="sep"> · </span>')}</li>`).join('')}</ol>`:`<ul class="vbron-l">${groepen[0].l.map(h=>`<li>${h}</li>`).join('')}</ul>`}</details></section>`}
function vTekst(txt,x){return String(txt||'').split(/\n\s*\n/).map(bl=>{bl=bl.trim();if(!bl)return '';
  const yt=bl.match(/^\[\[yt:([\w-]{11})\|([^\]\n]+)\]\]$/);
  if(yt)return `<p><a href="https://www.youtube.com/watch?v=${yt[1]}" target="_blank" rel="noopener noreferrer">▶ ${esc(yt[2])} (YouTube)</a></p>`;
  const bm=bl.match(/^\[\[b:([^\]|]+)\]\]$/);if(bm){const b=vBeeld(x,bm[1]);return b?`<div class="vbeeld">${fig(b)}</div>`:''}
  if(bl.startsWith('## '))return `<h2>${vInline(bl.slice(3))}</h2>`;
  if(/^- /.test(bl))return `<ul>${bl.split('\n').map(l=>`<li>${vInline(l.replace(/^- /,''))}</li>`).join('')}</ul>`;
  return `<p>${vInline(bl).replace(/\n/g,'<br>')}</p>`}).join('')}
/* luisterverhaal: verhaal.audio = {bestand, duur, hoofdstukken:[seconden | {t,titel}]} (zie LEESMIJ.md); de speler staat boven de tekst */
function vLuister(x){const a=x.audio;if(!a||!a.bestand)return '';
  const hs=(a.hoofdstukken||[]).map(h=>h&&typeof h==='object'?h:{t:h});const min=a.duur?Math.round(a.duur/60):0;
  return `<section class="vluister" aria-label="Luisterverhaal" data-vl="${esc(x.id)}"><div class="vl-kop"><span class="vl-ico" aria-hidden="true">♪</span><div><h2>Luister naar dit verhaal</h2><p>${['Luisterverhaal',min?min+' minuten':'',hs.length>1?hs.length+' hoofdstukken':''].filter(Boolean).join(' · ')}</p></div></div>
  <audio controls preload="none" src="${esc(a.bestand)}">Je browser kan dit luisterverhaal niet afspelen. <a href="${esc(a.bestand)}">Download het luisterverhaal</a>.</audio>
  ${hs.length>1?`<div class="vl-hs" role="group" aria-label="Hoofdstukken"><span class="vl-lab">Hoofdstuk</span>${hs.map((h,i)=>`<button type="button" data-vt="${+h.t||0}" title="${esc(h.titel||'Hoofdstuk '+(i+1))} · vanaf ${tijd(h.t)}" aria-label="Hoofdstuk ${i+1}${h.titel?': '+esc(h.titel):''}, vanaf ${tijd(h.t)}">${h.titel?(i+1)+'. '+esc(h.titel):i+1}</button>`).join('')}</div>`:''}</section>`}
/* hoofdstuk kiezen; het huidige hoofdstuk markeren; onthouden waar de luisteraar bleef (alleen in deze browser) */
const vlKey=box=>'vvv-luister-'+box.dataset.vl;
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-vt]');if(!b)return;const au=b.closest('.vluister').querySelector('audio');if(!au)return;
  const t=+b.dataset.vt,zet=()=>{au.currentTime=t};if(au.readyState>=1)zet();else au.addEventListener('loadedmetadata',zet,{once:true});
  const pr=au.play();if(pr&&pr.catch)pr.catch(()=>{})});
document.addEventListener('loadedmetadata',e=>{const au=e.target,box=au.closest&&au.closest('.vluister');if(!box||au.currentTime>1)return;
  try{const t=+localStorage.getItem(vlKey(box));if(t>10&&t<au.duration-15)au.currentTime=t}catch(err){}},true);
document.addEventListener('timeupdate',e=>{const au=e.target,box=au.closest&&au.closest('.vluister');if(!box)return;
  let k=-1;const bs=[...box.querySelectorAll('[data-vt]')];bs.forEach((b,i)=>{if(au.currentTime>=+b.dataset.vt)k=i});
  bs.forEach((b,i)=>{if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});
  if(!au.paused&&Math.floor(au.currentTime)%5===0)try{localStorage.setItem(vlKey(box),Math.floor(au.currentTime))}catch(err){}},true);
document.addEventListener('ended',e=>{const au=e.target,box=au.closest&&au.closest('.vluister');if(box)try{localStorage.removeItem(vlKey(box))}catch(err){}},true);
function pVerhalen(){const L=VERH.filter(x=>!x.concept);
  return head('Verhalen','Artikelen over mooie momenten uit de historie van VVV, met de wedstrijden, mensen en beelden erbij.')+`<section class="sec wrap">${L.length?`<div class="ux-cards">${L.map(verhaalKaart).join('')}</div>`:'<p class="empty">Nog geen verhalen.</p>'}</section>`}
function pVerhaal(id){const x=VERH.find(v=>v.id===id);if(!x)return notFound();
  const hb=vBeeld(x,x.beeld);
  const ms=(x.wedstrijden||[]).map(w=>MID[w]).filter(Boolean).sort((a,b)=>a.d<b.d?-1:1);
  const pers=(x.personen||[]).filter(i=>PERS[i]);
  /* beelden: eigen keuze, anders alles wat aan de gekoppelde wedstrijden, seizoenen en stadions hangt */
  let bs=[];if(x.beelden)bs=x.beelden.map(id=>vBeeld(x,id)).filter(Boolean);else{const seen=new Set([x.beeld,...((x.tekst||'').match(/\[\[b:[^\]]+\]\]/g)||[]).map(s=>s.slice(4,-2))]);
    for(const [t,L] of [['wedstrijd',x.wedstrijden],['stadion',x.stadions],['seizoen',x.seizoenen]])for(const k of L||[])for(const b of beeldenVan(t,k))if(!seen.has(b.id)){seen.add(b.id);bs.push(b)}}
  /* kantlijn: kerncijfers uit stats.json van de koppelingen */
  const side=[];
  for(const s of x.seizoenen||[]){const z=SZN(s);if(z&&z.betaald)side.push(`<div class="panel"><h3>Seizoen <a href="${U.season(s)}">${esc(s)}</a></h3><p>${esc(lvS(s))}${z.plek?` · ${esc(z.plek.plaats)}e van ${z.plek.van}`:''}</p><p>${z.betaald.wedstrijden} officiële duels · ${blk(z.betaald)} · ${dsl(z.betaald)}</p>${labTags(labS(s))}</div>`)}
  for(const s of x.stadions||[]){const st=(SS().stadions||{})[s];if(st)side.push(`<div class="panel"><h3><a href="${U.stadion(s)}">${esc(st.naam)}</a></h3><p>${esc(st.plaats||'')}${(st.thuisstadion_vvv||[]).length?' · thuisstadion van VVV':''}</p>${st.betaald?`<p>Betaald voetbal: ${nf(st.betaald.wedstrijden)} officiële duels (${blk(st.betaald)})</p>`:''}${st.amateur?`<p>Amateurtijd: ${nf(st.amateur.wedstrijden)} officiële duels (${blk(st.amateur)})</p>`:''}</div>`)}
  if(ms.length===1){const m=ms[0];side.push(`<div class="panel"><h3>De wedstrijd</h3><p>${mlink(m,m.n+' '+sc(m))}</p><p class="small">${fd(m.d)} · ${esc(soortTxt(m))}${m.zonder_publiek?' · '+esc(zpTxt(m)):m.a?' · '+nf(m.a)+' toeschouwers':''}${m.tr?' · trainer '+esc(m.tr):''}</p></div>`)}
  const meta=[x.auteur?'Door '+esc(x.auteur):'',x.gepubliceerd?'geplaatst '+fds(x.gepubliceerd):'',x.bijgewerkt?'bijgewerkt '+fds(x.bijgewerkt):''].filter(Boolean).join(' · ');
  const ander=VERH.filter(v=>v.id!==x.id&&!v.concept).slice(0,3);
  return `<section class="hero"><div class="wrap"><p class="crumb"><a href="#/verhalen">Verhalen</a></p>${x.kop?`<p class="eyebrow">${esc(x.kop)}</p>`:''}<h1 tabindex="-1">${esc(x.titel)}</h1>${x.samenvatting?`<p class="sub">${esc(x.samenvatting)}</p>`:''}${x.concept?'<p><span class="tag k">concept</span></p>':''}</div></section>
  <div class="wrap">${hb?`<section class="sec vhoofd">${fig(hb)}</section>`:''}
   <section class="sec vh-grid"><article class="vh-tekst">${vLuister(x)}${vTekst(x.tekst,x)}${meta?`<p class="small muted">${meta}</p>`:''}${vBronnen(x.bronnen)}</article><aside>${side.join('')}</aside></section>
   ${pers.length?`<section class="sec"><h2>Mensen in dit verhaal</h2><ul class="ux-chips">${pers.map(i=>`<li>${idlink(i)}</li>`).join('')}</ul></section>`:''}
   ${ms.length>1?`<section class="sec"><h2>De wedstrijden</h2>${matchTable(ms)}</section>`:''}
   ${gallery(bs,'Beelden bij dit verhaal')}
   ${ander.length?`<section class="sec"><h2>Meer verhalen</h2><div class="ux-cards">${ander.map(verhaalKaart).join('')}</div></section>`:''}</div>`}
/* jarig (week.json → jarigen_nu: gisteren, vandaag, morgen, altijd met de datum (wens Dave, geen label dag); anders jarigen = hele week): iedereen, ook oud-spelers en overleden mensen; leeftijd uit de data alleen bij levenden; bij een overledene
   geen leeftijd (het † staat al achter de naam) (wens Dave 23-12-2026: geen "zou … jaar zijn geworden") */
const ROLW={speler:'speler',trainer:'trainer',voorzitter:'voorzitter',bestuur:'bestuurder'};
function jarigenBlok(L,kop='Jarig deze week'){if(!(L||[]).length)return '';
  return `<h2>${kop}</h2><ul class="list">${L.map(j=>`<li><span class="yr sm">${fdk(j.d)}</span><span>${idlink(j.id,j.naam)}<br><span class="muted small">${esc(ROLW[j.rol]||j.rol||'')}${j.wedstrijden?` · ${j.wedstrijden} officiële duels`:''}${j.huidige_selectie?' · huidige selectie':''}</span></span><span class="r">${j.overleden?'':`<span class="tag">${j.jaren} jaar</span>`}</span></li>`).join('')}</ul>`}

/* ---------- bijdragen: formulier naar de Worker (cloudflare/bijdragen); zonder instellingen alleen uitleg + mailadres ---------- */
const bijAan=()=>!!(BIJDRAGEN.url&&BIJDRAGEN.sitekey);
const bijMail=()=>`<a href="mailto:${BIJ_MAIL}">${BIJ_MAIL}</a>`;
function pBijdragen(){
  const uitleg=`<div class="panel"><h2>Wat we zoeken</h2><ul class="bij-lijst">
    <li>Foto's van wedstrijden, elftallen, spelers en supporters</li><li>Programmaboekjes, posters en krantenknipsels</li>
    <li>Video's en geluidsopnamen</li><li>Namen bij mensen op foto's</li><li>Correcties en aanvullingen op uitslagen, opstellingen en persoonsgegevens</li>
    <li>Verhalen en herinneringen</li></ul></div>
   <div class="panel"><h2>Wat er met je inzending gebeurt</h2><p>Alles wordt eerst bekeken en nagezocht. Niets komt zonder controle op de site. Wat we gebruiken, krijgt jouw naam als bron.</p>
    <p class="muted">Je naam en e-mailadres gebruiken we alleen om contact met je op te nemen en voor de naamsvermelding.</p></div>`;
  const veld=(id,l,inp,hint,v)=>`<div class="bij-veld"><label for="${id}">${l}${v?' <span class="verpl" aria-hidden="true">*</span>':''}${hint?` <span class="muted">${hint}</span>`:''}</label>${inp}</div>`;
  const form=bijAan()?`<form class="panel bijform" id="bijform" novalidate>
    <h2>Stuur iets in</h2>
    <p class="muted small">Velden met <span class="verpl" aria-hidden="true">*</span> zijn verplicht.</p>
    ${veld('bij-naam','Naam','<input id="bij-naam" name="naam" required maxlength="100" autocomplete="name">','',1)}
    ${veld('bij-email','E-mailadres','<input id="bij-email" name="email" type="email" required maxlength="200" autocomplete="email">','',1)}
    ${veld('bij-bericht','Bericht','<textarea id="bij-bericht" name="bericht" required maxlength="5000" rows="6"></textarea>','wat is het, en wat weet je erover?',1)}
    <div class="bij-opt">${veld('bij-wedstrijd','Wedstrijd','<input id="bij-wedstrijd" name="wedstrijd" maxlength="200" placeholder="bijv. VVV – PSV, 1959">','(optioneel)')}
    ${veld('bij-seizoen','Seizoen','<input id="bij-seizoen" name="seizoen" maxlength="50" placeholder="bijv. 1958-1959">','(optioneel)')}
    ${veld('bij-persoon','Persoon of personen','<input id="bij-persoon" name="persoon" maxlength="300">','(optioneel)')}</div>
    ${veld('bij-bestanden','Bestanden',`<input id="bij-bestanden" name="bestanden" type="file" multiple accept="${BIJ_EXT.map(e=>'.'+e).join(',')}" aria-describedby="bij-limiet">`,'(optioneel)')}
    <p class="muted" id="bij-limiet">Maximaal ${BIJ_MAX.n} bestanden, 2 GB per bestand en 5 GB samen; grote video's gaan in stukken. Toegestaan: jpg, png, webp, tif, pdf, mp4 en mov.</p>
    <div class="bij-hp" aria-hidden="true"><label for="bij-website">Website</label><input id="bij-website" name="website" tabindex="-1" autocomplete="off"></div>
    <label class="bij-vink"><input type="checkbox" name="toestemming" value="ja" required> <span>${BIJ_TOEST} <span class="verpl" aria-hidden="true">*</span></span></label>
    <div id="bij-ts"></div>
    <p class="bij-knoppen"><button type="submit" class="ux-button dark" id="bij-knop">Versturen</button> <button type="button" class="btn" id="bij-stop" hidden>Annuleren</button></p>
    <div id="bij-voortgang" hidden></div>
    <p id="bij-melding" role="status" aria-live="polite"></p>
    <p class="muted">Lukt het niet, of heb je een vraag? Mail naar ${bijMail()}.</p></form>`
   :`<div class="panel"><h2>Stuur iets in</h2><p>Mail je materiaal of informatie naar ${bijMail()}. Zet erbij wat het is, wanneer het gemaakt is en wie erop staan, als je dat weet.</p></div>`;
  const contact=`<section class="sec wrap"><div class="panel bij-contact"><h2>Contact</h2><p>Een vraag, een tip, een correctie of liever mailen? Schrijf naar ${bijMail()}.</p></div></section>`;
  return head('Contact en bijdragen','Neem contact op, of help het archief aanvullen met foto\'s, programmaboekjes, knipsels of verhalen over VVV.')+contact+`<section class="sec wrap grid2 bij">${form}<div class="stack">${uitleg}</div></section>`;
}
/* Turnstile alleen hier en alleen als de site key gevuld is */
function bijInit(){if(!bijAan()||!$('#bij-ts'))return;
  const r=()=>{const el=$('#bij-ts');if(el&&window.turnstile&&!el.childElementCount)window.turnstile.render(el,{sitekey:BIJDRAGEN.sitekey,language:'nl'})};
  if(window.turnstile)return r();window.vvvTsKlaar=r;
  if(!document.getElementById('turnstile-js')){const sc=document.createElement('script');sc.id='turnstile-js';sc.async=true;sc.defer=true;sc.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=vvvTsKlaar';document.head.appendChild(sc)}}
const GB=1024*1024*1024,MBb=1024*1024;
/* controle vooraf, in dezelfde volgorde en woorden als lib.js; geeft {fout, veld} (veld krijgt focus en aria-invalid).
   Leest .value pas bij versturen, dus ook door de browser automatisch ingevulde velden tellen mee. */
function bijControle(f){const E=k=>f.querySelector(`[name="${k}"]`);const fs=[...(E('bestanden').files||[])];const F=(fout,k)=>({fout,veld:E(k)});
  if(!E('naam').value.trim())return F('Vul je naam in.','naam');
  const em=E('email').value.trim();if(!em||!E('email').checkValidity()||!/^[^\s@<>()",;:]+@[^\s@<>()",;:]+\.[a-z]{2,}$/i.test(em))return F('Vul een geldig e-mailadres in.','email');
  if(!E('bericht').value.trim())return F('Schrijf een kort bericht: wat stuur je in?','bericht');
  if(!E('toestemming').checked)return F('Geef toestemming voor gebruik op de site, anders kunnen we de inzending niet verwerken.','toestemming');
  if(fs.length>BIJ_MAX.n)return F(`Maximaal ${BIJ_MAX.n} bestanden per inzending.`,'bestanden');
  for(const b of fs){const ext=(b.name.split('.').pop()||'').toLowerCase();if(!BIJ_EXT.includes(ext))return F(`Bestandstype niet toegestaan: ${b.name}. Toegestaan: jpg, png, webp, tif, pdf, mp4, mov.`,'bestanden');if(!(b.size>0))return F(`${b.name} is leeg.`,'bestanden');if(b.size>BIJ_MAX.per*MBb)return F(`${b.name} is groter dan 2 GB.`,'bestanden')}
  if(fs.reduce((a,b)=>a+b.size,0)>BIJ_MAX.tot*MBb)return F('De bestanden samen zijn groter dan 5 GB. Stuur ze in delen.','bestanden');
  return null}
/* uploaden in stukken (cloudflare/bijdragen/README.md): /start → per stuk PUT /deel → /klaar; annuleren → /afbreken */
let BIJ_UP=null;   // lopende upload: {id, token, stop, ac}
const bijMB=b=>(b/MBb).toLocaleString('nl-NL',{maximumFractionDigits:b<10*MBb?1:0})+' MB';
const bijAdres=pad=>BIJDRAGEN.url.replace(/\/+$/,'')+pad;
const bijFout=(t)=>{const e=new Error(t);e.bij=true;return e};
async function bijJson(pad,body,sig){const r=await fetch(bijAdres(pad),{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),signal:sig});
  let j=null;try{j=await r.json()}catch(e){}if(!j||!j.ok)throw bijFout((j&&j.fout)||'Er ging iets mis bij het versturen.');return j}
function bijVoortgang(files,klaar){const el=$('#bij-voortgang');if(!el)return;const tot=files.reduce((a,f)=>a+f.size,0),k=klaar.reduce((a,b)=>a+b,0);
  el.hidden=false;el.innerHTML=`<p class="bij-pt"><b>Totaal</b> <span>${bijMB(k)} van ${bijMB(tot)}</span></p><progress max="${tot||1}" value="${tot?k:1}" aria-label="Totaal geüpload"></progress>
   <ul class="bij-pl">${files.map((f,i)=>`<li><span class="bij-pn">${esc(f.name)}</span> <span>${bijMB(klaar[i])} van ${bijMB(f.size)}</span><progress max="${f.size||1}" value="${f.size?klaar[i]:1}" aria-label="${esc(f.name)}"></progress></li>`).join('')}</ul>`}
async function bijStuk(u,q,blob){let laatste;
  for(let p=0;p<=BIJ_MAX.pogingen;p++){if(BIJ_UP.stop)throw bijFout('geannuleerd');
    if(p)await new Promise(r=>setTimeout(r,BIJ_MAX.pauze*p));
    try{const r=await fetch(bijAdres('/deel?'+new URLSearchParams(q)),{method:'PUT',headers:{'Content-Type':'application/octet-stream'},body:blob,signal:BIJ_UP.ac.signal});
      let j=null;try{j=await r.json()}catch(e){}
      if(j&&j.ok&&j.etag)return j.etag;
      laatste=(j&&j.fout)||'Een stuk kon niet worden verstuurd.';
      if(r.status>=400&&r.status<500&&r.status!==408&&r.status!==429)throw bijFout(laatste);   // zinloos om opnieuw te proberen
    }catch(e){if(e.bij||BIJ_UP.stop)throw e;laatste='De verbinding viel weg tijdens het versturen.'}}
  throw bijFout(laatste+' Het is na '+(BIJ_MAX.pogingen+1)+' pogingen niet gelukt.')}
const bijWeg=e=>{if(BIJ_UP){e.preventDefault();e.returnValue=''}};
async function bijVerstuur(f){const knop=$('#bij-knop'),stop=$('#bij-stop'),mel=$('#bij-melding');if(BIJ_UP)return;
  const zeg=(t,ok)=>{mel.innerHTML=t;mel.className=ok?'bij-ok':'bij-fout'};
  f.querySelectorAll('[aria-invalid]').forEach(x=>x.removeAttribute('aria-invalid'));
  const c=bijControle(f);if(c){zeg(esc(c.fout));if(c.veld){c.veld.setAttribute('aria-invalid','true');const db=(c.veld.getAttribute('aria-describedby')||'').split(' ').filter(Boolean);if(!db.includes('bij-melding'))c.veld.setAttribute('aria-describedby',[...db,'bij-melding'].join(' '));c.veld.focus()}return}
  const E=k=>f.querySelector(`[name="${k}"]`);const files=[...(E('bestanden').files||[])];
  const body={};for(const k of ['naam','email','bericht','wedstrijd','seizoen','persoon','website'])body[k]=E(k)?E(k).value:'';
  body.toestemming='ja';const ts=f.querySelector('[name="cf-turnstile-response"]');body['cf-turnstile-response']=ts?ts.value:'';
  body.bestanden=files.map(x=>({naam:x.name,grootte:x.size,type:x.type||''}));
  BIJ_UP={stop:false,ac:new AbortController()};window.addEventListener('beforeunload',bijWeg);
  knop.disabled=true;knop.textContent='Bezig met versturen…';stop.hidden=false;stop.disabled=false;zeg('Bezig met versturen…',true);
  const klaar=files.map(()=>0);if(files.length)bijVoortgang(files,klaar);
  try{const st=await bijJson('/start',body,BIJ_UP.ac.signal);BIJ_UP.id=st.id;BIJ_UP.token=st.token;
    if(BIJ_UP.stop)throw bijFout('geannuleerd');
    if(!st.token){f.reset();zeg('Dank je wel! Je inzending is ontvangen.',true);return}   // honeypot: niets te doen
    const delen={},dg=st.deelgrootte;
    for(let i=0;i<files.length;i++){const u=st.uploads[i],x=files[i];delen[u.bestand]=[];
      for(let nr=1;nr<=u.delen;nr++){const blob=x.slice((nr-1)*dg,Math.min(nr*dg,x.size));
        const etag=await bijStuk(u,{id:st.id,bestand:u.bestand,uploadId:u.uploadId,nr,token:st.token},blob);
        delen[u.bestand].push({nr,etag});klaar[i]+=blob.size;bijVoortgang(files,klaar)}}
    stop.hidden=true;const k=await bijJson('/klaar',{id:st.id,token:st.token,delen},BIJ_UP.ac.signal);
    f.reset();zeg(`Dank je wel! Je inzending is ontvangen (nummer ${esc(k.id||st.id)}). We bekijken alles eerst; wat we gebruiken, komt met jouw naam op de site.`,true)}
  catch(e){const b=BIJ_UP;
    if(b.stop){zeg('Het versturen is geannuleerd. Er is niets bewaard.',true)}
    else zeg(esc(e.bij?e.message:'Het versturen is niet gelukt.')+` Probeer het opnieuw of mail naar ${bijMail()}.`);
    if(b.token&&!b.afgebroken){b.afgebroken=true;bijJson('/afbreken',{id:b.id,token:b.token}).catch(()=>{})}}
  finally{BIJ_UP=null;window.removeEventListener('beforeunload',bijWeg);
    const k2=$('#bij-knop'),s2=$('#bij-stop');if(k2){k2.disabled=false;k2.textContent='Versturen'}if(s2)s2.hidden=true;
    if(window.turnstile){try{window.turnstile.reset($('#bij-ts'))}catch(e){}}}}
function bijAnnuleer(){const b=BIJ_UP;if(!b||b.stop)return;b.stop=true;b.ac.abort();const s=$('#bij-stop');if(s)s.disabled=true;
  if(b.token&&!b.afgebroken){b.afgebroken=true;bijJson('/afbreken',{id:b.id,token:b.token}).catch(()=>{})}}

/* ---------- router ---------- */
const NAVOF={'':'home',seizoenen:'seizoenen',seizoen:'seizoenen',wedstrijden:'wedstrijden',wedstrijd:'wedstrijden',personen:'personen',speler:'personen',tegenstanders:'tegenstanders',club:'tegenstanders',records:'records',palmares:'palmares',beeldbank:'beeldbank',vvv:'vvv',stadion:'vvv',zoeken:'home',verhalen:'verhalen',verhaal:'verhalen',bijdragen:'contact',contact:'contact'};
function route(){
  const raw=location.hash||'#/';
  if(BIJ_UP&&!/^#\/(bijdragen|contact)/.test(raw)){if(!confirm('Je upload loopt nog. Als je deze pagina verlaat, wordt de upload afgebroken. Toch verlaten?')){history.replaceState(null,'','#/bijdragen');return}bijAnnuleer()}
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
    case 'zoeken':html=pZoeken(a);break;
    case 'verhalen':html=pVerhalen();break;
    case 'verhaal':html=pVerhaal(a);break;
    case 'bijdragen':case 'contact':html=pBijdragen();break;
    case 'vvv':html=pOver(a);break;
    case 'tijdlijn':html=pOver('tijdlijn');break;
    case 'stadions':html=pOver('stadions');break;
    case 'stadion':html=pStadion(a);break;
    default:html=notFound();
  }
  const main=$('#main');main.querySelectorAll('audio,video').forEach(m=>{if(!m.paused)m.pause()});main.innerHTML=fixLinks(html);LOGOSEASON='';
  for(const f of main.querySelectorAll('form.filters[id]'))runFilter(f.id);
  if(v==='bijdragen'||v==='contact')bijInit();
  const nv=NAVOF[v||'']||'';document.querySelectorAll('[data-nav]').forEach(x=>{if(x.dataset.nav===nv||(nv==='palmares'&&x.dataset.nav==='records'&&x.closest('.mainnav')))x.setAttribute('aria-current','page');else x.removeAttribute('aria-current')});
  const h1=main.querySelector('h1');document.title=(h1&&v?h1.textContent.replace(/\s+/g,' ').trim()+' · ':'')+'Historie VVV-Venlo';
  closeMore();window.scrollTo(0,0);if(h1&&ROUTED){h1.setAttribute('tabindex','-1');h1.focus({preventScroll:true})}ROUTED=true;
}
let ROUTED=false;
function closeMore(){const m=$('#moremenu');if(m){m.hidden=true;$('#morebtn').setAttribute('aria-expanded','false')}}

/* ---------- interactie ---------- */
document.addEventListener('input',e=>{const t=e.target;if(t.getAttribute&&t.getAttribute('aria-invalid')&&t.closest('#bijform'))t.removeAttribute('aria-invalid');if(t.dataset&&t.dataset.f){const id=t.dataset.f;FS[id][t.dataset.k]=t.value;FS[id]._lim=(REG[id].lim||300);runFilter(id)}});
document.addEventListener('change',e=>{const t=e.target;if(t.tagName==='SELECT'&&t.dataset.f){const id=t.dataset.f;FS[id][t.dataset.k]=t.value;runFilter(id)}});
document.addEventListener('click',e=>{
  {const vr=e.target.closest('[data-verras]');if(vr){const L=M.filter(m=>m.cnt||m.am);const m=L[Math.floor(Math.random()*L.length)];if(m)location.hash=U.match(m);return}}
  const t=e.target;
  const more=t.closest('[data-more]');if(more){FS[more.dataset.more]._lim=1e9;runFilter(more.dataset.more);return}
  const ss=t.closest('[data-ssort]');if(ss){const k=ss.dataset.ssort;SPS.d=SPS.k===k?-SPS.d:(k==='n'?1:-1);SPS.k=k;$('#spl').innerHTML=spTable();const nb=document.querySelector(`[data-ssort="${k}"]`);if(nb)nb.focus();return}
  const gs=t.closest('[data-gsort]');if(gs){sKlik(gs);return}
  const so=t.closest('[data-sort]');if(so){const k=so.dataset.sort;PS.d=PS.k===k?-PS.d:(k==='n'||k==='first'?1:-1);PS.k=k;runFilter('pf');const nb=document.querySelector(`[data-sort="${k}"]`);if(nb)nb.focus();return}
  const tl=t.closest('[data-tl]');if(tl){const v=tl.dataset.tl;document.querySelectorAll('[data-tl]').forEach(b=>{const on=b===tl;b.classList.toggle('on',on);b.setAttribute('aria-pressed',String(on))});document.querySelectorAll('#tl li').forEach(li=>li.hidden=!!v&&li.dataset.soort!==v);return}
  if(t.closest('#bij-stop')){bijAnnuleer();return}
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


document.addEventListener('submit',e=>{if(e.target.id==='bijform'){e.preventDefault();bijVerstuur(e.target);return}});
document.addEventListener('submit',e=>{const f=e.target.closest('[data-zoek]');if(!f)return;e.preventDefault();const q=(f.querySelector('input').value||'').trim();if(q)location.hash='#/zoeken/'+encodeURIComponent(q)});

/* ---------- laden ---------- */
(async()=>{
  try{
    let v='';try{v=(await (await fetch('version.json',{cache:'no-store'})).json()).v||''}catch(e){}
    const q=v?'?v='+v:'';const opt=u=>fetch(u).then(r=>r.ok?r.json():null).catch(()=>null);
    const [d,bb,cl,st,wk,vh]=await Promise.all([fetch('data.json'+q).then(r=>r.json()),opt('beelden.json'+q),opt('clublogos.json'+q),opt('stats.json'+q),opt('week.json'+q),opt('verhalen/verhalen.json?t='+Date.now())]);
    STATS=st||{};WEEK=wk||null;VERH=(vh&&vh.verhalen)||[];
    if(cl)CLOGO=cl;
    if(bb){BB=bb;for(const b of BB.beelden)BMAP[b.id]=b}
    unpack(d);prep(d);buildIds();
    const g=$('#gen');if(g&&d.generated)g.textContent='Gegevens bijgewerkt tot en met '+fds(d.generated)+(STATS.generated?'; statistieken van '+fds(String(STATS.generated).slice(0,10)):'')+'.';
    route();
  }catch(err){console.error(err);$('#main').innerHTML='<div class="wrap loading">De gegevens konden niet worden geladen. Probeer het later opnieuw.</div>'}
})();

/* voetnoot in een verhaal: bronnenlijst openen en naar de bron springen */
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-vb]');if(!b)return;const li=document.getElementById('vb-'+b.dataset.vb);if(!li)return;
  const d=li.closest('details');if(d)d.open=true;if(li.scrollIntoView)li.scrollIntoView({behavior:'smooth',block:'center'});li.classList.add('vb-hl');setTimeout(()=>li.classList.remove('vb-hl'),1600)});
