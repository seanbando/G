"""Picture track. python -I tools/cuts.py -> render/segs/*.mp4, media/pic-NN.mp4, data/picture.js, data/shots.js
Row: (VO second the shot starts, source, in-second, {r speed, z zoom, x/y crop centre 0..1, freeze, blur, frame, img/ph/mark for the page}).
A shot runs until the next one starts (in film seconds), so a freeze runs straight through the hold after it."""
import subprocess,os,json,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from plan import R,S,INS,film,ins_start,DUR,VO_END
S=dict(S,cur='C:/Users/owner/Downloads/The Man on Trial for Making Basketball Unfair ( Steph Curry ).mp4')
SH=[ # ---------------- cold open
 (0.0,'co1',0.5,{}),                                   # James Harden might be the greatest con artist in NBA history
 (2.3,'co1',33.0,{'z':1.1,'y':.3}),
 (4.40,'cur',9.0,{'flash':1}),                         # In Curry's trial (the Curry episode's ON TRIAL)
 (5.75,'cur',1211.1,{'z':1.18,'x':1,'y':1}),           # the defense called his name: the 2009 draft photo from that episode, tag cropped off
 (7.30,'r01',126.0,{'z':1.15,'x':.5,'y':.2}),          # Today, he's the defendant
 (9.20,'co1',21.0,{}),                                 # He faces four charges
 (11.20,'r07',13.5,{}),                                # the referees
 (12.90,'co1',3.0,{}),                                 # the defenders
 (14.55,'r03',15.0,{}),                                # four different franchises
 (16.30,'r15b',20.0,{'z':1.1,'y':.3}),                 # himself
 (18.90,'d3',1.0,{'blur':1}),                          # a step-back the refs later admitted was a travel
 (22.90,'black',0,{'img':'r13','blur':1}),             # a report from his own team
 (26.70,'black',0,{'img':'morey','blur':1}),           # a GM who traded for him twice
 (33.30,'r01',156.0,{}),                               # You're the jury. Court's in session.
 # ---------------- Charge 1 (after the title insert)
 (35.30,'r01',6.0,{}),                                 # Exhibit one is a single possession
 (41.00,'r01',48.0,{}),                                # January 30th, 2018, Houston against Orlando
 (45.00,'r01',170.9,{}),                               # sitting on 56
 (47.45,'r01',173.0,{}),                               # Hezonja closes out on him behind the arc
 (50.70,'r01',188.686,{'r':.52}),                        # rocks him, steps back, rises, Hezonja comes flying in
 (55.15,'r01',177.134,{'freeze':1,'snap':1,'z':1.45,'x':0,'y':1}), # SNAP on the contact: live angle, punched in (Hezonja's body into Harden). Make your call (+3 s hold)
 (60.90,'r01',176.9,{}),                               # The referee made his. Foul.
 (63.60,'r01',192.45,{}),                              # Harden drains the three (baseline replay, ball through the net)
 (64.75,'r01b',2926.0,{}),                              # hits the free throw
 (65.70,'r01',183.5,{}),                               # the four-point play
 (68.20,'r01',228.0,{}),                               # 60 / 10 / 11 (the broadcast's own record graphic)
 (72.00,'r01',201.0,{}),                               # the first 60-point triple-double in NBA history
 (74.60,'r01b',2905.0,{}),                            # 18 free throws that night: Harden at the line (full game, 3rd quarter)
 (76.80,'r01b',2908.9,{}),                            # and missed one: the make, from the wide angle
 (78.00,'r03b',9.0,{}),                                # seven years later he was still the best at it
 (81.00,'r03b',80.6,{}),                              # after the 2025 All-Star break (50 vs Pistons, Mar 5 2025): the iso three, through the net
 (86.30,'r03b',76.6,{}),                              # no other player drew more than 11: Harden walking it off by the fans
 (89.20,'r01',190.0,{'r':.45}),                        # None of that was an accident
 (91.30,'black',0,{'img':'r5'}),                       # Bickerstaff, assistant in Houston
 (96.20,'h13',19.0,{}),                                # May 2026, his Pistons trying to survive Harden
 (100.0,'h13',72.0,{}),
 (102.0,'c2',6.0,{}),                                  # he told reporters
 (104.20,'r06',134.0,{}),                              # The league had noticed long before that
 (106.70,'black',0,{'img':'r6w'}),                     # a flopping warning (SI, Nov 7, 2013)
 (109.60,'r07',10.5,{}),                               # a week later: the flop on Griffin
 (111.20,'black',0,{'img':'r8'}),                      # fined $5,000 (SI, Nov 11, 2013)
 (113.60,'r07',12.1,{}),                               # the first player fined for flopping that season
 (115.80,'r07',16.4,{}),                               # He said he'd appeal
 (116.75,'r09',80.0,{'z':1.2,'y':0}),                 # The fans noticed too
 (118.90,'r09',300.0,{'z':1.2,'y':0}),                # a guy sitting courtside
 (122.00,'c3',4.0,{'z':1.2,'y':0}),
 (125.40,'c3',25.5,{'z':1.2,'y':0}),                  # Harden walked over and argued his case
 (126.85,'c3',26.95,{'z':1.2,'y':0,'freeze':1,'snap':1}), # SNAP: Harden standing over the fan, arm out, the fan yelling up at him
 (128.30,'r09',320.4,{'z':1.2,'y':0}),                # then went back out and scored 42
 (130.30,'c4',628.0,{}),                               # Gilbert Arenas tried to give Harden a compliment
 (137.55,'black',0,{'img':'r10'}),                     # August 2021 (to be swapped for the CBS Harden Rule capture)
 (143.50,'c7',18.9,{}),                                # the leans and hooks and flails (Nets at Bulls, Nov 2021: the cut-through the call let go)
 (148.30,'co1',90.0,{}),                               # Reporters nicknamed it the Harden Rule (the moves it was named for)
 (155.25,'c6o',10.0,{'frame':1}),                      # Then reporters put the question to Harden himself
 (157.95,'f06',492.0,{}),                              # The free throws dried up: Harden alone at the line, close up
 (160.65,'c7',0.0,{'r':.32}),                          # when a ref finally gave him one (runs straight into CLIP 7)
 (164.15,'c7',12.6,{'freeze':1}),                      # Objection.
 (165.30,'black',0,{'img':'r10'}),                     # The rulebook never changed
 (167.00,'r15b',97.8,{'z':1.1,'y':.2}),                # changes to interpretations: Harden and the refs (ends before TNT's Western Finals wipe at 102.9)
 (171.90,'r15b',33.0,{}),
 (173.50,'co1',63.0,{}),                               # For years Harden did something legal
 (175.90,'co1',81.0,{}),
 (178.60,'r15',5.0,{}),                                # Then the case flips
 (180.60,'r15b',55.0,{'z':1.1,'y':.3}),                # his own front office
 (185.30,'black',0,{'img':'morey'}),                   # Daryl Morey
 (190.00,'r15',249.5,{}),                               # Game 7 of the 2018 West Finals
 (192.90,'black',0,{'img':'r13'}),                     # the Rockets built a report (ESPN headline and date)
 (194.40,'r15b',143.0,{}),                             # 81 potential missed calls: Harden hit and on the floor, no whistle
 (198.80,'black',0,{'img':'r13'}),                     # 18.6 points by their math
 (201.60,'black',0,{'img':'r13'}),                     # Referees likely changed the NBA champion
 (204.40,'r15',258.0,{}),                              # the champion: the Warriors celebrate Game 7
 (206.10,'black',0,{'img':'r13'}),                     # never formally sent
 (208.60,'r15b',216.0,{}),                             # argued in meetings instead
 (211.80,'r15b',58.0,{}),                              # We do not agree with their methodology
 # ---------------- Charge 2 · the defenders
 (217.00,'d1',46.0,{}),                               # The whistle was one trick
 (219.60,'d1',50.0,{}),                               # defenders guarding him from places nobody had ever stood
 (223.80,'d1',62.0,{}),                               # Exhibit 2 is the step-back
 (227.70,'d1',90.0,{}),                               # the rule (referee leadership, All-Star Weekend 2019)
 (232.40,'d1',102.0,{}),                              # the gather, two steps, stepping backwards counts
 (239.80,'d1',54.0,{'r':.6}),                         # Here's a normal one: gather, one, two, shot. Legal.
 (248.40,'d03',4.6,{}),                               # December 2018, Utah in Houston, final minute. Watch his feet.
 (255.30,'d03',11.0,{'freeze':1}),                    # Is this legal? (+2 s hold)
 (255.72,'d03',12.0,{'r':.65}),                       # Run it back: the gather, one, two, three
 (261.20,'d03',15.6,{'r':.3}),                              # The officials didn't call a travel
 (268.30,'black',0,{'img':'d5'}),                     # Iguodala tweeted at the referees' account
 (272.80,'black',0,{'img':'d6'}),                     # the refs answered him in public: "We missed this one"
 (277.70,'d1',130.0,{}),                               # the cleanest exhibit in the trial
 (282.10,'d07',24.0,{}),                              # A few weeks later, a surprise witness
 (287.30,'cur',9.0,{'flash':1}),                      # Steph Curry, our last defendant (his trial, back with a new meaning)
 (288.85,'d07',32.0,{}),                              # whistled for traveling on his own step-back against Sacramento
 (292.90,'d07',44.0,{}),                              # after the game
 (293.90,'d07',26.0,{}),                              # he had a theory about why
 (296.00,'d8b',19.0,{'z': 1.15, 'x': 1, 'y': 0}),                            # Defenders got desperate. March 2019, Milwaukee
 (299.50,'d8b',36.0,{'z':1.15,'x':1,'y':0,'r':.5}),                   # Bledsoe on Harden's left hip
 (302.60,'d8b',36.78,{'z':1.15,'x':1,'y':0,'freeze':1}),              # so close he was practically standing behind him
 (307.00,'d8b',28.0,{'z': 1.15, 'x': 1, 'y': 0}),                            # a man waiting in line at the grocery store
 (310.70,'d8b',120.0,{'z': 1.15, 'x': 1, 'y': 0}),                           # It also sort of worked: 22 for 56
 (317.30,'d8b',196.0,{'z': 1.15, 'x': 1, 'y': 0}),                           # OBJECTION. 32 and a half points
 (322.50,'d09',24.0,{}),                              # Some defenders tried to beat him at his own game (Smart, Defensive Player of the Year)
 (325.40,'d09',130.8,{}),                             # opening night 2022, Philly in Boston
 (328.70,'d09b',5.8,{}),                              # Harden drives
 (330.00,'d09b',7.1,{'r':.37,'z':1.4,'x':.3,'y':.55}),                        # Smart slides back hunting a charge, Harden stops, Smart crashes and keeps sliding
 (338.80,'d09b',9.6,{'freeze':1,'z':1.4,'x':.3,'y':.55}),                     # Two of the league's best actors won possession (Smart on the floor, Harden holding the ball)
 (342.50,'d09b',10.3,{'r':.8}),                        # nobody won the scene: the airball and the Celtics rebound (same possession; the line says "later that half")
 (348.10,'c9',20.0,{}),                               # October 2019, the crackdown; D'Antoni asked about the step-back
 (357.96,'c10',120.0,{}),                             # The next day, Harden gave his own review
 (360.70,'d10b',30.5,{}),                             # The defense's tape from the season before was absurd
 (364.10,'d10b',51.5,{}),                             # 36.1 a game
 (367.10,'d10b',54.0,{}),                             # the most since Michael Jordan
 (370.10,'d1',178.0,{}),                              # 37 in 1986-87
 (372.40,'d10b',93.0,{}),                             # 30 or more in 32 straight games
 (376.00,'d10b',108.0,{}),                            # a run only Wilt Chamberlain ever topped
 (378.70,'d1',186.0,{}),                              # his step-back threes: 1.20 a shot
 (382.50,'d1',222.0,{}),                              # better than the Warriors' league-leading 1.15
 (385.80,'c11',28.0,{}),                              # That November, Westbrook was asked what he thought
 (390.40,'d10b',96.0,{}),                             # the player four franchises believed they were getting
 (392.90,'d10b',117.5,{}),
 # ---------------- Charge 3 · the franchises
 (395.40,'p12a',30.0,{'flash':1}),                       # Four different franchises traded for James Harden: Brooklyn
 (396.80,'p12b',126.0,{'flash':1}),                      # Philadelphia
 (398.10,'r03',200.0,{'flash':1}),                       # the Clippers
 (399.30,'h12',50.0,{'flash':1}),                        # Cleveland; none of them read the scouting report
 (401.80,'f02',420.0,{}),                                 # trying to leave Houston: December 2020, late to camp
 (407.45,'c12w',2.0,{'frame':1}),                        # what is on tape is January 12, 2021
 (412.60,'black',0,{'img':'f3w'}),                       # two days later he was traded
 (414.80,'black',0,{'img':'f3c'}),                       # Brooklyn wanted a superteam: Harden, Durant, Irving
 (418.20,'p12a',200.0,{}),                               # a mountain of picks
 (421.80,'f05',6.0,{}),                                # 2021 playoffs, first minute of the second round (NBA's own upload, no watermark)
 (425.00,'f05',25.4,{'r':.6}),                         # the hamstring: he walks down the tunnel
 (427.70,'f06',300.0,{}),                                # Game 5: 5 points on 1 for 10
 (432.30,'f07',185.0,{}),                                # Game 7 in Brooklyn, 53 minutes
 (435.20,'f07',310.0,{}),                               # 22, 9, 9, an overtime loss
 (439.85,'f05',27.0,{'r':.5}),                         # only after the series: a grade two strain (the tunnel, alone)
 (445.00,'p12b',162.0,{}),                               # a year later, traded again
 (447.50,'black',0,{'img':'morey'}),                     # OBJECTION. one of the men who bought him was Daryl Morey
 (453.75,'black',0,{'img':'f8hm'}),                      # Morey traded for Harden in 2012
 (456.00,'black',0,{'img':'f9t','flash':1}),             # months after Sixth Man of the Year
 (457.90,'black',0,{'img':'f9l','flash':1}),             # and Olympic gold
 (459.60,'co1',110.0,{}),                                # eight years building a team around his step-backs
 (462.50,'d1',200.0,{}),                                 # and free throws
 (465.45,'black',0,{'img':'f8p'}),                       # if anybody knew what he was capable of, it was him
 (470.75,'black',0,{'img':'f10j'}),                      # February 2022, running the Sixers, he bought him again
 (474.80,'p12b',15.0,{}),                                # at first it looked like genius
 (477.90,'p12b',84.0,{}),                                # after their first game together
 (481.45,'f11',300.0,{}),                                # three months later, Miami knocked Philly out
 (484.20,'f11',400.0,{}),                                # Harden scored 11 in the closeout game
 (486.20,'f11',558.0,{}),                                # the same center got asked about him again
 (488.80,'h01a',100.0,{}),                               # turned down a $47 million option
 (493.10,'d09',186.0,{}),                                # so Philly could sign P.J. Tucker and Danuel House (runs through the quote)
 (498.30,'d09',404.0,{}),                                # the next season he led the league in assists
 (502.00,'c26',1.0,{'frame':1}),                         # Gilbert Arenas did the math on his podcast
 (510.05,'black',0,{'img':'f10p'}),                      # the man who built his career became the villain
 (514.55,'h01c',100.0,{}),                               # summer 2023: opted in, about $35.6 million, asked to be traded
 (519.00,'h01c',300.0,{}),                               # Philly kept him
 (523.40,'c16e',20.0,{}),                                # days later, an Adidas event in China
 (529.85,'black',0,{'img':'f14c'}),                      # fined $100,000; the players union challenged it (clean CBS capture)
 (537.90,'h01a',300.0,{}),                               # his side, as Shams Charania reported it
 (541.50,'black',0,{'img':'f14c'}),                      # Morey told him he'd trade him quickly; never proven
 (548.90,'c16e',2.0,{}),                                 # the man on trial for conning everybody said he got conned
 (553.80,'r03',260.0,{}),                                # ten weeks later he was a Clipper
 (556.00,'black',0,{'img':'f18'}),                       # then came Cleveland, this February, for Darius Garland
 (558.90,'h12',100.0,{}),                                # one of his first requests puzzled his new coach
 (563.00,'h12',300.0,{}),                                # walkthroughs in hotel ballrooms
 (566.90,'h12',500.0,{}),                                # a court taped on the carpet, players in slides
 (571.10,'h12',700.0,{}),                                # Kenny Atkinson was skeptical, then said it helped
 (576.60,'d1',98.0,{}),                                  # the prosecution: paid for the Houston Harden
 (582.10,'h12',800.0,{}),                                # the defense: a playmaker who'd take less money
 (589.25,'d1',260.0,{}),                                 # and they paid for the highlight tape anyway
 (591.55,'h07',100.0,{}),                                # the tape gets tested in May
 # ---------------- Charge 4 · himself
 (594.70,'h13',104.0,{}),                                # the victim might be Harden himself
 (599.85,'h01a',300.0,{}),                               # three games, three fourth quarters, zero points
 (603.85,'h01b',300.0,{}),                               # Boston 2023, games 5, 6 and 7
 (607.85,'h01c',536.0,{}),                               # 32 minutes of fourth quarter without a point (Harden on the bench, hand over his face)
 (612.25,'c17',400.0,{}),                                # OBJECTION. Game 1, Embiid out, Harden dropped 45 in Boston
 (620.05,'c18',0.0,{}),                                  # Game 4, back in Philly
 (624.20,'h01c',300.0,{}),                               # Game 7: 9 on 3 of 11
 (628.40,'h01c',430.0,{}),                               # a 24-point loss
 (631.70,'h01a',551.8,{}),                               # OBJECTION. Game 5, Philly won by 12 in Boston. Sustained.
 (638.30,'h01b',400.0,{}),                               # up three games to two, and they never won again
 (642.60,'c19',180.0,{}),                                # by Sunday night, Stephen A. had a suggestion
 (646.30,'h03',60.0,{}),                                 # the 2015 West Finals: 45 to keep Houston alive
 (650.90,'h03',118.0,{}),
 (654.60,'h04',36.0,{}),                                 # 13 turnovers, a playoff record
 (658.80,'h04',80.0,{}),                                 # afterwards called it unacceptable
 (661.20,'black',0,{'img':'h5b'}),                       # Lil B: the turnovers were his curse
 (666.70,'black',0,{'img':'h5c'}),                       # he offered to lift it
 (669.10,'h06',12.0,{}),                                 # 2018, Game 7 against Golden State
 (672.50,'h06',40.0,{}),                                 # 27 threes in a row
 (677.50,'h06',34.0,{}),                                 # OBJECTION. 32 that night, Chris Paul out hurt
 (682.00,'h07',100.0,{}),                                # 2025: 7 points in a Game 7 in Denver
 (686.20,'h07',300.0,{}),
 (689.20,'black',0,{'img':'t1'}),                        # the first player to lose a Game 7 with four teams (StatMuse)
 (694.20,'black',0,{'img':'h8'}),                        # the defense calls a reporter: Haberstroh
 (700.20,'h07',150.0,{}),                                # every player since 1983-84 with five Game 7s
 (708.00,'h07',400.0,{}),                                # 1st in steals, 4th in assists, Duncan in blocks
 (716.60,'h07',500.0,{}),                                # scoring down about 8 percent
 (724.30,'r01',177.134,{'freeze':1,'snap':1,'z':1.45,'x':0,'y':1}), # back to charge one: the Hezonja contact, frozen again
 (729.80,'h07',600.0,{}),                                # .433 a game, .29 in Game 7s
 (739.70,'h07',650.0,{}),                                # OBJECTION. Do the math
 (753.50,'h10',2170.0,{}),                               # stop counting whistles and watch one possession
 (757.10,'h10',2176.0,{'r':.77}),                        # Denver, Game 7, 2025: Westbrook parked on Harden's left hip
 (766.70,'d8b',36.78,{'z':1.15,'x':1,'y':0,'freeze':1,'flash':1}), # the Bledsoe spot (Bledsoe flashes back in)
 (767.50,'h10',2183.0,{'r':.5}),                         # Harden creates the space and goes up for the three-shot foul
 (770.90,'h10',2184.6,{'freeze':1}),                     # the referee keeps his whistle in his mouth
 (775.00,'h10',2185.0,{}),                               # Harden hits the floor, Gordon, Westbrook runs out
 (782.00,'h10',2192.0,{}),                               # gets fouled and goes to the line
 (782.60,'h10',2186.0,{'freeze':1}),                     # Harden never got back to box him out
 (787.10,'h10',2245.0,{}),                               # a one-possession game turned into a bigger one
 (796.45,'c21',0.0,{}),                                  # a defense nobody expected: Arenas
 (807.70,'c21',20.0,{}),                                 # 55 games, against 9, 8 and 4
 (816.70,'c25',3050.0,{}),                               # Harden has testified on this himself
 (828.50,'co1',30.0,{}),                                 # hunting the call that worked in January
 (833.40,'h07',700.0,{}),                                # and trusting it to show up in May
 (836.60,'h12',133.0,{}),                                # 2026 punched a hole in the theory
 (840.00,'h12',400.0,{}),                                # Game 7 against Toronto: 11 for 13 at the line
 (846.00,'h12',944.0,{}),                                # Cleveland won (the broadcast's own final, both logos)
 (848.40,'h12',300.0,{}),
 (854.20,'h13',20.0,{}),                                 # 30 in an overtime Game 5 against the Pistons
 (857.00,'h13',102.0,{}),                                # (his real stat line on the broadcast)
 (859.40,'h14',816.0,{}),                                # Game 7 in Detroit by 31
 (862.90,'h14',897.6,{}),                                # two Game 7 wins in two weeks (the broadcast's own graphic)
 (865.50,'h15',331.0,{}),                                # then the Knicks swept them
 (868.00,'h15',66.0,{}),                                 # 17.9 percent from three, 17 turnovers
 (872.70,'c22',300.0,{}),                                # Nightcap had already seen enough
 (876.00,'c23',190.0,{}),                                # after Game 4, Harden graded himself
 (878.70,'c24e',10.0,{}),                                # his co-star took his side
 (VO_END,'black',0,{'end':1})]
