# Sound of the cold open + Charge 1: the voice in pieces, each clip with its own sound between them (loudness-matched to the voice),
# footage silent under narration, music 19 dB under the voice and gone under every clip and the hold, a few real effects. -14 LUFS.
import subprocess,os,sys,numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/tools'); import plan
SR=48000; X=R+'/media/sfx/'
rd=lambda p,*a:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',p,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(errors='replace'); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
def fade(x,i=.03,o=.06):
    n=int(i*SR); x[:n]*=np.linspace(0,1,n,dtype=np.float32)[:,None]; n=int(o*SR); x[-n:]*=np.linspace(1,0,n,dtype=np.float32)[:,None]; return x
V=rd(R+'/audio/vo-fixed.wav'); ref=lufs(V[:int(217*SR)])
out=np.zeros((int(plan.DUR*SR)+SR,2),np.float32); env=np.ones(len(out),np.float32)   # env: where the music may play
def put(x,at): i=int(round(at*SR)); out[i:i+len(x)]+=x[:len(out)-i]
def hush(a,d,f=.25):
    i,j,n=int(a*SR),int((a+d)*SR),int(f*SR); env[max(0,i-n):i]=np.minimum(env[max(0,i-n):i],np.linspace(1,0,i-max(0,i-n))); env[i:j]=0; env[j:j+n]=np.minimum(env[j:j+n],np.linspace(0,1,len(env[j:j+n])))
# the voice, cut at every insert
p=0.0
for a,i,k,ss,d,o,s in plan.INS+[(plan.VO_END,'_',None,0,0,{},{})]:
    if a>p+.04:   # (two inserts back to back leave no voice between them)
        q=p
        for x,y in plan.SKIP+[(a,a)]:   # the voice from p to a, minus any line left out
            if q<x<=a: put(fade(V[int(q*SR):int(x*SR)].copy(),.012,.02),plan.film(q)); q=max(q,y)
            elif x<=q<y: q=y
    p=a
    if i=='_': break
    t=plan.ins_start(a)
    if s.get('quiet'): continue   # a pause with no clip sound: the music carries it
    if s.get('mute') or not k: hush(t,d,.4 if i=='HOLD' else .25); continue
    x=rd(plan.S[k],'-ss',f'{ss:.3f}','-t',f'{d:.3f}')
    g=ref-(6 if s.get('crowd') else 0)-lufs(x); x*=10**(g/20); x=np.tanh(x) if np.abs(x).max()>1 else x
    put(fade(x,.05,.15),t); print(i,'at',round(t,2),'gain',round(g,1),'dB')
    if not s.get('crowd'): hush(t,d)
