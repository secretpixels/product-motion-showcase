# Reference implementation. Synthesizes whooshes, swishes and clicks and places them from the timeline (A.json written by the renderer). Adapt the events to your scenes. See references/render-pipeline.md.
import numpy as np, wave
SR=48000
def sd(x,n):return np.pad(x,(0,max(0,n-len(x))))[:n]
rng=np.random.default_rng(7)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);y=np.zeros_like(x);s=0
    for i in range(len(x)):s=a*s+(1-a)*x[i];y[i]=s
    return y
def whoosh(d=.55,f0=500,f1=5000,gain=.5):
    n=int(d*SR);x=rng.standard_normal(n)
    # sweeping filter via block-wise one-pole
    out=np.zeros(n);s=0;
    for i in range(n):
        u=i/n;fc=f0*(f1/f0)**u;a=np.exp(-2*np.pi*fc/SR);s=a*s+(1-a)*x[i];out[i]=s
    hp=out-lp(out,120)
    u=np.linspace(0,1,n);env=np.sin(np.pi*u**.8)**2
    return hp/ (np.abs(hp).max()+1e-9)*env*gain
def click(gain=.5,f=1800):
    n=int(.07*SR);t=np.arange(n)/SR;x=rng.standard_normal(n)*np.exp(-t*140)*.5+np.sin(2*np.pi*f*t)*np.exp(-t*90)*.6+np.sin(2*np.pi*140*t)*np.exp(-t*60)*.5
    return x/np.abs(x).max()*gain
def swish(gain=.18):return whoosh(.28,900,6000,gain)
import json
A=json.load(open('/tmp/A.json'));TOT=A[-1]+5.72
def real(i,sn,e1,rate,W=.5):return A[i]+W+(sn-e1)/rate
ev=[]
for a in A[1:]:ev.append((a-.05,whoosh(.65,400,4500,.55)))
ev.append((.75,whoosh(.45,800,6500,.4)))
f=lambda sn:real(1,sn,.85,1.55)
ev+= [(f(4.9),whoosh(.5,500,3500,.35)),(f(5.25),swish(.3)),(f(5.35),swish(.25)),(f(5.45),swish(.25)),(f(6.9),swish(.25)),(f(8.3),swish(.25))]
for tp in [1.35,2.35,3.35,3.95]:ev.append((f(tp),click(.5)))
h=lambda sn:real(5,sn,2.6,1.0,.5)
g=lambda sn:real(3,sn,.5,1.825)
ev.append((A[3],whoosh(.45,600,4000,.35)));ev.append((g(5.3-.8),click(.7,1400)))
for tt in [3.1,3.75,4.01,4.27,4.53,4.79,6.0,6.26,6.52,6.78,7.04,7.3]:ev.append((g(tt-.8),swish(.15)))
ev.append((g(8.0-.8),whoosh(.7,300,5000,.5)))
n=int(TOT*SR);L=np.zeros(n);Rr=np.zeros(n)
for t,x in ev:
    i=int(t*SR);m=x[:max(0,n-i)];pan=rng.uniform(-.25,.25)
    L[i:i+len(m)]+=m*(1-pan)*.7;Rr[i:i+len(m)]+=m*(1+pan)*.7
m=max(np.abs(L).max(),np.abs(Rr).max());g=.8/m if m>.8 else 1
st=(np.stack([L,Rr],1)*g*32767).astype('<i2')
w=wave.open('/tmp/sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(st.tobytes());w.close();print('ok',len(ev))
