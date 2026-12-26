"""Original house-style bed, effects and voice mix. Nothing to license."""
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
sr=48000;P=json.load(open('project.json'));N=int(P['target']*sr);SC={s['name']:s for s in P['scenes']};T=json.load(open('timed.json'));st={};
for s in T: st.setdefault(s['scene'],s['start'])
def WT(sc,w,n=0):
    w=w.lower();h=[x[1] for s in T if s['scene']==sc for x in s['words'] if x[0].lower().strip('.,!?')==w]
    if len(h)<=n: raise SystemExit(f'Sound cue: "{w}" (no. {n+1}) is not spoken in scene {sc}')
    return h[n]
rng=np.random.default_rng(4);L=np.zeros(N);R=np.zeros(N);drum=np.zeros(N)
def f(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'high',fs=sr,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'low',fs=sr,output='sos'),x)
    return x
def put(b,x,t,g=1):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
def env(n,a,d): t=np.arange(n)/sr;return np.minimum(1,t/a)*np.exp(-t/d)
def note(fr,d,hi,dec,saw=5):
    n=int(d*sr);t=np.arange(n)/sr;x=sum(((t*fr*(1+c)+rng.random())%1)*2-1 for c in np.linspace(-.004,.004,saw))/saw
    return f(x,60,hi)*env(n,.006,dec)
m=lambda k:440*2**((k-69)/12)
t=np.arange(int(.32*sr))/sr;kick=np.sin(2*np.pi*(48*t+ (150-48)*.028*(1-np.exp(-t/.028))))*np.exp(-t/.11)
nz=lambda d:rng.standard_normal(int(d*sr))
clap=f(nz(.22),900,7000)*(env(int(.22*sr),.001,.05)+.6*np.roll(env(int(.22*sr),.001,.03),int(.013*sr)))
hat=f(nz(.06),7500)*env(int(.06*sr),.001,.014);oh=f(nz(.18),7000)*env(int(.18*sr),.001,.05)
CH=[[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,66-1]];BS=[33,29,36,31]
# energy per section: 0 none, 1 pads, 2 light, 3 full
LV=[]
for n,x in st.items():
    s=SC[n];LV.append((x,s.get('energy',2)))
    if s.get('lift'): LV.append((WT(n,*s['lift'][:-1]),s['lift'][-1]))
LV.sort()
def lvl(x):
    l=LV[0][1]
    for a,e in LV:
        if x>=a-.05:l=e
    return l
