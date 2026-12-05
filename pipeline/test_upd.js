const {JSDOM}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync('site/index.html','utf8');const full=JSON.parse(fs.readFileSync('site/data.json','utf8'));
const base=JSON.parse(JSON.stringify(full));base.matches=base.matches.filter(m=>m.d<'2026-11-14');
const upd=JSON.parse(fs.readFileSync('test/upd_sample.json','utf8'));upd.since='2026-11-10';
upd.fxOverride=[{from:'2026-11-27',d:'2026-12-08',t:'18:45',h:1,o:'RKC Waalwijk',c:'C',note:'inhaalduel, oorspronkelijk 27 nov'}];
const dom=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/#home'});const w=dom.window;w.scrollTo=()=>{};
w.fetch=(u)=>Promise.resolve({ok:true,text:()=>Promise.resolve(JSON.stringify(base)),json:()=>Promise.resolve(/version/.test(u)?{v:'x'}:JSON.parse(JSON.stringify(/updates/.test(u)?upd:base)))});
{let sc=html.match(/<script>([\s\S]*?)<\/script>\s*<\/body>/)[1];sc=sc.replace(/}\s*$/,'window.__D=()=>D;window.__U=unpack;}');w.eval(sc);}
const SJ=o=>JSON.stringify(o,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.fromEntries(Object.keys(v).sort().map(x=>[x,v[x]])):v);
setTimeout(()=>{const D=w.__D();w.__U(full);console.log('fmt',full.fmt,full.matches[3824].s,full.matches[3824].n);
 const strip=m=>{const {src,id,upd,cnt,fr,res,y,md,opp,len,...r}=m;r.lu=(m.lu||[]).map(l=>[D.players[l[0]].n,...l.slice(1,6)]);r.ev=(m.ev||[]).map(e=>({...e,i:e.i!=null?D.players[e.i].n:undefined}));return SJ(r)};
 const fullP=full.players;const strip2=m=>{const {src,id,...r}=m;r.lu=m.lu.map(l=>[fullP[l[0]].n,...l.slice(1,6)]);r.ev=m.ev.map(e=>({...e,i:e.i!=null?fullP[e.i].n:undefined}));return SJ(r)};
 for(const d of ['2026-11-14','2026-11-20']){const a=strip(D.matches.find(m=>m.d===d)),b=strip2(full.matches.find(m=>m.d===d));console.log(d,a===b?'IDENTIEK':'VERSCHIL\n'+a+'\n'+b)}
 console.log('spelers',full.players.length,D.players.length,'fixtures',D.fixtures.length,JSON.stringify(D.fixtures.slice(0,3)));
 console.log('tabel',JSON.stringify(D.tables['2026-2027'].rows.slice(0,4)));
 console.log('RKC 27-11 in matches?',D.matches.some(m=>m.d==='2026-11-27'));
},800);
w.addEventListener('error',e=>console.log('WINERR',e.message));
