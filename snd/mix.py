"""mixes voice, music and sound effects.
The voiceover and the downloaded sound files are not in this repo. Missing sound files are skipped."""
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np,soundfile as sf,subprocess,mido,os,sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
import pyloudnorm as pl
if not os.path.exists('../vo.wav'):sys.exit('put the voiceover at vo.wav in the main folder first')
if not os.path.exists('music.wav'):sys.exit('run snd/score.py first')
R=48000;rng=np.random.default_rng(16);U=os.environ.get('SFX_DIR','../sfx/');SF=os.environ.get('SOUNDFONT','/usr/share/sounds/sf2/FluidR3_GM.sf2')
T=lambda d:np.arange(int(d*R))/R
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'bandpass',fs=R,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=R,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=R,output='sos'),x)
N=lambda d:rng.standard_normal(int(d*R))
def load(n,a=0,b=None):
    if not os.path.exists(U+n):print('no',n,'- that sound is skipped');return np.random.default_rng(0).standard_normal(int(((b-a) if b else 4)*R))*1e-9
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',U+n,'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,np.float32).astype(float);return x[int(a*R):int(b*R) if b else None]
def trim(x,th=.03):i=np.where(abs(x)>th*abs(x).max())[0];return x[max(0,i[0]-60):]
def fade(x,i=.003,o=.05):
    x=x.copy();a,b=max(1,int(i*R)),max(1,int(o*R));x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b);return x
def gm(prog,notes,d,drum=False,g=.8):
    m=mido.MidiFile(ticks_per_beat=480);t=mido.MidiTrack();m.tracks.append(t);c=9 if drum else 0;ev=[]
    if not drum:t.append(mido.Message('program_change',channel=c,program=prog))
    for a,l,p,v in notes:ev+=[(a,mido.Message('note_on',channel=c,note=p,velocity=v)),(a+l,mido.Message('note_off',channel=c,note=p))]
    ev.sort(key=lambda e:e[0]);last=0
    for a,q in ev:k=round(a*960);t.append(q.copy(time=k-last));last=k
    t.append(mido.MetaMessage('end_of_track',time=960));m.save('/tmp/g.mid');subprocess.run(['fluidsynth','-ni','-q','-g',str(g),'-r',str(R),'-T','wav','-F','/tmp/g.wav',SF,'/tmp/g.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    x=sf.read('/tmp/g.wav')[0].mean(1);return fade(x[:int(d*R)],.001,min(.3,d/3))
ir=N(.7)*np.exp(-T(.7)*8);ir=lp(ir,5200);ir/=np.sqrt((ir**2).sum())
def room(x,w=.25):y=fftconvolve(np.r_[x,np.zeros(int(.6*R))],ir)[:len(x)+int(.6*R)];k=abs(x).max()/max(1e-9,abs(y).max());return np.r_[x,np.zeros(int(.6*R))]+y*k*w
def thud(f=70,d=.45):t=T(d);return room(np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*22))/22*4))*np.exp(-t*11)+.35*lp(N(d),900)*np.exp(-t*45),.2)
def stamp():t=T(.3);return room(np.sin(2*np.pi*95*t)*np.exp(-t*24)+.7*bp(N(.3),300,2600)*np.exp(-t*60),.25)
def paper(d=.6,rip=False):
    t=T(d);g=np.abs(lp(N(d),45 if rip else 16));g/=g.max();return hp(N(d),1500)*g**1.4*np.sin(np.pi*np.clip(t/d,0,1))**.5
def snap():t=T(.12);return room(bp(N(.12),1100,5200)*np.exp(-t*85),.4)
def heart():
    o=np.zeros(int(.95*R))
    for a,g in((0,1),(.27,.7)):t=T(.3);o[int(a*R):int(a*R)+len(t)]+=g*np.sin(2*np.pi*(52*t+5*(1-np.exp(-t*30))/5))*np.exp(-t*13)
    return o
