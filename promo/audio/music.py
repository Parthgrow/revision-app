import numpy as np, wave, sys
SR=44100; D=48.5; bpm=96; beat=60/bpm; N=int(SR*D); out=np.zeros(N)
t=np.arange(N)/SR
def note(f,start,dur,amp,kind='pad'):
    a=int(start*SR); n=int(dur*SR); 
    if a>=N: return
    n=min(n,N-a); tt=np.arange(n)/SR
    if kind=='pad':
        w=sum(np.sin(2*np.pi*f*h*tt+h)/h**1.6 for h in range(1,6))
        env=np.minimum(1,tt/0.6)*np.minimum(1,(dur-tt)/0.8)
    else:
        w=np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt); env=np.exp(-tt*7)
    out[a:a+n]+=amp*w*np.clip(env,0,1)
m=lambda k:440*2**((k-69)/12)
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
bar=4*beat; bars=int(D/bar)+1
for b in range(bars):
    ch=prog[b%4]
    for k in ch: note(m(k),b*bar,bar+.3,.05)
    note(m(ch[0]-12),b*bar,bar,.08)
    if b>=1:
        arp=ch+[ch[0]+12]
        for i in range(8): note(m(arp[i%4]+12),b*bar+i*beat/2,.4,.06,'pluck')
# drums from bar 2
for i in range(int(D/beat)):
    s=i*beat
    if s<2*bar or s>D-1.5: continue
    a=int(s*SR); n=int(.25*SR); tt=np.arange(n)/SR
    if i%2==0: out[a:a+n]+=.35*np.sin(2*np.pi*(50+80*np.exp(-tt*30))*tt)*np.exp(-tt*12)
    h=int((s+beat/2)*SR); hn=int(.05*SR)
    if h+hn<N: out[h:h+hn]+=.03*np.random.randn(hn)*np.exp(-np.arange(hn)/SR*80)
fade=np.minimum(1,np.minimum(t/1.5,(D-t)/2.5)); out*=fade
out=out/np.abs(out).max()*.8
d=(np.repeat(out[:,None],2,1)*32767).astype(np.int16)
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes())