beat=.5
for b in range(int(N/sr/.5)+1):
    x=b*beat;e=lvl(x);bar=(b//4)%4;c=CH[bar];q=b%4
    if e>=2: put(drum,kick,x,.95)
    if e>=3 and q in(1,3): put(drum,clap,x,.36)
    if e>=2: put(drum,oh,x+.25,.2)
    if e>=3:
        for k in(0,.125,.25,.375): put(drum,hat,x+k,.13+.07*(k==.25))
    if e>=2:
        for k,g in((.25,1),(.375,.6)) if q!=3 else ((.25,1),(.375,.7),(.125,.5)):
            put(L,note(m(BS[bar]+(12 if k==.375 else 0)),.24,520,.12),x+k,.5);put(R,note(m(BS[bar]+(12 if k==.375 else 0)),.24,520,.12),x+k,.5)
    if q==0:
        for i,k in enumerate(c):
            n=int(2.1*sr);tt=np.arange(n)/sr;p=f(sum(((tt*m(k)*(1+d)+rng.random())%1)*2-1 for d in(-.005,0,.005))/3,150,900 if e<3 else 1500)*np.minimum(1,tt/.15)*np.minimum(1,(2.1-tt)/.15)
            put(L if i%2 else R,p,x,.13);put(R if i%2 else L,p,x,.07)
    if e>=2:
        for j,k in enumerate((0,.1875,.375)):
            nn=c[(b*3+j)%4]+12;pl=note(m(nn),.5,2600+900*np.sin(x*.2),.13,3);put(L,pl,x+k,.17-.05*(j%2));put(R,pl,x+k+.012,.12+.05*(j%2))
sc=np.ones(N)
for b in range(int(N/sr/.5)+1):
    if lvl(b*beat)>=2:
        i=int(b*beat*sr);d=int(.3*sr);sc[i:i+d]=np.minimum(sc[i:i+d],(.35+.65*np.linspace(0,1,d)**.7)[:len(sc[i:i+d])])
L*=sc;R*=sc
ir=rng.standard_normal((int(1.3*sr),2))*np.exp(-np.arange(int(1.3*sr))/sr/.32)[:,None]*.012
wet=[f(fftconvolve(c,ir[:,i])[:N],300,6000) for i,c in enumerate((L,R))]
mus=np.stack([L+wet[0]*.6+drum*.62,R+wet[1]*.6+drum*.62],1);mus/=np.abs(mus).max()
# effects
fx=np.zeros((N,2))
def fxp(x,t,g,pan=0): 
    for c,w in((0,1-max(0,pan)),(1,1+min(0,pan))): put(fx[:,c],x,t,g*w)
def whoosh(d,up=True):
    n=int(d*sr);x=nz(d);o=np.zeros(n);B=24;u=np.linspace(0,1,B)
    for i in range(B):
        a=i*n//B;b=(i+1)*n//B;fr=400*(18**(u[i] if up else 1-u[i]));seg=f(x[max(0,a-800):b],fr*.6,min(20000,fr*1.7))[-(b-a):];o[a:b]=seg
    return o*np.sin(np.linspace(0,np.pi,n))**2
def pop(fr): t=np.arange(int(.12*sr))/sr;return np.sin(2*np.pi*(fr*t+fr*.02*(1-np.exp(-t/.01))))*np.exp(-t/.03)
def ding(ks,d=.9): t=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*m(k)*t)*np.exp(-t/.25)*np.where(t>i*.06,1,0) for i,k in enumerate(ks))/len(ks)
def boom(): t=np.arange(int(1.2*sr))/sr;return np.sin(2*np.pi*(38*t+4*(1-np.exp(-t/.06))))*np.exp(-t/.35)+f(nz(1.2),None,900)*np.exp(-t/.1)*.5
for i,v in enumerate(st.values()):
    if i: fxp(whoosh(.42,i%2==0),v-.3,.5,(-1)**i*.35)
rs=whoosh(1.9,True)*np.linspace(0,1,int(1.9*sr))
# cues in project.json: "sfx": [["free","boom"],["free","ding",1]] = word, sound, which time it is said (from 0)
for n,s in SC.items():
    for w,kind,*k in s.get('sfx',[]):
        x=WT(n,w,*(k or [0]))
        if kind=='boom': fxp(boom(),x,.75)
        elif kind=='ding': fxp(ding([72,76,79,84]),x,.34)
        elif kind=='pop': fxp(pop(210),x,.55)
        elif kind=='rise': fxp(rs[:int(1.75*sr)],x-1.75,.35)
        elif kind=='count': [fxp(pop(480+i*45),x+i*.036,.17) for i in range(16)]
        else: raise SystemExit('Unknown sound '+kind)
# voice
v,_=sf.read('voice.wav');v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=f(v,75);v=v+.22*f(v,3500)+.08*f(v,120,300)
e=np.sqrt(np.maximum(1e-9,sosfilt(butter(1,12,'low',fs=sr,output='sos'),v**2)));g=np.where(e>.06,(e/.06)**-.5,1);v=v*g;v/=np.abs(v).max()
act=sosfilt(butter(1,3,'low',fs=sr,output='sos'),(e>.012).astype(float));duck=1-.64*np.clip(act*1.15,0,1)
mix=np.stack([v,v],1)*.95+mus*(duck*.30)[:,None]+fx*(.42*(1-.25*np.clip(act,0,1)))[:,None]
fo=np.ones(N);k=int(.7*sr);fo[-k:]=np.linspace(1,0,k);mix*=fo[:,None];mix=np.tanh(mix*1.05);sf.write('mix_raw.wav',mix,sr,subtype='FLOAT')
print('voice rms',20*np.log10(np.sqrt((v[v!=0]**2).mean())*.95),'music rms under',20*np.log10(np.sqrt(((mus*(duck*.30)[:,None])**2).mean())))
