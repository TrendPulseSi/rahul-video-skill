const U={};let LEN=60;
window.boot=async(timed,counts,len)=>{LEN=len;S=timed;for(const s of S){ST[s.scene]??=s.start}
 for(const s of S)for(let i=0;i+1<s.words.length;i++)if(s.words[i][0]==='A'&&/^I\b/.test(s.words[i+1][0])){s.words[i][0]='A'+s.words[i+1][0];s.words[i][2]=s.words[i+1][2];s.words.splice(i+1,1)}
 NAMES=Object.keys(ST);ST[NAMES[0]]=0;const miss=NAMES.filter(n=>!V[n]);if(miss.length)throw Error('scenes.js has no scene for: '+miss);
 for(const n in counts)U[n]=Array.from({length:counts[n]},(_,i)=>`ui/${n}/${String(i).padStart(4,'0')}.jpg`);
 await document.fonts.load('900 80px Any');await document.fonts.load('800 80px Han');await document.fonts.ready};
window.render=async t=>{let i=NAMES.length-1;while(i>0&&t<ST[NAMES[i]]-.02)i--;const n=NAMES[i];$('bg').style.background=BG[n];$('back').innerHTML='';phone=null;
 $('fx').innerHTML=V[n](t);const P=$('phone'),img=$('ui');if(phone&&U[phone.clip]){const src=U[phone.clip][cl(phone.f,0,U[phone.clip].length-1)];P.style.display='block';P.style.width=phone.w+'px';P.style.transform=`translate(${phone.x}px,${phone.y}px) rotate(${phone.rot}deg) scale(${phone.sc})`;if(img.getAttribute('src')!==src)img.src=src;await img.decode().catch(()=>{})}else P.style.display='none';
 for(const im of document.querySelectorAll('#back img'))await im.decode().catch(()=>{});
 const nx=NAMES[i+1];let w='';if(nx){const q=t-(ST[nx]-.24);if(q>0){const u=io(q/.24),cs=[[0,1920],[1080,0],[1080,1920],[0,0]][i%4];w=`<div class="a" style="inset:0;background:${BG[nx]};clip-path:circle(${u*2300}px at ${cs[0]}px ${cs[1]}px)"></div>`}}$('wipe').innerHTML=w};