def zipp(d=.5):t=T(d);f=600+2600*(t/d)**1.6;return .5*np.sign(np.sin(2*np.pi*np.cumsum(75+70*t/d)/R))*bp(N(d),900,5000)*np.exp(-t*1.2)+.12*np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/d)
def slide(d=.85):t=T(d);f=1500*np.exp(-t/d*1.35)*(1+.012*np.sin(2*np.pi*7*t));return (np.sin(2*np.pi*np.cumsum(f)/R)+.12*bp(N(d),800,2400))*np.sin(np.pi*np.clip(t/d,0,1))**.4
def splash(d=1.1):t=T(d);return (lp(N(d),3800)*np.exp(-t*4.5)*(1-np.exp(-t*90))+.6*bp(N(d),200,700)*np.exp(-t*9))
def rain(d):x=hp(lp(N(d),7000),700)*.5;x+=lp(N(d),400)*.5;return fade(x,1.2,1.5)
def thunder(d=4.5):t=T(d);e=np.exp(-t*.9)*(1-np.exp(-t*14))*(1+.7*np.sin(2*np.pi*1.7*t+1)**2);return lp(N(d),190,3)*e+.10*lp(N(d),900)*np.exp(-t*5)
def spring():t=T(.6);return np.sin(2*np.pi*np.cumsum(190+110*np.sin(2*np.pi*15*t)*np.exp(-t*5)+90*t)/R)*np.exp(-t*6)
def bonk():return gm(0,[(0,.2,76,120)],.5,True)+0
def gun():
    o=np.zeros(int(.75*R))
    for i in range(13):a=int(i*.05*R);t=T(.045);o[a:a+len(t)]+=(bp(N(.045),900,4200)*np.exp(-t*70)+.5*np.sin(2*np.pi*230*t)*np.exp(-t*60))
    return o
def down(d=1.3):t=T(d);f=240*np.exp(-t*1.7)+28;p=2*np.pi*np.cumsum(f)/R;return lp(np.sign(np.sin(p))*.5+np.sin(p),900)*np.exp(-t*1.1)
def zap(d=.9):t=T(d);g=(abs(lp(N(d),60))**2);g/=g.max();return bp(np.sign(np.sin(2*np.pi*100*t))*.6+N(d)*.8,500,6000)*(.15+g)*np.sin(np.pi*t/d)**.3
def steam(d=1.6):t=T(d);return bp(N(d),1800,7500)*(1-np.exp(-t*30))*np.exp(-t*2.2)
def mower(d):
    t=T(d);rate=17+1.2*np.sin(2*np.pi*.7*t);ph=np.cumsum(rate)/R;p=np.exp(-((ph%1)*9));return fade(lp(p*(N(d)*.5+np.sin(2*np.pi*88*t)),1500)-.12,.15,.12)
def screech(d=.8):t=T(d);f=1050-240*t/d+35*np.sin(2*np.pi*23*t);p=2*np.pi*np.cumsum(f)/R;return (np.sin(p)+.5*np.sin(2.01*p)+.5*bp(N(d),800,2600))*np.sin(np.pi*np.clip(t/d,0,1))**.5
def beep():t=T(.13);return fade(np.sin(2*np.pi*1180*t),.004,.03)
print('building',flush=True)
v10=load('engine.mp3');i=int(np.argmax(np.convolve(abs(v10),np.ones(R)/R,'same')));v10=v10[max(0,i-int(1.2*R)):i+int(1.6*R)];tt=np.linspace(0,1,len(v10));v10=lp(v10,3800)*np.sin(np.pi*tt)**1.3
boom=fade(trim(load('boom.mp3')),.001,.9)[:int(3*R)];boom=fade(boom,.001,1.2)
app=gm(126,[(0,4.6,60,110),(.02,4.6,64,90),(.05,4.4,55,90)],5.2);app2=gm(126,[(0,9,60,110),(.02,9,64,95),(.05,9,55,95),(.1,9,67,80)],10)
B=dict(engine=v10,boom=boom,crash=trim(load('crash.mp3')),click=trim(load('click.mp3'))[:int(.35*R)],hit=trim(load('hit.mp3')),camera=trim(load('camera.mp3')),scratch=trim(load('scratch.mp3')),static=fade(load('static.mp3',2,2.55),.01,.1),ting=trim(load('ting.mp3')),money=fade(trim(load('money.mp3'))[:int(1.6*R)],.002,.5),pop=trim(load('pop.mp3')),fire=np.r_[trim(load('fire.mp3'),.15),np.zeros(3*R)][:int(3.15*R)],wind=lp(load('wind.mp3',2,14.4),2600),
 trombone=fade(load('trombone.mp3',0,3.6),.005,.4),thud=thud(),stamp=stamp(),paper=paper(.55),rip=paper(.45,True),snap=snap(),zip=zipp(),slide=slide(),splash=splash(),thunder=thunder(),spring=spring(),bonk=bonk(),gun=gun(),down=down(),zap=zap(),steam=steam(),screech=screech(),beep=beep(),cheer=app,bigcheer=app2,gong=gm(0,[(0,4,52,105)],3.6,True),bell=gm(14,[(0,2.5,72,100)],2.6),
 heart3=np.concatenate([heart()]*3),heart5=np.concatenate([heart()]*4+[heart()[:int(.8*R)]]),rain=rain(15.0),mower=mower(3.0))