assert all(a[0]<=b[0] for a,b in zip(SH,SH[1:]))
SEG=R+'/render/segs'; fr=lambda t:round(t*30)
def rows():
    o=[]
    for i,(a,k,ss,op) in enumerate(SH):  # narration shots
        o.append([ins_start(a) if op.get('end') else film(a),k,ss,op,'n'])
    for a,i_,k,ss,d,op,x in INS:      # the clips themselves
        if not k and not (op.get('img') or op.get('ph')): continue   # holds and quiet pauses: the shot before runs through them
        o.append([ins_start(a),k or 'black',ss,dict(op,ins=i_),'i'])
    o.sort(key=lambda r:(r[0],r[4]=='n')); out=[]
    for j,r in enumerate(o): out.append(r+[(o[j+1][0] if j+1<len(o) else DUR)-r[0]])
    return out
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000','-an']
def seg(r):
    t0,k,ss,op,kind,d=r; n=fr(t0+d)-fr(t0); z=op.get('z',1); rr=op.get('r',1)
    if k=='black': i=['-f','lavfi','-i','color=black:s=1920x1080:r=30']; vf='null'
    else:
        i=['-ss',f'{ss:.3f}','-i',S[k]]; w,h=round(1920/z/2)*2,round(1080/z/2)*2
        cov="scale=1920:1080:force_original_aspect_ratio=increase:in_range=auto:out_range=tv,crop=1920:1080"
        if op.get('frame'): # square or narrow interview: whole picture at its own shape on a dark, softly lit room
            vf=f"setpts=(PTS-STARTPTS)/{rr},fps=30,split[a][b];[a]{cov},boxblur=40:3,eq=brightness=-0.32:saturation=.6[bg];[b]scale=-2:960:in_range=auto:out_range=tv[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1"
        else:
            vf=f"setpts=(PTS-STARTPTS)/{rr},fps=30,{cov},crop={w}:{h}:(iw-{w})*{op.get('x',.5)}:(ih-{h})*{op.get('y',.42)},scale=1920:1080:flags=lanczos,setsar=1"
        if op.get('freeze'): vf=vf.replace('fps=30,','fps=30,trim=end_frame=1,loop=loop=-1:size=1:start=0,setpts=N/30/TB,',1)
        if op.get('blur'): vf+=',boxblur=22:2,eq=brightness=-0.12'
    vf+=',format=yuv420p'
    p=f"{SEG}/{hashlib.md5(json.dumps([k,ss,vf,n]).encode()).hexdigest()[:14]}.mp4"
    if not os.path.exists(p):
        a=['ffmpeg','-v','error','-y',*i,'-filter_complex' if 'split' in vf else '-vf',vf,'-frames:v',str(n),'-r','30',*ENC,p]
        subprocess.run(a,check=True)
    return p,n
