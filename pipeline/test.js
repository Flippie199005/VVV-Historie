const {JSDOM}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync('site/index.html','utf8');const data=fs.readFileSync('site/data.json','utf8');
const dom=new JSDOM(html,{runScripts:'outside-only',url:'https://x.test/#home'});
const w=dom.window;w.scrollTo=()=>{};w.fetch=(u)=>/updates/.test(u)?Promise.resolve({ok:false}):/version/.test(u)?Promise.resolve({ok:true,json:()=>Promise.resolve({v:'t1'})}):Promise.resolve({ok:true,text:()=>Promise.resolve(data),json:()=>Promise.resolve(JSON.parse(data))});
const script=html.match(/<script>([\s\S]*?)<\/script>\s*<\/body>/)[1];
w.eval(script);
setTimeout(()=>{
 const views=['#home','#selectie','#selectie-1990','#seizoen-2025','#speler-658','#speler-627','#wedstrijden','#seizoenen','#spelers','#tegenstanders','#records','#wedstrijd-2700','#wedstrijd-5','#seizoen-1958','#seizoen-2026','#speler-0','#club-0','#wedstrijd-2804','#records-eredivisie','#records-eerstedivisie','#vergelijk','#seizoen-1990','#seizoen-2026','#tegenstanders','#club-5','#wedstrijd-3824','#wedstrijd-3000','#vergelijk-p_0_12','#vergelijk-s_1958_2025'];
 for(const v of views){try{w.location.hash=v;w.eval('');const ev=new w.HashChangeEvent('hashchange');w.dispatchEvent(ev);const t=w.document.querySelector('#app').textContent.replace(/\s+/g,' ');console.log(v,'OK',t.length,'|',t.slice(0,260))}catch(e){console.log(v,'ERR',e.message)}}
},500);
w.addEventListener('error',e=>console.log('WINERR',e.message));
