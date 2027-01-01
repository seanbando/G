"""Sheroski 05 · The Greatest Con Artist in NBA History? One clock for picture, sound and type.
VO seconds = seconds in audio/vo-fixed.wav (the cue sheet's times). The narrator never talks over a clip:
at each insert the voiceover stops, the clip plays with its own sound, then the voiceover carries on.
python -I tools/plan.py  -> writes data/plan.js for the page."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H='C:/Users/owner/Videos/Sheroski Harden/'
S={ # sources by shot-list ID
 'c1':H+'CLIP01 usa today sports seriously harden 2023.mp4','c2':H+'_editpack/Video/CLIP-2.mp4','c3':H+'CLIP03 hoopjab drew league fan flopping.mp4',
 'c4':H+'CLIP04 gils arena harden still cooking.mp4','c6':H+'_editpack/Video/CLIP-6-Harden-bonus.mp4','c6o':H+'CLIP06 harden postgame nets lost to hornets 2021.mp4',
 'c7':H+'_editpack/Video/CLIP-7.mp4','co1':H+'CO-1 rockets every harden step back 2019-20.mp4','d3':H+'_editpack/Video/D-3.mp4',
 'r01':H+'R-01 nba harden 60 vs magic 2018.mp4','r03':H+'R-03 clippers best of harden 24-25.mp4','r06':H+'R-06d harden vs blazers 2013-11-05 720p.mp4',
 'r07':H+'R-07c harden flop on griffin 2013-11-09 720p.mp4','r09':H+'R-09 hoopjab harden drew league 42 pts.mp4','r15':H+'R-15 nba warriors win game 7 2018 wcf.mp4',
 'r15b':H+'R-15b rockets missed foul calls game 7 2018.mp4','h13':H+'H-13 nba harden 30 vs pistons game 5 2026.mp4','f06':H+'F-06 nba bucks at nets june 15 2021.mp4','r03b':H+'R-03b nba harden 50 vs pistons mar 5 2025.mp4','r01b':H+'R-01b nba harden 60 vs magic 2018 FULL GAME.mp4',
 'd1':H+'D-1 harden step backs 2018-19.mp4','f05':H+'F-05 nba bucks at nets june 5 2021.mp4','f07':H+'F-07 nba bucks at nets game 7 june 19 2021.mp4','h01b':H+'H-01b nba celtics at 76ers game 6 2023.mp4','h03':H+'H-03 nba harden 45 game 4 2015.mp4','h04':H+'H-04 harden 13 turnovers game 5 2015.mp4','h06':H+'H-06 espn all 27 missed threes game 7 2018.mp4',
 'h10':H+'H-10 clippers at nuggets game 7 2025 FULL GAME.mp4','h14':H+'H-14 nba cavaliers at pistons game 7 2026.mp4','h15':H+'H-15 nba extended knicks at cavaliers game 4 2026.mp4',
 'h12b':H+'dl-h12b/H-12b courtvision harden game 7 raptors 2026.mp4',
 'v01':H+'V-01 nba harden wins 2018 mvp.mp4','v02':H+'V-02 nba 75 team ceremony.mp4','v03':H+'V-03 espn harden passes shaq 9th.mp4','v04':H+'V-04 nba harden passes isiah thomas assists dec 2026.mp4',
 'c17':H+'CLIP17 nba 76ers at celtics game 1 2023.mp4','c18':H+'CLIP18 nba overtime ending celtics 76ers game 4 2023.mp4','c19':H+'CLIP19 espn stephen a harden shave beard sportscenter.mp4',
 'c21':H+'CLIP21 gils arena defends harden playoff failure.mp4','c22':H+'CLIP22 nightcap unc iso joe call harden trash.mp4','c23':H+'CLIP23 harden postgame after knicks sweep.mp4',
 'c24e':H+'_editpack/Video/CLIP-24.mp4','c25':H+'CLIP25 earn your leisure harden first podcast.mp4','d03':H+'D-03 harden double step back rubio.mp4','d07':H+'D-07 curry travel imitates harden kings 1-5-19.mp4',
 'd8b':H+'D-08b bledsoe behind the back defense harden.mp4','d09':H+'D-09 nba 76ers at celtics oct 18 2022.mp4','d09b':H+'D-09b harden makes smart fall then airballs.mp4','d10b':H+'D-10b espn harden 30 for 30 streak.mp4',
 'c8':H+'_editpack/Video/CLIP-8.mp4','c9':H+'CLIP09 espn dantoni traveling 2019 camp.mp4','c10':H+'CLIP10 houston roundball harden camp 2019-09-29.mp4','c11':H+'CLIP11 westbrook its not normal.mp4','w1':H+'_witnesses/W-1 curry postgame kings 2019-01-05.mp4','w2':H+'_witnesses/W-2 jordan paris press conference 2020.mp4',
 'f02':H+'F-02 nba spurs at rockets dec 15 2020.mp4','f05b':H+'F-05b harden hamstring game 1 2021.mp4','f07b':H+'F-07b nba final 4 min and ot game 7 bucks nets.mp4',
 'f11':H+'F-11 nba heat at 76ers may 12 2022.mp4','p12a':'C:/Users/owner/Downloads/dumbest-decisions/P12-A3 Clippers at Nets Feb 2021 big three 720p.mp4','p12b':'C:/Users/owner/Downloads/dumbest-decisions/P12-B Harden 76ers debut 1080p.mp4',
 'h01a':H+'H-01a nba 76ers at celtics game 5 2023.mp4','h01c':H+'H-01c nba 76ers at celtics game 7 2023.mp4','h07':H+'H-07 nba clippers at nuggets game 7 2025.mp4','h12':H+'H-12 nba raptors at cavaliers game 7 2026.mp4',
 'c12w':H+'CLIP12 harden it cant be fixed postgame.mp4','c12':H+'_editpack/Video/CLIP-12.mp4','c13':H+'CLIP13 nbcsp harden embiid react minneapolis debut.mp4','c14':H+'CLIP14 embiid everybody expected houston harden.mp4',
 'c16':H+'CLIP16 harden morey is a liar.mp4','c16e':H+'_editpack/Video/CLIP-16.mp4','c26':H+'_editpack/Video/CLIP-26.mp4'}
VO_END=975.72          # this pass: cold open and all four charges (the closing argument starts at VO 14:41.7)
# (VO second the clip follows, id, source, in-second, seconds, picture options, sound) · every one sits after a finished sentence
INS=[(0.00,   'CLIP 1','c1', 0.05, 2.55,{},{}),                         # "Are you calling me a flopper?" before the first word
 # the rapid-fire open (sb, 2026-12-31): after "flopper?", real voices and real plays, about a second each, a flash on every cut, before the narrator's first word
 (0.001,'HOOK r01','r01',190.90,1.50,{'z':1.0,'flash':1},{'crowd':1}),   # the four-point play: release, the ball in, the building
 (0.002,'HOOK c2','c2',13.80,1.56,{'z':1.0,'flash':1},{}),            # Bickerstaff: "he would foul bait me"
 (0.003,'HOOK c4','c4',644.64,1.62,{'z':1.0,'flash':1},{}),           # Arenas: "he's a master baiter"
 (0.004,'HOOK d03','d03',10.00,1.30,{'flash':1},{'crowd':1}),         # the double step-back over Utah, live
 (0.005,'HOOK c6','c6',14.78,0.86,{'frame':1,'flash':1},{}),           # Harden: "just call the foul"
 (0.006,'HOOK c19','c19',197.58,1.90,{'z':1.0,'flash':1},{}),         # Stephen A.: "he should actually shave his beard"
 (0.007,'HOOK c16','c16',0.00,1.80,{'z':1.0,'flash':1},{}),           # Harden: "Daryl Morey is a liar"
 (35.37,'TITLE','co1',42.0, 3.60,{'z':1.0},{'crowd':1}),              # gavel, logo, title (sound: the building)
 (60.47,'HOLD', None, 0,    1.60,{},{'mute':1}),                      # 3 s of silence after "Make your call" (the freeze shot runs through it)
 (104.20,'CLIP 2','c2',13.40,12.15,{'z':1.0},{}),                     # Bickerstaff: "he would foul bait me ... even just playing one on one versus me"
 (125.33,'CLIP 3','c3',11.90, 9.10,{'z':1.2,'y':0},{}),              # the Drew League fan
 (137.48,'CLIP 4','c4',642.40,7.50,{'z':1.0},{}),                     # Arenas: "he's a master baiter, dammit" + the room
 (154.57,'CLIP 6','c6', 0.00,15.55,{'frame':1},{}),                   # the poster-boy question, "Yeah, for sure ... just call the foul"
 (160.65,'CLIP 7','c7', 1.10, 9.05,{'z':1.0},{}),                     # the call, the celebration, "thank you Lord, I have a whistle" (trimmed, sb)
 (252.45,'HOLD2',None,0,  2.00,{},{'mute':1}),                      # 2 s of silence after "Is this legal?" (the freeze runs through it, a clock ticks)
 (291.99,'CLIP 8','w1',94.20,12.75,{'z':1.0},{}),                    # Curry (original postgame): the 13-on-your-jersey question, "I tried it myself... they knew it was somebody different, so they called it"
 (367.20,'JORDAN','w2',1303.40,11.35,{'z':1.0},{}),                 # Jordan, Paris 2020: "what you're seeing with James Harden is the same... he's perfected to a point where the results are starting to show"
 (352.10,'CLIP 9','c9',53.00, 5.15,{'z':1.0},{}),                     # D'Antoni: "they made a point to tell every head coach... it's not traveling"
 (354.77,'CLIP 10','c10',133.50,11.70,{'z':1.0},{}),                  # Harden: "I'm tired of hearing that travel... embrace it... it's gonna be here forever"
 (384.48,'CLIP 11','c11',33.80, 9.00,{'z':1.0},{}),                   # Westbrook: "it's not normal because there's nobody else that can do it"
 (412.70,'CLIP 12','c12', 0.00,12.20,{'z':1.0},{}),                   # Harden: "this situation is crazy... something that I don't think can be fixed. So yeah, thanks." and the walk-out
 (481.52,'CLIP 13','c13',248.60,10.20,{'z':1.0},{}),                  # Embiid: "I've never had it really at any point in my career, to that level... someone else that can attract double teams"
 (488.75,'CLIP 14','c14', 6.80,11.85,{'z':1.0},{}),                   # Embiid: "everybody expected the Houston James Harden, but that's not who he is anymore. He's more of a playmaker."
 (498.17,'QUOTE 15','c13',258.90,3.60,{'z':1.75,'x':.72,'y':.25,'freeze':1},{'quiet':1}),                    # no video of him saying it: Harden alone, frozen (Embiid was talking in the wide), his words in the quote type
 # CLIP 26 (Arenas, $150M) cut: third Gil's Arena clip, and its line has no picture of its own
 #(509.92,'CLIP 26','c26',17.00,13.10,{'frame':1},{}),                 # Arenas: "it's been at least 150 million that he's left on the table trying to win the championship" (his estimate)
 (529.72,'CLIP 16','c16', 0.00, 6.40,{'z':1.0},{}),                   # Harden: "Daryl Morey is a liar, and I will never be a part of an organization that he's a part of."
 (529.73,'T7','black',0, 2.20,{'img':'t7'},{'quiet':1}),              # Kyrie's real reply under Woj's tweet, read in silence
 (618.35,'CLIP 17','c17',535.50,10.20,{'z':1.0},{}),                 # Game 1 2023: "Harden's got forty-five! Time out, Boston!"
 (622.89,'CLIP 18','c18',230.80,11.20,{'z':1.0},{}),                 # Game 4 2023 overtime: out to Harden for the three
 (644.21,'CLIP 19','c19',193.40,10.40,{'z':1.0},{}),                 # Stephen A.: "so awful, so bad, he should actually shave his beard so he could hide his identity"
 (812.37,'CLIP 21','c21', 7.10,11.70,{'z':1.0},{}),                  # Arenas: "you know what you're looking for to paint the picture you want to paint"
 (824.13,'CLIP 25','c25',3078.10,15.20,{'z':1.0},{}),                # Harden: "long story short, it's for nothing. I lost a lot of money and I lost a lot of swagger"
 (871.56,'CLIP 22','c22',327.70,10.80,{'z':1.0},{}),                 # Nightcap: six turnovers, five buckets, "the sixth game in which he's had more turnovers than buckets"
 (874.28,'CLIP 23','c23',200.30, 6.20,{'z':1.0},{}),                 # Harden: "I think I did pretty good... I don't grade myself off shot making"
 (877.08,'CLIP 24','c24e',29.20,19.80,{'z':1.0},{}),                 # Mitchell: "I think we ignore leadership by him... the human... the empowerment"
 # breathers (sb, 2026-12-31: "let certain moments breathe to land harder"): the narrator stops, the real broadcast plays with its own sound
 (202.95,'AIR 1','r15',241.60,9.40,{'z':1.0},{}),                    # 2018 Game 7 call: "This crowd has stunned... the 65-win Rockets..."
 #(610.69,'AIR 2','h01c',527.60,10.40,{'z':1.0},{}),   # cut (sb: the objection after it came too late)                  # 2023 Game 7 call: "...the MVP... They've fallen short, not closed out"
 (674.90,'AIR 5','h06',155.00,7.10,{'z':1.0},{}),                   # 2018 Game 7 call during the 27 misses: "Cannot find the range. Is there a point... where you stop shooting?"
 (691.34,'AIR 3','h07',646.40,9.20,{'z':1.0},{}),                    # 2025 Game 7 call: "Christie got it. Denver dominates Game 7, on to the second round"
 (778.22,'AIR 4','h10',2184.30,9.40,{'z':1.0},{}),                   # the film-room play at full speed with the real call: "step-back... off... Westbrook... to the line"
 (322.40,'BREATH 1',None,0,0.30,{},{'quiet':1}),          # sb note 29: a beat after 'Opening night,' so the line doesn't rush
 (323.30,'BREATH 2',None,0,0.20,{},{'quiet':1}),          # and after '2022,'
 (389.34,'BREATH 3',None,0,0.60,{},{'quiet':1}),          # sb: the CTA came in rushed: a beat before 'If you're still on this jury'
 (393.70,'BREATH 4',None,0,0.50,{},{'quiet':1}),          # and SUBSCRIBE holds a little longer before Charge 3
 (753.14,'BREATH 5',None,0,0.60,{},{'quiet':1}),          # sb: 'Denver' came in rushed right after 'one possession.'
 (VO_END,'END',None,0,15.0,{},{'quiet':1})]   # 15 s end card for YouTube's end-screen elements, the closing music under it
INS.sort(key=lambda i:i[0])   # the mix walks the inserts in VO order
SKIP=[(502.12,510.37),(559.56,576.74),(787.68,792.12)]   # + Arenas's $150M setup (CLIP 26 cut), the ballroom story and its callback (no real footage of it)   # also: "Harden's old teammate Patrick Beverley said it on his podcast" (CLIP 20 has no video)  # VO left out: "A few games into that season, his own coach stepped up to a microphone." (CLIP 5 missing; CLIP 6's question covers it)
def _sk(t): return sum(b-a for a,b in SKIP if b<=t)+sum(t-a for a,b in SKIP if a<t<b)
def ins_start(a): return a+sum(i[4] for i in INS if i[0]<a)-_sk(a)          # film second an insert at VO a starts
def film(t): return t+sum(i[4] for i in INS if i[0]<=t)-_sk(t)               # film second of VO second t (after any insert at t)
DUR=round((VO_END+sum(i[4] for i in INS)-_sk(VO_END))*30)/30
W=json.load(open('C:/Users/owner/G/sheroski/videos/05-harden-con-artist/words-clean.json'))
CUT=(407.42,412.80); W=[[g,w,a-(CUT[1]-CUT[0]) if a>CUT[1] else a,b-(CUT[1]-CUT[0]) if a>CUT[1] else b] for g,w,a,b in W if not (CUT[0]<a<CUT[1])]
if __name__=='__main__':
    open(R+'/data/plan.js','w').write('window.PLAN='+json.dumps({'DUR':DUR,'INS':[[ins_start(a),i,d] for a,i,k,s,d,o,x in INS],'VOINS':[[a,d] for a,i,k,s,d,o,x in INS]+[[b,-(b-a)] for a,b in SKIP],
        'WORDS':[[w,round(a,3),round(b,3)] for g,w,a,b in W if a<VO_END+1]})+';\n'); print('DUR',DUR)
