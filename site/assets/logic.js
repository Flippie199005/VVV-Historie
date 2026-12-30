/* logic.js — basis van de historiesite in site/: opmaak en het klaarzetten van data.json.
 * GEEN TELLINGEN (besluit Dave 10-12-2026, docs/AFSPRAKEN.md). Aantallen duels, W-G-V, doelpunten, minuten,
 * kaarten, gemiddelden, ranglijsten, records, reeksen, leeftijden, jubilea, mijlpalen en weetjes komen
 * kant-en-klaar uit site/stats.json en site/week.json (pipeline/build_stats.py en build_week.py, chat C).
 * De frontend toont, filtert, sorteert en zoekt alleen. Het enige wat hij zelf telt, is het aantal rijen
 * van een lijst die de bezoeker zelf gefilterd heeft.
 */
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* datums en getallen in de gekozen taal (TAAL uit i18n.js). Nederlands: eigen vaste notatie (za 7 aug 1976, 1.234);
 * Duits en Engels via Intl (Sa., 7. Aug. 1976 / Sat, Aug 7, 1976; 1.234 / 1,234) */
const LOC={nl:'nl-NL',de:'de-DE',en:'en-US'}[TAAL]||'nl-NL';
const MON=TAAL==='nl'?['jan','feb','mrt','apr','mei','jun','jul','aug','sep','okt','nov','dec']:[...Array(12)].map((_,i)=>new Date(2000,i,1).toLocaleDateString(LOC,{month:'short'}));
const DAY=TAAL==='nl'?['zo','ma','di','wo','do','vr','za']:[...Array(7)].map((_,i)=>new Date(2000,0,2+i).toLocaleDateString(LOC,{weekday:'short'}));
const pd=s=>{const [y,m,d]=String(s).split('-').map(Number);return new Date(y,(m||1)-1,d||1)};
const fdI=(s,o)=>pd(s).toLocaleDateString(LOC,o);
const fd=s=>{if(TAAL!=='nl')return fdI(s,{weekday:'short',day:'numeric',month:'short',year:'numeric'});const d=pd(s);return `${DAY[d.getDay()]} ${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`};
const fds=s=>{if(!s||s==='?')return $t('datum onbekend');if(TAAL!=='nl')return fdI(s,{day:'numeric',month:'short',year:'numeric'});const d=pd(s);return `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`};
/* onvolledige sterfdatum dj ("JJJJ" of "JJJJ-MM"): mei 1976 / Mai 1976 / May 1976, of alleen het jaar */
const MONL=TAAL==='nl'?['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december']:[...Array(12)].map((_,i)=>new Date(2000,i,1).toLocaleDateString(LOC,{month:'long'}));
const fdj=s=>{const [y,m]=String(s||'').split('-');return m?MONL[Number(m)-1]+' '+y:String(y)};
const fdk=s=>{if(TAAL!=='nl')return fdI(s,{day:'numeric',month:'short'});const d=pd(s);return `${d.getDate()} ${MON[d.getMonth()]}`};
/* maand en jaar (aug 1976 / Aug. 1976 / Aug 1976) */
const fmj=(y,m)=>TAAL==='nl'?MON[m-1]+' '+y:new Date(+y,m-1,1).toLocaleDateString(LOC,{month:'short',year:'numeric'});
const nf=n=>n==null?'':Number(n).toLocaleString(LOC);
/* kommagetal uit de data (winstpercentage, gemiddelde): 61,5 / 61.5 */
const kf=x=>TAAL==='en'?String(x):String(x).replace('.',',');
const NRM=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
/* alleen voor zoeken (niet voor sorteren of sleutels): ij en y gelijk (ÿ wordt door NRM al y), zodat Bakhuys ook Bakhuijs vindt en omgekeerd */
const ZNRM=s=>NRM(s).replace(/ij/g,'y');const zHas=(tekst,q)=>{const z=ZNRM(q);return z.length>0&&ZNRM(tekst).includes(z)};
function seasonOf(d){const y=+d.slice(0,4),m=+d.slice(5,7);return m>=7?y+'-'+(y+1):(y-1)+'-'+y}
/* seizoenen als periode tonen (1972–1978, 1985–1987): opmaak van een lijst, geen telling */
/* seizoenen zonder competitie die een periode niet onderbreken (beginjaar). 1944-1945: oorlogswinter, geen competitie; wie ervoor en
   erna speelde, bleef waarschijnlijk bij de club (besluit Dave 29-12-2026). Alleen de weergave van periodes: het seizoen komt er niet
   bij in lijsten, aantallen of selecties. Alleen als dit het ENIGE ontbrekende seizoen is; elk ander gat blijft een gat. */
const BRUG_SEIZOENEN=new Set([1944]);
/* sluit een periode die eindigt in beginjaar `tot` aan op een seizoen dat begint in `y`? (tot = beginjaar van het eerste seizoen ná de periode) */
const sluitAan=(tot,y)=>y===tot||(y===tot+1&&BRUG_SEIZOENEN.has(tot));
function rng(ss){const ys=[...new Set((ss||[]).map(s=>+String(s).slice(0,4)))].sort((a,b)=>a-b);const out=[];for(const y of ys){const l=out[out.length-1];if(l&&sluitAan(l[1],y))l[1]=y+1;else out.push([y,y+1])}return out.map(([a,b])=>a+'–'+b).join(', ')}
/* officiële wedstrijdtypes (telregels: C, B, P; de Intertoto 1961/1978 is een zomertoernooi, c V, besluit Dave 28-12-2026); amateurduels (tp A) tellen apart */
const OFF=new Set(['C','B','P','R']); /* R = regionale beker (bijv. Limburgse beker 1916): officieel, geen KNVB-beker */
let D,M,P,ST=[],SP={},STATS=null,WEEK=null;
/* formaatversies van data.json die deze frontend kent (3 = 2 zonder matches[].raw, 24-12-2026; 4 = zonder type E, Intertoto als oefenduel, 28-12-2026); een onbekende versie is nieuwer dan
   deze frontend: dan geen half werkende pagina maar een melding (app.js, laden) */
