const {JSDOM}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync('site/index.html','utf8');const d=JSON.parse(fs.readFileSync('site/data.json','utf8'));const pre=JSON.parse(fs.readFileSync('/tmp/precompact.json','utf8'));
const w=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/#x'}).window;w.scrollTo=()=>{};w.fetch=()=>new Promise(()=>{});
let sc=html.match(/<script>([\s\S]*?)<\/script>\s*<\/body>/)[1];sc=sc.replace(/}\s*$/,'window.__U=unpack;}');w.eval(sc);
w.__U(d);const SJ=o=>JSON.stringify(o,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.fromEntries(Object.keys(v).sort().map(x=>[x,v[x]])):v);
let bad=0;pre.forEach((m,i)=>{const a=SJ(m),b=SJ(d.matches[i]);if(a!==b){if(bad<3)console.log(a.slice(0,300),'\n',b.slice(0,300));bad++}});console.log('afwijkend',bad,'van',pre.length);process.exit(0)
