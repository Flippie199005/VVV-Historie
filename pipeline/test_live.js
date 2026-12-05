const {JSDOM}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync('site/index.html','utf8');const data=fs.readFileSync('site/data.json','utf8');const upd=fs.readFileSync('site/updates.json','utf8');
const w=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/#home'}).window;w.scrollTo=()=>{};
w.fetch=u=>Promise.resolve({ok:true,text:()=>Promise.resolve(data),json:()=>Promise.resolve(/version/.test(u)?{v:'x'}:JSON.parse(/updates/.test(u)?upd:data))});
let sc=html.match(/<script>([\s\S]*?)<\/script>\s*<\/body>/)[1];sc=sc.replace(/}\s*$/,'window.__D=()=>D;}');w.eval(sc);
setTimeout(()=>{const D=w.__D();console.log(D.fixtures.map(f=>f.d+' '+f.n+(f.t?' '+f.t:'')+(f.note?' ('+f.note+')':'')).join('\n'));console.log(D.tables['2026-2027'].rows.map(r=>r[1]).join(', '));console.log('home:',w.document.querySelector('#app').textContent.replace(/\s+/g,' ').slice(0,400));console.log(w.document.getElementById('updline').textContent)},800);
