"""Records the script with Kokoro (free, offline) and stretches the pauses so it fills the target length."""
import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
P=json.load(open('project.json'));sr=24000;START=.2;END=P.get('hold',2.4)
k=Kokoro('kokoro.onnx','voices.bin');v=k.get_voice_style(P.get('voice','af_heart'));clips=[]
for s in P['scenes']:
    for text,gap in s['lines']:
        said=text
        for a,b in P.get('say',{}).items(): said=re.sub(rf'\b{re.escape(a)}\b',b,said)
        a,_=k.create(said,voice=v,speed=P.get('speed',.965),lang='en-us',trim=True)
        nz=np.where(np.abs(a)>.006)[0];a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.09*sr)].copy();f=int(.01*sr);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f)
        clips.append((s['name'],text,a.astype(np.float32),gap))
speech=sum(len(c[2])/sr for c in clips);gaps=sum(c[3] for c in clips[:-1]) or 1;m=(P['target']-START-END-speech)/gaps
print(f'speech {speech:.1f}s, pauses x{m:.2f}')
if m<.7: raise SystemExit(f'Script is too long: cut about {max(1,int((.9-m)*gaps*2.7))} words.')
if m>1.8: print(f'Script is short: add about {int((m-1.3)*gaps*2.7)} words, or the pauses will drag.')
out=[np.zeros(int(START*sr),np.float32)];t=START;segs=[]
for i,(n,text,a,g) in enumerate(clips):
    g=END if i==len(clips)-1 else g*m;segs.append(dict(scene=n,text=text,start=round(t,3),end=round(t+len(a)/sr,3)));out+=[a,np.zeros(int(g*sr),np.float32)];t+=len(a)/sr+g
sf.write('voice.wav',np.concatenate(out),sr);json.dump(segs,open('segs.json','w'));print('total',round(t,2))
