// One entry in V per scene in project.json, with the same names. Swap the colours for the brand's own.
// Helpers (lib.js): kin(text,t,start,{y,w,size,c,wd,align}) kinetic word | wd(scene,/^word/,n) time a word is spoken
// box, ticks, confetti, countUp, caps (live captions), ph(clip,frame,x,y,width,tilt) phone, toolWithPhone(name,t)
const SEA='#061D25',SUN='#FFD60A',FOG='#E6F0EE',EMB='#D93A14',INK='#061D25',PINK='#FF3D9A';
const TOTAL=1,FREE=1,STAMP=['FREE','for everyone','MEMBERS'];
const TOOL={t1:['Feature Name',FOG]};
const BG={hook:EMB,t1:FOG,end:SEA};
const V={
 hook:t=>kin('STOP',t,-.3,{y:300,c:'#fff',wd:120})+kin('SCROLLING',t,wd('hook',/^scrolling/),{y:640,c:SUN,wd:90}),
 t1:t=>toolWithPhone('t1',t),
 end:t=>kin('TRY IT',t,wd('end',/^Try/),{y:600,c:'#fff',wd:110})+kin('TODAY',t,wd('end',/^today/),{y:880,c:SUN,wd:115})+confetti(t,wd('end',/^today/)),
};