sf.write('/tmp/firechk.wav',B['fire'],R)
B['fire']=np.r_[B['fire'][:-240],np.linspace(1,0,240)*B['fire'][-240:]];B['wind']=fade(B['wind'],2,2.5)
def lev(x): # loudest 80 ms rms
    w=int(.08*R);e=np.convolve(x**2,np.ones(w)/w,'valid') if len(x)>w else np.array([(x**2).mean()]);return np.sqrt(e.max())+1e-9
B={k:v/lev(v) if lev(v)>1e-6 else v*0 for k,v in B.items()}  # missing files stay silent
# time, sound, level in dB relative to the shared SFX level: about one every nine seconds, only on a joke or a hit
C=[(0, 'engine', -4), (2.17, 'static', -6), (2.58, 'thud', -2), (6.17, 'hit', -3), (9.05, 'crash', -4), (14.11, 'thud', -2), (19.34, 'thud', -3), (28.92, 'thud', 0), (37.61, 'stamp', -3), (43.14, 'thud', 0), (47.1, 'stamp', 0), (51.87, 'crash', -2), (52.73, 'boom', -2), (64.23, 'boom', -1), (65.58, 'wind', -9), (67.43, 'stamp', 0), (78.99, 'thud', -1), (80.09, 'camera', -4), (87.79, 'boom', -2), (105.99, 'ting', -4), (112.54, 'thud', -2), (135.94, 'hit', 1), (147.79, 'thud', 0), (150.89, 'crash', -1), (169.89, 'snap', 0), (174.77, 'splash', -1), (199.96, 'ting', -3), (211.6, 'click', 0), (227.79, 'stamp', -1), (239.47, 'spring', -4), (253.16, 'thud', 0), (280.48, 'heart3', -7), (287.27, 'gun', -5), (291.73, 'click', 0), (295.95, 'cheer', -3), (305.04, 'screech', -8), (306.6, 'thud', -2), (316.61, 'money', -5), (325.23, 'spring', -5), (333.36, 'splash', -2), (343.52, 'stamp', 0), (351.85, 'bonk', -3), (357.83, 'click', 0), (361.74, 'static', -7), (379.19, 'thunder', -3), (379.4, 'rain', -14), (396.05, 'cheer', -5), (405.9, 'click', 0), (406.13, 'boom', -2), (412.79, 'stamp', -1), (421.93, 'hit', -1), (424.01, 'crash', 0), (429.33, 'boom', -3), (429.39, 'cheer', -5), (440.15, 'gong', -7), (441.06, 'boom', 1), (441.23, 'engine', -4), (454.01, 'thunder', -2), (466.88, 'snap', 1), (467.92, 'snap', 1), (482.37, 'gong', -7), (489.84, 'boom', -3), (496.32, 'crash', -1), (501.24, 'rip', 0), (516.45, 'crash', 0), (529.89, 'ting', -2), (534.79, 'gun', -3), (541.64, 'crash', -4), (544.99, 'mower', -9), (547.66, 'scratch', -3), (555.03, 'stamp', 0), (558.8, 'boom', -2), (562.48, 'snap', 1), (567.68, 'thud', -2), (577.8, 'click', 2), (580.78, 'steam', -8), (598.95, 'hit', -1), (602.0, 'click', 1), (602.74, 'click', 1), (605.85, 'heart3', -5), (610.62, 'boom', 1), (610.63, 'hit', 0), (617.8, 'thud', 0), (623.51, 'stamp', -4), (629.59, 'crash', -4), (633.48, 'click', 2), (638.72, 'thud', 0), (641.63, 'camera', 0), (645.83, 'bigcheer', -3), (645.99, 'boom', -1), (649.92, 'steam', -10), (670.61, 'ting', -4), (685.8, 'stamp', 1), (691.88, 'pop', -1), (695.68, 'click', 0)]
END=703.2;n=int(END*R);f4=np.float32
vo,sr=sf.read('../vo.wav',dtype='float32');VO=np.zeros(n,f4);q=resample_poly(vo,R//sr,1).astype(f4);VO[:len(q)]=q;del q
M=pl.Meter(R);Ms=pl.Meter(sr);LV=Ms.integrated_loudness(vo.astype(float));print('voice',round(LV,1),'LUFS peak',round(float(abs(vo).max()),3),flush=True)
ref=10**((LV-13)/20)*float(sys.argv[1] if len(sys.argv)>1 else 1)
FX=np.zeros(n,f4)
VR=10**(LV/20);capd=0
for t,k,g in C:
    x=B[k]*10**((g+7)/20)*ref;w=int(.25*R);top=np.sqrt(np.convolve(x**2,np.ones(w)/w,'valid').max()) if len(x)>w else np.sqrt((x**2).sum()/w)
    lim=VR*10**(-6/20)            # never louder than 6 dB under his average speaking level, measured over a quarter second
    if top>lim:x=x*(lim/top);capd+=1
    a=int(t*R);m=min(len(x),n-a);FX[a:a+m]+=x[:m].astype(f4)
print('effects held down by the ceiling:',capd)
ds=480;nn=n//ds  # 10 ms envelopes
rms=np.sqrt((VO[:nn*ds].reshape(nn,ds)**2).mean(1));h=np.hanning(37);k=np.convolve(np.clip(np.convolve(rms,np.ones(5)/5,'same')/(10**(LV/20)*.35),0,1),h/h.sum(),'same');duck=10**((-3.5*k+1.0)/20)
bed,_=sf.read('music.wav',dtype='float32');bed=bed[:n] if len(bed)>=n else np.r_[bed,np.zeros((n-len(bed),2),f4)]
tg=np.interp(np.arange(n)/ds,np.arange(nn),duck).astype(f4)*f4(10**((LV+34-19.5)/20));bed*=tg[:,None];del tg
sec=[(0,9),(85.4,96),(285,298),(418,432),(588,601),(625,641),(646,657)]
for a,b in sec:print('music',a,b,round(M.integrated_loudness(bed[int(a*R):int(b*R)].astype(float))-LV,1),'dB vs voice')
bed+=FX[:,None]
pk=np.array([max(1e-9,float(abs(bed[i*ds:(i+1)*ds]).max())) for i in range(nn)]);vp=np.array([float(abs(VO[i*ds:(i+1)*ds]).max()) for i in range(nn)])
from scipy.ndimage import minimum_filter1d,uniform_filter1d
g=uniform_filter1d(minimum_filter1d(np.minimum(1,np.maximum(.985-vp,.04)/pk),13),5);bed*=np.interp(np.arange(n)/ds,np.arange(nn),g).astype(f4)[:,None]
sf.write('bed.wav',bed,R,subtype='PCM_24')
S=[]
for t,k_,gg in C:
    a=int(t*R);w=int(.25*R);S.append((int(round(20*np.log10(np.sqrt((FX[a:a+w]**2).mean())+1e-9)-20*np.log10(np.sqrt((VO[max(0,a-w*4):a+w*4]**2).mean())+1e-4))),k_,t))
del FX;bed+=VO[:,None];print('samples over .99 before trim',int((abs(bed)>.99).sum()));np.clip(bed,-.99,.99,out=bed);print('mix peak',round(float(abs(bed).max()),3),'cues',len(C),'one every',round(696/len(C),1),'s; bed limiter min',round(float(g.min()),2),flush=True)
sf.write('mix.wav',bed,R,subtype='PCM_24')
S.sort();print('quietest vs voice around it',S[:10]);print('loudest',S[-16:])
