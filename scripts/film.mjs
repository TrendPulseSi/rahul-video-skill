// node film.mjs still 0 1.5 9.2   |   node film.mjs run <first frame> <last frame> part.mp4
import {chromium} from 'playwright';import fs from 'fs';import {spawn} from 'child_process';import {CHROME} from './chrome.mjs';
const b=await chromium.launch({executablePath:CHROME,args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+process.cwd()+'/stage.html');const counts=Object.fromEntries((fs.existsSync('ui')?fs.readdirSync('ui'):[]).map(n=>[n,fs.readdirSync('ui/'+n).length]));
await p.evaluate(([t,c,l])=>boot(t,c,l),[JSON.parse(fs.readFileSync('timed.json')),counts,JSON.parse(fs.readFileSync('project.json')).target]);
const c=await p.context().newCDPSession(p);const shot=async t=>{await p.evaluate(t=>render(t),t);return Buffer.from((await c.send('Page.captureScreenshot',{format:'jpeg',quality:92})).data,'base64')};
const [,,mode,...a]=process.argv;
if(mode==='still')for(const t of a)fs.writeFileSync(`st_${t}.jpg`,await shot(+t));
else{const f0=+a[0],f1=+a[1],o=a[2];const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast','-g','60',o+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){const j=await shot(f/30);if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r));if((f-f0)%300==0)console.log(o,f)}ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));if(!code)fs.renameSync(o+'.tmp.mp4',o);console.log(o,'exit',code)}
await b.close();
