const {JSDOM}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync('site/index.html','utf8');const data=fs.readFileSync('site/data.json','utf8');
const dom=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/'+(process.argv[2]||'#home')});
const w=dom.window;w.scrollTo=()=>{};w.fetch=()=>Promise.resolve({json:()=>Promise.resolve(JSON.parse(data))});
w.eval(html.match(/<script>([\s\S]*?)<\/script>\s*<\/body>/)[1]);
setTimeout(()=>{const a=w.document.querySelector('#app');console.log(a.innerText||a.textContent.replace(/\s{2,}/g,'\n'))},400);
