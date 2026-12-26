// Films real pages frame by frame with a controlled clock: smooth 30 fps, no dropped frames.
// Usage: node rec.mjs [scene ...]   Clips are described in clips.mjs.
import {chromium} from 'playwright';import fs from 'fs';
import {CHROME} from './chrome.mjs';
const T=JSON.parse(fs.readFileSync('timed.json'));const st={};for(const s of T)st[s.scene]??=s.start;
const names=Object.keys(st);const dur=n=>{const i=names.indexOf(n);return (i+1<names.length?st[names[i+1]]:JSON.parse(fs.readFileSync('project.json')).target)-st[n]+.45};
const b=await chromium.launch({executablePath:CHROME,args:['--disable-lcd-text']});
const C=(await import(process.cwd()+'/clips.mjs')).default;
async function rec(n){
 const c=C[n];const [w,h,s]=c.vp||[390,640,2];const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});p.on('pageerror',e=>console.log(n,'ERR',e.message));
 await p.clock.install({time:new Date(c.time||Date.now())});
 await p.addInitScript(()=>{let x=11;Math.random=()=>{x=(x*16807)%2147483647;return x/2147483647}});
 await p.goto(c.url);
 await p.addStyleTag({content:'::-webkit-scrollbar{display:none}.tap{position:fixed;z-index:999;width:56px;height:56px;margin:-28px;border-radius:50%;background:rgba(6,29,37,.35);border:4px solid #fff;pointer-events:none;box-shadow:0 0 0 2px rgba(6,29,37,.5)}'});
 const ev=(f,x)=>p.evaluate(f,x);let now=0;const jobs=[];
 const sync=ms=>ev(ms=>{window.__n=(window.__n||0)+ms;const N=window.__n;for(const a of document.getAnimations()){a.__s??=N-ms;try{a.pause();const e=a.effect.getComputedTiming().endTime;const t=N-a.__s;if(t>=e)a.finish();else a.currentTime=t}catch{}}
   for(const e of document.querySelectorAll('.tap')){e.__s??=N;const t=(N-e.__s)/480;if(t>=1)e.remove();else{e.style.transform=`scale(${t<.25?1.5-t*2.4:.9+t*.8})`;e.style.opacity=t<.5?1:2-2*t}}},ms);
 const a={p,ev,css:x=>p.addStyleTag({content:x}),run:async ms=>{for(let i=0;i<ms;i+=33.34){await p.clock.runFor(33);await sync(33.34)}await new Promise(r=>setTimeout(r,60))},sleep:ms=>new Promise(r=>setTimeout(r,ms)),
  top:(q,o=0)=>ev(([q,o])=>{const e=document.querySelector(q);window.scrollTo(0,e.getBoundingClientRect().top+scrollY+o)},[q,o]),
  set:(q,v)=>ev(([q,v])=>{const e=document.querySelector(q);const P=e.tagName==='TEXTAREA'?HTMLTextAreaElement:e.tagName==='SELECT'?HTMLSelectElement:HTMLInputElement;Object.getOwnPropertyDescriptor(P.prototype,'value').set.call(e,v);e.dispatchEvent(new Event(e.tagName==='SELECT'?'change':'input',{bubbles:true}))},[q,v]),
  dot:l=>l.evaluate(e=>{const r=e.getBoundingClientRect();const d=document.createElement('div');d.className='tap';d.style.left=r.x+Math.min(r.width/2,170)+'px';d.style.top=r.y+r.height/2+'px';document.body.append(d)}),
  tap:async q=>{const l=p.locator(q).first();await a.dot(l);jobs.push([now+.12,()=>l.evaluate(e=>{e.focus?.({preventScroll:true});e.click()})])},
  sel:async(q,v)=>{await a.dot(p.locator(q));await a.set(q,v)},
  type:async(q,t,d)=>{const m=Math.max(1,Math.round(d*30));for(let i=1;i<=m;i++)jobs.push([now+i/30,()=>a.set(q,t.slice(0,Math.ceil(t.length*i/m)))])}};
 await a.run(200);
 if(c.setup)await c.setup(a);await a.run(400);
 const y0=await ev(()=>scrollY);const F=Math.ceil(dur(n)*30);const dir='ui/'+n;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
 const cdp=await p.context().newCDPSession(p);const evs=[...(c.ev||[])];
 for(let f=0;f<F;f++){now=f/30;while(evs.length&&evs[0][0]<=now)await evs.shift()[1](a);
  for(let i=0;i<jobs.length;){if(jobs[i][0]<=now+1e-6){await jobs.splice(i,1)[0][1]()}else i++}
  for(const [t0,t1,dy] of c.scroll||[])if(now>=t0&&now<=t1+.05){const u=Math.min(1,(now-t0)/(t1-t0));await ev(y=>scrollTo(0,y),y0+dy*(u<.5?2*u*u:1-(2-2*u)**2/2))}
  await p.clock.runFor(f%3?33:34);await sync(33.34);
  const r=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:92});fs.writeFileSync(`${dir}/${String(f).padStart(4,'0')}.jpg`,Buffer.from(r.data,'base64'))}
 console.log(n,F);await p.close()}
const want=process.argv.slice(2);for(const n of (want.length?want:Object.keys(C)))try{await rec(n)}catch(e){console.log(n,'FAIL',e.message.slice(0,300))}
await b.close();