const DATA_FMT=[2,3,4];
function unpack(d){
  if(d.fmt===1)return;   // al uitgepakt
  if(!DATA_FMT.includes(d.fmt)){const e=new Error('data.json fmt '+d.fmt+' onbekend');e.fmt=d.fmt;throw e}const K=['VVV-Venlo','VVV','FC VVV'];
  d.matches.forEach(m=>{if(!m.s)m.s=seasonOf(m.d);if(!m.n){const k=K[m.k||0];m.n=m.h?k+' - '+m.o:m.o+' - '+k}delete m.k;
    if(m.lu)for(const l of m.lu){while(l.length<5)l.push(0);if(l.length<6)l.push('')}
    if(m.ev)for(const e of m.ev)if(e.p==null&&e.i!=null)e.p=d.players[e.i].n});
  d.fmt=1;
}
/* klaarzetten: per wedstrijd alleen kenmerken van die ene wedstrijd (soort, resultaat), geen totalen */
function prep(d){
  D=d;M=d.matches;P=d.players.map((p,i)=>({...p,i}));
  M.forEach((m,i)=>{m.id=i;m.am=m.tp==='A';m.cnt=!m.am&&OFF.has(m.c);m.fr=m.c==='V';
    m.res=m.gf==null||m.gestaakt||m.geschrapt?'':m.gf>m.ga?'W':m.gf<m.ga?'V':'G';m.y=+m.d.slice(0,4);m.md=m.d.slice(5);
    m.opp=m.n.split(' - ')[m.h?1:0]});
  ST=(d.staff||[]).map((x,i)=>({...x,i}));SP={};for(const x of ST)(SP[x.n]=SP[x.n]||[]).push(x);
}
/* gestaakt duel (besluit Dave 22-12-2026): de soort uit c_orig met het oormerk "gestaakt"; c blijft X en telt nergens mee.
 * geschrapt duel (besluit Dave 24-12-2026): uitgespeeld, uitslag achteraf geschrapt; zelfde opbouw met "geschrapt", zonder uitslagbolletje (m.res leeg) */
const tname=m=>($tv(D.types[(m.gestaakt||m.geschrapt)&&m.c_orig?m.c_orig:m.c])||'')+(m.rd?' · '+m.rd:'')+(m.gestaakt?$t(' · gestaakt'):'')+(m.geschrapt?$t(' · geschrapt'):'');
const sc=m=>`${m.h?m.gf:m.ga}-${m.h?m.ga:m.gf}`;
/* wisselcode lu[5] lezen voor de weergave ("in 67'", "eruit 80'") */
function wissel(l){const t=String((l&&l[5])||'');const a=t.match(/I\s*\*?(\d+(?:\+\d+)?)/),b=t.match(/U\s*\*?(\d+(?:\+\d+)?)/);return {in:a?a[1]:null,uit:b?b[1]:null,inZ:/I/.test(t),uitZ:/U/.test(t)}}
function rol(l){if(!l)return '';const w=wissel(l);const x=l[1]?$t('Basis'):(w.in?$t('Ingevallen {0}',[w.in+"'"]):$t('Ingevallen'));return x+(w.uit?$t(', eruit {0}',[w.uit+"'"]):(w.uitZ?$t(', gewisseld'):''))+((l[4]>0||l[3]>=2)?$t(', rood'):'')}
/* aantallen in de keuzelijsten van een filter: rijen van de door de bezoeker gefilterde lijst */
function facetFill(id,base,pass,key,opts,cur){const el=document.getElementById(id);if(!el)return;const sub=base.filter(x=>pass(x,key));
  el.innerHTML=opts.map(([v,l,t])=>{const n=v===''?sub.length:sub.filter(t).length;if(!n&&v!==cur&&v!=='')return '';return `<option value="${esc(v)}"${v===cur?' selected':''}>${esc(l)} (${n})</option>`}).join('');}
function CURS(){return Object.keys(D.tables||{}).sort().pop()}
function bmatch(p,q){if(!p.b||!/\d/.test(q))return false;const [y,mm,dd]=p.b.split('-');const m=+mm,d=+dd;
  const f=[p.b,`${d}-${m}-${y}`,`${dd}-${mm}-${y}`,`${d}-${m}`,`${dd}-${mm}`,y,fds(p.b).toLowerCase()];
  return f.some(x=>x===q||x.startsWith(q+'-')||x.startsWith(q+' '))}
const TV=new Set(['van','de','der','den','ten','ter','te','het','in','\'t','op','von','el','la','le','da','dos','di','du','vd']);
const cmeta=o=>(D.clubs||{})[o]||['','?'];
const LVS=['Eredivisie','Eerste Divisie','Tweede Divisie'];const lslug=s=>NRM(s);
