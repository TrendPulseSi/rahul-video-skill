"""Finds when each word is spoken, so type can land on it."""
import json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
y,sr=sf.read('voice.wav');segs=json.load(open('segs.json'));SAY={k:v.lower().split() for k,v in json.load(open('project.json')).get('say',{}).items()}
d=Decoder(samprate=16000,loglevel='FATAL');bad=0
for s in segs:
    words=s['text'].split();a=resample_poly(y[int(s['start']*sr):int(s['end']*sr)],2,3);pcm=(np.clip(a,-1,1)*32767).astype(np.int16).tobytes()
    toks=[];own=[]
    for i,w in enumerate(words):
        c=re.sub(r"[^A-Za-z']",'',w)
        for p in (SAY.get(c) or [c.lower()]):
            if d.lookup_word(p) is None: d.add_word(p,'AH',True);print('oov',p)
            toks.append(p);own.append(i)
    try:
        d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
        r=[x for x in d.seg() if not x.word.startswith(('<','['))];assert len(r)==len(toks),(len(r),len(toks))
        ws=[None]*len(words)
        for x,o in zip(r,own):
            if ws[o] is None: ws[o]=[s['start']+x.start_frame/100,0]
            ws[o][1]=s['start']+(x.end_frame+1)/100
    except Exception as e:
        bad+=1;print('fallback',s['text'],repr(e)[:80]);L=[len(w)+1.5 for w in words];c=np.cumsum([0]+L)/sum(L);D=s['end']-s['start'];ws=[[s['start']+c[i]*D,s['start']+c[i+1]*D] for i in range(len(words))]
    s['words']=[[w,round(p[0],3),round(p[1],3)] for w,p in zip(words,ws)]
json.dump(segs,open('timed.json','w'));print('segments',len(segs),'fallback',bad)
for s in segs: print(s['scene'],' '.join(f'{w[0]}@{w[1]:.2f}' for w in s['words']))
