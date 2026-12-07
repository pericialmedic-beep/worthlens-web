"""Música de fondo original (sintetizada, sin derechos) y efectos. Uso: python3 voz/musica.py segundos salida_dir"""
import numpy as np, sys, wave, os
SR=48000; dur=float(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
rng=np.random.default_rng(7)
def save(p,x):
    x=np.clip(x,-1,1); s=(x*32767).astype(np.int16)
    if s.ndim==1: s=np.stack([s,s],1)
    with wave.open(p,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(s.tobytes())
def pluck(f,d,decay=0.996):
    n=int(SR*d); N=int(SR/f); buf=rng.uniform(-1,1,N); y=np.zeros(n)
    for i in range(n):
        y[i]=buf[i%N]; buf[i%N]=decay*0.5*(buf[i%N]+buf[(i+1)%N])
    return y
def note(m): return 440*2**((m-69)/12)
bpm=104; beat=60/bpm; n=int(SR*dur); mix=np.zeros(n)
prog=[[60,64,67,72],[55,59,62,67],[57,60,64,69],[53,57,60,65]]  # C G Am F
cache={}
t=0.0; k=0
while t<dur:
    ch=prog[(k//8)%4]; m=ch[[0,1,2,3,2,1,2,3][k%8]]
    if m not in cache: cache[m]=pluck(note(m),beat*2.2)*0.9
    s=cache[m]; i=int(t*SR); e=min(n,i+len(s)); mix[i:e]+=s[:e-i]*0.35
    if k%8==0:  # bajo suave
        f=note(ch[0]-24); L=int(beat*4*SR); tt=np.arange(L)/SR
        b=np.sin(2*np.pi*f*tt)*np.exp(-tt*1.2)*0.35; e=min(n,i+L); mix[i:e]+=b[:e-i]
    if k%2==0:  # bombo suave
        L=int(0.25*SR); tt=np.arange(L)/SR
        kk=np.sin(2*np.pi*(55+90*np.exp(-tt*30))*tt)*np.exp(-tt*14)*(0.45 if k%4==0 else 0.2); e=min(n,i+L); mix[i:e]+=kk[:e-i]
    else:  # shaker
        L=int(0.06*SR); h=rng.normal(0,1,L)*np.exp(-np.arange(L)/SR*60)*0.05; h=np.diff(h,prepend=0); e=min(n,i+L); mix[i:e]+=h[:e-i]
    t+=beat/2; k+=1
fade=int(SR*1.5); mix[-fade:]*=np.linspace(1,0,fade); mix[:int(SR*.3)]*=np.linspace(0,1,int(SR*.3))
mix/=np.abs(mix).max()*1.05
save(f"{out}/musica.wav",mix)
# efectos
tt=np.arange(int(.18*SR))/SR; save(f"{out}/pop.wav",np.sin(2*np.pi*(400+900*tt/.18)*tt)*np.exp(-tt*22)*.6)
L=int(.45*SR); w=rng.normal(0,1,L); env=np.sin(np.linspace(0,np.pi,L))**2
w=np.convolve(w,np.ones(30)/30,'same')*env*1.2; save(f"{out}/whoosh.wav",w)
tt=np.arange(int(.9*SR))/SR; save(f"{out}/ding.wav",(np.sin(2*np.pi*1318*tt)+.5*np.sin(2*np.pi*1975*tt))*np.exp(-tt*5)*.35)
print("ok")