# music: a different cue for every section's energy (sb, 2026-12-31), ElevenLabs (tools/make_music_el.py, cue sheet music-cues.md).
# Each cue is levelled 19 dB under the voice, starts on its section, crossfades 1.2 s into the next; out under clips and holds (env); rings out over the end card.
CUE=[('tension',0.0),('M2',35.30),('M3',104.20),('M4',175.10),('M5',213.50),('M6',291.90),('M7a',389.38),('M7b',447.50),('M8',593.09),('M9',691.34),('M10',812.32),('M11',877.47),('M12',910.17),('M13',935.82)]
bed=np.zeros_like(out); XF=1.2
LIFT={'M12':1.5,'M13':2.0}
OFFS={'tension':10.0}   # sb 2026-12-31: the open sounded like kid stuff; audition: the broadcast-style track from the Wemby video, from where its build starts   # pre-master review: the verdict and the close sit a little bigger than the middle
for k,(name,v) in enumerate(CUE):
    a=plan.film(0.01) if v==0 else plan.ins_start(v); b=(plan.ins_start(CUE[k+1][1]) if k+1<len(CUE) else plan.DUR)+XF
    m=rd(R+f'/media/music/{name}.mp3'); m=m[int(OFFS.get(name,0)*SR):]; m*=10**((ref-19-lufs(m)+LIFT.get(name,0))/20); n=int((b-a)*SR)
    lv=np.abs(m).max(1); nz=np.where(lv>10**(-45/20))[0]; m=m[:nz[-1]+1] if len(nz) else m   # cut the track's own silent tail, so a repeat never leaves a hole (M7b had 2.5 s of silence at 11:55)
    if len(m)<n:   # a cue shorter than its section repeats: cut the track's own fade-out first and crossfade the join, so the repeat never dips (the end card sat in M13's fade and quiet intro)
        lv=20*np.log10(np.sqrt((m[:len(m)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-9); ref_=np.median(lv); cut=len(lv)
        while cut>1 and lv[cut-1]<ref_-4: cut-=1
        body=m[:cut*SR].copy(); xf=int(.5*SR); head=int(8*SR) if len(body)>20*SR else 0; out_=body.copy()
        while len(out_)<n:
            nxt=body[head:].copy(); w=np.linspace(0,1,xf,dtype=np.float32)[:,None]; out_[-xf:]=out_[-xf:]*(1-w)+nxt[:xf]*w; out_=np.concatenate([out_,nxt[xf:]])
        m=out_
    seg=m[:n].copy(); f=int(XF*SR); seg[:f]*=np.linspace(0,1,f,dtype=np.float32)[:,None]
    if k+1<len(CUE): seg[-f:]*=np.linspace(1,0,f,dtype=np.float32)[:,None]
    i0=int(a*SR); bed[i0:i0+len(seg)]+=seg[:len(bed)-i0]
e=int(plan.ins_start(plan.VO_END)*SR); r1=int(1.2*SR); env[e:e+r1]=np.linspace(1,5,r1); env[e+r1:]=5;   # the end card: the music comes up to full and plays it out
bed[:int(.05*SR)]*=0
# creative pass: the music cuts out dead for punchlines and reveals, then comes back
for v0,v1 in [(62.40,63.10),(90.34,91.30),(339.90,342.60),(400.30,401.50),(481.60,482.70),(549.00,549.60),(769.47,771.13),(791.77,792.77),(209.04,212.95),(414.14,415.40),(446.46,447.90),(510.40,513.50),(639.19,640.90),(664.73,666.80),(812.67,814.40),(862.03,868.50),(964.49,965.60)]:
    hush(plan.film(v0),plan.film(v1)-plan.film(v0),.08)
# QUOTE 15 (Harden's 'give me whatever is left over') lands in M7b's quiet breakdown: lift the bed under the read so it isn't dead air
for a,i_,k,ss,d,op,x in plan.INS:
    if i_=='QUOTE 15':
        t0,t1,r=int(plan.ins_start(a)*SR),int((plan.ins_start(a)+d)*SR),int(.4*SR); env[t0-r:t0]*=np.linspace(1,7,r); env[t0:t1]*=7; env[t1:t1+r]*=np.linspace(7,1,r)
fe=int(3*SR); env[-fe:]*=np.linspace(1,0,fe)   # the end card fades out with the music
out+=bed*env[:,None]
# effects (real recordings already in the kit): logo hit, the camera shutter on the exact frame of each snap (sb's keeper), hit on OBJECTION
P=X+'px/'
for f,at,v,d in [(X+'hit',plan.ins_start(35.37),-9,0),(X+'shutter',plan.film(55.15),-9,0),(X+'shutter',plan.film(126.78),-9,0),(X+'hit',plan.film(161.07),-12,0),
                 (P+'gavel',plan.film(34.86),-10,0),          # Court's in session
                 (P+'clock',plan.ins_start(252.42),-13,2.1),  # the 2 s to decide after "Is this legal?"
                 (P+'whistle',plan.film(285.74),-16,0),       # Curry "got whistled for traveling"
                 (P+'gavel',plan.film(313.87),-10,0),         # OBJECTION (Charge 2)
                 (P+'gavel',plan.film(610.71),-10,0),(P+'gavel',plan.film(630.11),-11,0),(P+'gavel',plan.film(635.71),-12,0),(P+'gavel',plan.film(675.10),-11,0),(P+'gavel',plan.film(737.30),-11,0),   # Charge 4 objections, "Sustained."
                 (X+'shutter',plan.film(721.90),-9,0),(P+'gavel',plan.film(910.72),-9,0),(P+'gavel',plan.film(973.17),-8,0),
                 (X+'whoosh',plan.film(35.87),-22,0),(X+'stamp',plan.film(35.87)+.42,-17,.5),
                 (X+'whoosh',plan.film(213.69),-22,0),(X+'stamp',plan.film(213.69)+.42,-17,.5),
                 (X+'whoosh',plan.film(394.68),-22,0),(X+'stamp',plan.film(394.68)+.42,-17,.5),
                 (X+'whoosh',plan.film(593.11),-22,0),(X+'stamp',plan.film(593.11)+.42,-17,.5),
                 (X+'stamp',plan.film(913.07),-13,.6),
                 (X+'stamp',plan.film(917.67),-13,.6),
                 (X+'stamp',plan.film(925.27),-13,.6),
                 (X+'stamp',plan.film(930.57),-13,.6),
                 (X+'hit',plan.film(62.62),-12,0),            # creative: "Foul." in the silence
                 (X+'swish',plan.film(129.02),-15,0),         # the 42 drops through the net
                 (X+'buzzer',plan.film(160.04),-15,1.2),      # "like he'd hit a game winner": the game-winner horn, on a free throw
                 (X+'whoosh',plan.film(176.00),-18,0),        # the case flips
                 (X+'REVSWISH',plan.film(252.47),-14,0),      # Run it back: the tape rewinds
                 *[(X+'whoosh',T-.12,-21,0) for T in (91.700,102.900,237.033,242.133,722.300,738.967,740.867,1060.900,1064.100,1081.700,1093.000)],   # a low whoosh under each whip pan
                 (X+'hit',plan.film(616.11),-14,0),(X+'hit',plan.film(805.23),-15,0),   # the 45 lands; the 55 lands on Arenas's board
                 (X+'REVSWISH',plan.film(611.00),-12,0),(X+'REVSWISH',plan.film(612.10),-14,0),   # note 46: Start four games earlier, the tape rewinds
                 (X+'hit',plan.film(553.22),-14,0),           # "...who got conned."
                 (X+'whoosh',plan.film(554.10),-20,0),        # Ten weeks later, a Clipper
                 (X+'hit',plan.film(794.71),-14,0),          # "a defense nobody expected"
                 # batch 2 (new real recordings: media/sfx/SOURCES.txt)
                 (X+'ooh',plan.film(256.80),-13,0),           # "One, two, three." the crowd sees the third step
                 (X+'riser',plan.film(279.76)-1.8,-18,0),     # "A few weeks later," -> "a surprise witness" (Curry)
                 (X+'hit',plan.film(357.44),-15,0),           # "was absurd."
                 (X+'riser',plan.ins_start(367.2)-1.8,-18,0), # into the Jordan clip
                 (X+'hit',plan.film(414.14),-13,0),           # TRADED.
                 (X+'hit',plan.film(446.46),-14,0),(X+'hit',plan.film(446.78),-12,0),   # TRADED. AGAIN.
                 (X+'scratch',plan.film(510.40)-.05,-12,0),   # "Then the man who built his career became the villain"
                 (X+'riser',plan.film(593.11)-1.8,-19,0),     # "the tape gets tested in May." -> Charge 4
                 (X+'aww',plan.film(601.20),-14,0),           # "zero points."
                 (X+'hit',plan.film(663.71),-14,0),           # "based God curse."
                 (X+'ooh',plan.film(711.30),-14,0),           # "ahead of Jokic, Bird, and LeBron"
                 (X+'riser',plan.film(753.55)-1.8,-19,0),     # "watch one possession." -> Denver
                 (X+'scratch',plan.film(812.67)-.05,-12,0),   # "So the defense's own witness handed the prosecution an exhibit."
                 (X+'hit',plan.film(833.95),-12,0),           # "2026 punched a hole in the theory"
                 (X+'scratch',plan.film(862.03)-.05,-12,0),   # "Then the Knicks swept them."
                 (X+'trombone',plan.film(863.40),-21,0),      #   ...and the sad trombone under the numbers
                 (X+'hit',plan.film(908.85),-15,0)]:          # "The other one is LeBron James."    # charge cards and verdict strips (sb, 2026-12-31)        # the Hezonja snap, back again
    x=(rd(X+'whoosh.mp3')[::-1].copy() if f.endswith('REVSWISH') else rd(f+'.mp3'))*10**(v/20)
    if d: x=fade(x[:int(d*SR)].copy(),.02,.3)
    put(x,at)
out=out[:int(plan.DUR*SR)]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_f32le',R+'/audio/raw.wav'],input=out.tobytes(),check=True)
subprocess.run([sys.executable,'C:/Users/owner/G/sheroski/tools/level.py',R+'/audio/raw.wav',R+'/audio/mix.wav','-14','-1.8'],check=True)
print(subprocess.run(f'ffmpeg -hide_banner -i "{R}/audio/mix.wav" -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr[-300:])
