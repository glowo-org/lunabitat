// signs in as the dev test account and drives a headless Chrome: node --env-file=web/.env cdp.mjs steps.mjs
import { spawn, execFileSync } from 'node:child_process';
import { writeFileSync, mkdtempSync, rmSync } from 'node:fs';
const base = process.env.BASE ?? 'http://localhost:5173';
const bin = ['google-chrome','google-chrome-stable','chromium','chromium-browser','brave-browser'].find((b)=>{try{execFileSync('which',[b],{stdio:'ignore'});return true}catch{return false}});
const port = 9333 + Math.floor(Math.random()*500);
const dir = mkdtempSync((process.env.S ?? (await import('node:os')).tmpdir()) + '/chrome-');
const chrome = spawn(bin, ['--headless=new','--disable-gpu',`--remote-debugging-port=${port}`,`--user-data-dir=${dir}`,'--window-size=1536,824','about:blank'],{stdio:'ignore'});
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
let ws;
try {
  let t; for (let i=0;i<50&&!t;i++){ await sleep(200); t = await fetch(`http://127.0.0.1:${port}/json`).then(r=>r.json()).then(l=>l.find(x=>x.type==='page')).catch(()=>null); }
  ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0; const wait=new Map(); const logs=[];
  ws.onmessage=(m)=>{const d=JSON.parse(m.data); if(d.id){wait.get(d.id)?.(d);wait.delete(d.id)} else if(d.method==='Runtime.exceptionThrown') logs.push('EXC '+(d.params.exceptionDetails.exception?.description??d.params.exceptionDetails.text)); else if(d.method==='Runtime.consoleAPICalled'&&['error','warning'].includes(d.params.type)) logs.push(d.params.type+' '+d.params.args.map(a=>a.value??a.description).join(' '));};
  const send=(method,params={})=>new Promise(r=>{const n=++id;wait.set(n,r);ws.send(JSON.stringify({id:n,method,params}))});
  await send('Runtime.enable'); await send('Page.enable'); await send('Network.enable');
  if (!process.env.ANON) {
    const res = await fetch(base+'/login',{method:'POST',redirect:'manual',headers:{origin:base,'content-type':'application/x-www-form-urlencoded',accept:'text/html'},body:new URLSearchParams({username:process.env.DEV_TEST_USER,password:process.env.DEV_TEST_PASSWORD})});
    const c = res.headers.getSetCookie().map(c=>c.split(';')[0]).find(c=>c.startsWith('session='));
    if(!c) throw new Error('no session: '+res.status);
    await send('Network.setCookie',{name:'session',value:c.slice(8),url:base});
  }
  const api = {
    base, send, sleep, logs,
    cookie:(name,value)=>send('Network.setCookie',{name,value,url:base}),
    async go(p){ await send('Page.navigate',{url:base+p}); for(let i=0;i<150;i++){await sleep(200); if(await api.js("document.readyState==='complete' && !!document.querySelector('main')")) break;} await sleep(900); },
    async js(e){ const r=await send('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true}); if(r.result.exceptionDetails) throw new Error(e+' → '+(r.result.exceptionDetails.exception?.description)); return r.result.result.value; },
    async size(w,h){ await send('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:false}); await sleep(200); },
    async shot(f){ const r=await send('Page.captureScreenshot',{format:'png'}); writeFileSync(f,Buffer.from(r.result.data,'base64')); console.log(f); },
    async click(sel){ const ok=await api.js(`(()=>{const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return false; e.scrollIntoView({block:'nearest'}); e.click(); return true})()`); if(!ok) throw new Error('nothing at '+sel); await sleep(700); }
  };
  await (await import((await import('node:url')).pathToFileURL((await import('node:path')).resolve(process.argv[2])).href)).default(api);
  if (logs.length) console.log('CONSOLE\n'+[...new Set(logs)].join('\n').slice(0,3000));
} finally { if (ws) { ws.send(JSON.stringify({id:1e6,method:'Browser.close'})); await sleep(500); ws.close(); } chrome.kill(); rmSync(dir,{recursive:true,force:true}); }