if __name__=='__main__':
    os.makedirs(SEG,exist_ok=True); RW=rows()
    with ThreadPoolExecutor(6) as ex: P=list(ex.map(seg,RW))
    # chunks of about a minute, cut on shot edges
    ch=[];cur=[];t=0
    for (p,n),r in zip(P,RW):
        cur.append((p,n,r));
        if sum(x[1] for x in cur)>=1650: ch.append(cur); cur=[]
    if cur: ch.append(cur)
    PIC=[]; a=0
    for j,c in enumerate(ch):
        L=R+f'/render/list{j}.txt'; open(L,'w').write(''.join(f"file '{p}'\n" for p,n,r in c)); o=R+f'/media/pic-{j:02d}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',L,'-c','copy',o],check=True); nn=sum(x[1] for x in c); PIC.append({'f':f'pic-{j:02d}.mp4','a':a/30,'b':(a+nn)/30}); a+=nn
    open(R+'/data/picture.js','w').write('window.PICTURE='+json.dumps(PIC)+';\n')
    open(R+'/data/shots.js','w').write('window.SHOTS='+json.dumps([{'t0':round(r[0],4),'d':round(r[5],4),'k':r[1],'ss':r[2],'o':r[3],'kind':r[4]} for r in RW])+';\n')
    print(len(RW),'shots',len(PIC),'chunks',a/30,'s of',DUR)
