/* i18n.js — talen van de site (besluit Dave 23-12-2026): Nederlands, Duits en Engels.
 * $t('Nederlandse tekst',[waarden]) geeft de tekst in de gekozen taal; de Nederlandse tekst is zelf de sleutel.
 * {0}, {1}, … in de tekst worden vervangen door de waarden (in die volgorde, ook HTML zoals links).
 * Vertalingen staan in assets/i18n/de.js en assets/i18n/en.js (window.I18N.de / .en); Nederlands heeft geen bestand nodig.
 * Alleen vaste siteteksten gaan door $t(); teksten uit de data (notities, verhalen, bijschriften, namen) niet.
 */
const TALEN=['nl','de','en'];
/* gekozen taal: localStorage 'vvv-taal' (de taalkeuze op de site); anders de browsertaal als die Duits of Engels is; anders Nederlands */
const TAAL=(()=>{try{const s=localStorage.getItem('vvv-taal');if(TALEN.includes(s))return s}catch(e){}
  const n=String((typeof navigator!=='undefined'&&(navigator.languages&&navigator.languages[0]||navigator.language))||'').slice(0,2).toLowerCase();return n==='de'||n==='en'?n:'nl'})();
const T_MIST=new Set();
const tDict=()=>(typeof window!=='undefined'&&window.I18N&&window.I18N[TAAL])||null;
function $t(s,a){let r=s;if(TAAL!=='nl'){const D=tDict(),v=D&&D[s];if(v!=null)r=v;else T_MIST.add(s)}
  return a?r.replace(/\{(\d+)\}/g,(m,i)=>String(a[+i])):r}
/* $tv: voor vaste labels die uit de data komen (wedstrijdsoorten, functies, prijzen): vertaling als die bestaat, anders de tekst zelf */
/* staat een label alleen met een kleine (of grote) beginletter in het woordenboek, dan die vertaling met de hoofdletter van het label */
function $tv(s){if(TAAL==='nl'||s==null)return s;const D=tDict();if(!D)return s;let v=D[s];if(v!=null)return v;s=String(s);if(!s)return s;
  const lo=s[0].toLowerCase()+s.slice(1),up=s[0].toUpperCase()+s.slice(1),alt=s===lo?up:lo;v=D[alt];
  if(v==null||!v)return s;return s===up?v[0].toUpperCase()+v.slice(1):v[0].toLowerCase()===v[0]||TAAL==='de'?v:v[0].toLowerCase()+v.slice(1)}
/* $tStatisch: vaste teksten in index.html (menu, voettekst, knoppen) vertalen; elk tekstdeel en de attributen
 * aria-label, title, alt en placeholder zijn een eigen sleutel. In het Nederlands verandert er niets. */
function $tStatisch(root){if(TAAL==='nl'||!root)return;
  const w=document.createTreeWalker(root.body||root,NodeFilter.SHOW_TEXT);const ns=[];while(w.nextNode())ns.push(w.currentNode);
  for(const n of ns){const p=n.parentNode;if(p&&(/^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.nodeName)||p.closest('[translate=no]')))continue;const s=n.nodeValue,k=s.trim();if(!/[A-Za-zÀ-ÿ]{2}/.test(k)||/@|^VVV-Venlo$/.test(k))continue;
    n.nodeValue=s.replace(k,$t(k))}
  for(const el of (root.body||root).querySelectorAll('[aria-label],[title],[alt],[placeholder]'))if(!el.closest('[translate=no]'))for(const a of ['aria-label','title','alt','placeholder']){const v=el.getAttribute(a);if(v&&/[A-Za-zÀ-ÿ]{2}/.test(v))el.setAttribute(a,$t(v))}
  if(root.title)root.title=$t(root.title);const md=root.querySelector&&root.querySelector('meta[name=description]');if(md)md.content=$t(md.content);
  if(root.documentElement)root.documentElement.lang=TAAL}
/* taal kiezen: bewaren en de pagina opnieuw laden (zelfde adres, de taal staat niet in de route) */
function $taalKies(t){if(!TALEN.includes(t)||t===TAAL)return;try{localStorage.setItem('vvv-taal',t)}catch(e){}location.reload()}
function $taalInit(){const s=document.getElementById('taalkeuze');if(s){s.value=TAAL;s.addEventListener('change',()=>$taalKies(s.value))}
  for(const b of document.querySelectorAll('[data-taal]')){b.setAttribute('aria-pressed',String(b.dataset.taal===TAAL));b.addEventListener('click',()=>$taalKies(b.dataset.taal))}}
