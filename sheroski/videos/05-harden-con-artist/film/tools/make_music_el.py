"""Sheroski 05 music cues with ElevenLabs Music (sb 2026-12-31: different music for every section's energy). Cue sheet: music-cues.md in the repo.
Key from the ELEVENLABS_API_KEY user variable (never printed). Writes media/music/<name>.mp3, skips files that exist.  python -I tools/make_music_el.py [M1 M2 ...]"""
import json,os,sys,re,urllib.request,winreg
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(R,'media','music'); os.makedirs(OUT,exist_ok=True)
with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment') as h: KEY=re.sub(r'\s+','',winreg.QueryValueEx(h,'ELEVENLABS_API_KEY')[0])
TAIL=' Instrumental, no vocals, made to sit under a narrator: steady, no sudden drops, mixed clean.'
CUES={
 'M1':(39000,'Dark cinematic courtroom tension for a premium NBA documentary cold open: deep sub-bass pulse, ticking clock percussion, low strings, a riser climbing the whole length to one hard hit at the very end.'),
 'M2':(87000,'Suspense build for a basketball replay breakdown: muted heartbeat kick, tight hi-hat ticks, rising string tremolo, anticipation building steadily like a held breath, modern sports broadcast production.'),
 'M3':(116000,'Mischievous playful groove: plucked pizzicato strings, bouncy upright bass, light swung drums, sneaky and funny, like a con artist getting away with it, medium tempo.'),
 'M4':(48000,'Investigative documentary underscore: low piano ostinato, cold synth pads, slow steady pulse, serious and suspicious, like evidence being read in a courtroom.'),
 'M5':(96000,'Slick heist groove for a basketball documentary: muted guitar riff, punchy modern drums, deep round bass, clever and confident, steady mid tempo.'),
 'M6':(138000,'Confident Houston hip-hop for an NBA documentary about an MVP season: hard boom-bap drums, heavy 808 bass, chopped soul sample feel, head-nod 90 BPM, pure swagger.'),
 'M7a':(113000,'Moody modern trap ballad: soft 808s, airy pads, sparse piano, restless and uncertain, a superstar drifting between teams.'),
 'M7b':(123000,'Tense dark R&B trap underscore: plucked synth, low strings, sharp hi-hats, rising tension and bitterness, a relationship falling apart.'),
 'M8':(160000,'Heavy somber pressure for an NBA documentary about losing big games: slow cinematic drums, dark cello, low brass swells, serious and weighty, steady tempo.'),
 'M9':(134000,'Focused analytical build for a basketball film-room breakdown: clean electronic pulse, ticking percussion, soft synth arpeggio, concentration building steadily toward one key play.'),
 'M10':(133000,'Hopeful rising sports underscore that turns: bright drums and strings lifting with momentum for the first two thirds, then thinning out to something hollow and quiet at the end.'),
 'M11':(36000,'Inspiring fast career montage for a hall of fame resume: driving drums, bold brass, soaring strings, triumphant and quick.'),
 'M12':(29000,'Courtroom verdict tension: low pulsing strings, deep drum hits on a slow steady grid, suspense building to a confident resolution.'),
 'M13':(45000,'Reflective emotional piano with soft strings, bittersweet and thoughtful, an open ending that leaves a question hanging.'),
}
only=sys.argv[1:]
for n,(ms,p) in CUES.items():
    if only and n not in only: continue
    f=os.path.join(OUT,n+'.mp3')
    if os.path.exists(f): print('exists',n); continue
    req=urllib.request.Request('https://api.elevenlabs.io/v1/music',data=json.dumps({'prompt':p+TAIL,'music_length_ms':ms,'force_instrumental':True}).encode(),headers={'xi-api-key':KEY,'Content-Type':'application/json','Accept':'audio/mpeg'})
    try:
        with urllib.request.urlopen(req,timeout=400) as r: open(f,'wb').write(r.read()); print('made',n,round(ms/1000),'s')
    except urllib.error.HTTPError as e: print('FAILED',n,e.code,e.read()[:300].decode('utf8','replace'))
    except Exception as e: print('FAILED',n,type(e).__name__,'(may have been charged; not retried)')
