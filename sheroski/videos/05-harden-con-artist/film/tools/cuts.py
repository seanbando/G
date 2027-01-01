"""Picture track. python -I tools/cuts.py -> render/segs/*.mp4, media/pic-NN.mp4, data/picture.js, data/shots.js
Row: (VO second the shot starts, source, in-second, {r speed, z zoom, x/y crop centre 0..1, freeze, blur, frame, img/ph/mark for the page}).
A shot runs until the next one starts (in film seconds), so a freeze runs straight through the hold after it."""
import subprocess,os,json,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from plan import R,S,INS,film,ins_start,DUR,VO_END
S=dict(S,cur='C:/Users/owner/Downloads/The Man on Trial for Making Basketball Unfair ( Steph Curry ).mp4')
SH=[ # ---------------- cold open
 (0.00,'co1',0.5,{}),                                   # James Harden might be the greatest con artist in NBA history
 (2.30,'co1',33.0,{'z':1.1,'y':.3}),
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
 (35.38,'r01',6.0,{}),                                 # Exhibit one is a single possession
 (41.00,'r01',48.0,{}),                                # January 30th, 2018, Houston against Orlando
 (45.00,'r01',170.9,{}),                               # sitting on 56
 (47.45,'r01',173.0,{}),                               # Hezonja closes out on him behind the arc
 (50.70,'r01',188.686,{'r':.52}),                        # rocks him, steps back, rises, Hezonja comes flying in
 (55.15,'r01',177.134,{'freeze':1,'snap':1,'z':1.45,'x':0,'y':1,'pop':[(560,60,1240,1080)]}), # SNAP on the contact: live angle, punched in (Hezonja's body into Harden). Make your call (+3 s hold)
 (60.90,'r01',176.9,{}),                               # The referee made his. Foul.
 (63.60,'r01',191.0,{'r':1.3}),                              # Harden drains the three (baseline replay, ball through the net)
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
 (100.00,'h13',72.0,{}),
 (102.00,'c2',6.0,{}),                                  # he told reporters
 (104.20,'r06',134.0,{}),                              # The league had noticed long before that
 (106.81,'black',0,{'img':'r6w'}),                     # a flopping warning (SI, Nov 7, 2013)
 (109.57,'r07',10.5,{}),                               # a week later: the flop on Griffin
 (111.34,'black',0,{'img':'r8'}),                      # fined $5,000 (SI, Nov 11, 2013)
 (113.69,'r07',12.1,{}),                               # the first player fined for flopping that season
 (115.79,'r07',16.4,{}),                               # He said he'd appeal
 (116.69,'r09',80.0,{'z':1.2,'y':0}),                 # The fans noticed too
 (118.83,'r09',300.0,{'z':1.2,'y':0}),                # a guy sitting courtside
 (121.93,'c3',4.0,{'z':1.2,'y':0}),
 (125.33,'c3',25.5,{'z':1.2,'y':0}),                  # Harden walked over and argued his case
 (126.78,'c3',26.95,{'z':1.2,'y':0,'freeze':1,'snap':1}), # SNAP: Harden standing over the fan, arm out, the fan yelling up at him
 (128.23,'r09',320.4,{'z':1.2,'y':0}),                # then went back out and scored 42
 (130.23,'c4',628.0,{}),                               # Gilbert Arenas tried to give Harden a compliment
 (137.48,'c7',5.2,{'r':.55}),                          # August 2021, non-basketball moves: Harden, arms out, asking for the call that didn't come (Nets at Bulls, Nov 2021); the NBA's headline rides over it
 (143.38,'c7',18.9,{}),                                # the leans and hooks and flails (Nets at Bulls, Nov 2021: the cut-through the call let go)
 (148.03,'co1',90.0,{}),                               # Reporters nicknamed it the Harden Rule (the moves it was named for)
 (152.24,'c6o',10.0,{'frame':1,'cut':(.085,.06)}),       # the Zoom bar (Recording / Remove Pin) and the 'Nets PR' tag trimmed off. Then reporters put the question to Harden himself
 (154.58,'f06',492.0,{}),                              # The free throws dried up: Harden alone at the line, close up
 (157.15,'c7',0.0,{'r':.32}),                          # when a ref finally gave him one (runs straight into CLIP 7)
 (160.65,'c7',12.6,{'freeze':1}),                      # Objection.
 (161.80,'black',0,{'img':'r10'}),                     # The rulebook never changed
 (163.50,'r15b',97.8,{'z':1.1,'y':.2}),                # changes to interpretations: Harden and the refs (ends before TNT's Western Finals wipe at 102.9)
 (168.40,'r15b',33.0,{}),
 (170.00,'co1',63.0,{}),                               # For years Harden did something legal
 (172.40,'co1',81.0,{}),
 (175.10,'r15',5.0,{}),                                # Then the case flips
 (177.10,'r15b',55.0,{'z':1.1,'y':.3}),                # his own front office
 (181.80,'black',0,{'img':'morey'}),                   # Daryl Morey
 (186.50,'r15',249.5,{}),                               # Game 7 of the 2018 West Finals
 (189.40,'black',0,{'img':'r13'}),                     # the Rockets built a report (ESPN headline and date)
 (190.90,'r15b',143.0,{}),                             # 81 potential missed calls: Harden hit and on the floor, no whistle
 (195.30,'black',0,{'img':'r13'}),                     # 18.6 points by their math
 (198.10,'black',0,{'img':'r13'}),                     # Referees likely changed the NBA champion
 (200.90,'r15',239.5,{}),     # changed the NBA champion: the last seconds, Harden on the floor                              # the champion: the Warriors celebrate Game 7
 (203.00,'black',0,{'img':'r13'}),                     # never formally sent
 (205.10,'r15b',216.0,{}),                             # argued in meetings instead
 (208.30,'r15b',58.0,{}),                              # We do not agree with their methodology
 # ---------------- Charge 2 · the defenders
 (213.50,'d1',46.0,{}),                               # The whistle was one trick
 (216.10,'d1',50.0,{}),                               # defenders guarding him from places nobody had ever stood
 (220.30,'d1',62.0,{}),                               # Exhibit 2 is the step-back
 (224.20,'d1',90.0,{'z':1.2,'x':.4,'y':.4}),                               # the rule (referee leadership, All-Star Weekend 2019)
 (228.90,'d1',102.0,{'z':1.15,'x':.6,'y':.75}),                              # the gather, two steps, stepping backwards counts
 (236.30,'r01',188.9,{'r':.48,'hold':1}),   # Here's a normal one: the Orlando step-back replay, clean side angle (sb note 27: the Bulls one didn't read)                     # Here's a normal one (Bulls, starts after the Houston play that leaked in at 54-55.3)
 (239.00,'r01',190.2,{'freeze':1,'hold':1}),  # the gather (190.2) held on its word          # the gather, held on its word
 (241.08,'r01',190.35,{'r':.43,'hold':1}),     # step one (190.35) on 'one', step two (190.58) on 'two', release (190.9) on 'shot'             # one (58.7) on 244.6, two (58.9) on 245.4, shot (59.1) on 246.2
 (243.10,'r01',191.22,{'hold':1}),              # legal: the ball goes in                     # Legal: the ball flies
 (244.90,'d03',4.6,{}),                               # December 2018, Utah in Houston, final minute. Watch his feet.
 (251.80,'d03',15.30,{'freeze':1}),       # Is this legal? frozen on the third step (replay angle, feet checked frame by frame)                    # Is this legal? (+2 s hold)
 (252.47,'d03',15.30,{'rev':1,'r':2.6,'z':1.06}),      # creative: on "Run it back" the tape rewinds from the third step to the catch
 (252.75,'d03',14.564,{'r':.135,'hold':1}),   # Run it back: gather (14.78) lands on 'gather' 254.08
 (255.12,'d03',14.92,{'r':.25,'hold':1}),    # step 1 (14.92) on 'one', step 2 (15.10) on 'two', step 3 (15.30) on 'three'            # Run it back: gather (15.0) on 257.6, one (15.2), two (15.45), three (15.65) on 260.1
 (257.70,'d03',15.57,{'r':.5,'hold':1}),              # The officials didn't call a travel (stops before the camera whip at 16.8 and the channel card at 17.6)
 (259.36,'d03',9.7,{'r':.3}),                          # a foul on Rubio: the live angle, the release and the contact, slowed
 (264.80,'black',0,{'img':'d5'}),                     # Iguodala tweeted at the referees' account
 (269.30,'black',0,{'img':'d6'}),                     # the refs answered him in public: "We missed this one"
 (274.20,'d1',130.0,{}),                               # the cleanest exhibit in the trial
 (278.60,'d07',23.0,{'r':.75}),                              # A few weeks later, a surprise witness
 (283.80,'d07',28.3,{}),                              # Steph Curry, our last defendant: he turns to the camera (the ON TRIAL card stays for the open and the close only)
 (285.35,'d07',32.0,{}),                              # whistled for traveling on his own step-back against Sacramento
 (289.40,'d07',44.0,{}),                              # after the game
 (290.40,'d07',26.95,{'r':.7}),                              # he had a theory about why
 (292.50,'d8b',19.0,{'z': 1.15, 'x': 1, 'y': 0}),                            # Defenders got desperate. March 2019, Milwaukee
 (296.00,'d8b',36.0,{'z':1.15,'x':1,'y':0,'r':.8}),                   # Bledsoe on Harden's left hip: the whole possession runs
 (301.45,'d8b',36.78,{'z':1.15,'x':1,'y':0,'freeze':1,'pop':[(440,240,1380,1080)]}),              # then back on the replay, frozen: practically standing behind him
 (303.50,'d8b',28.0,{'z': 1.15, 'x': 1, 'y': 0}),                            # a man waiting in line at the grocery store
 (307.20,'d8b',120.0,{'z': 1.15, 'x': 1, 'y': 0}),                           # It also sort of worked: 22 for 56
 (313.80,'d8b',196.0,{'z': 1.15, 'x': 1, 'y': 0}),                           # OBJECTION. 32 and a half points
 (319.00,'d09',24.0,{}),                              # Some defenders tried to beat him at his own game (Smart, Defensive Player of the Year)
 (322.08,'d09',130.8,{}),                             # opening night 2022, Philly in Boston
 (325.12,'d09b',5.8,{}),                              # Harden drives
 (326.49,'d09b',7.1,{'r':.37,'z':1.4,'x':.3,'y':.55}),                        # Smart slides back hunting a charge, Harden stops, Smart crashes and keeps sliding
 (335.18,'d09b',9.6,{'freeze':1,'z':1.4,'x':.3,'y':.55}),                     # Two of the league's best actors won possession (Smart on the floor, Harden holding the ball)
 (338.53,'d09b',10.3,{'r':.8}),                        # nobody won the scene: the airball and the Celtics rebound (same possession; the line says "later that half")
 (342.58,'c9',20.0,{}),                               # October 2019, the crackdown; D'Antoni asked about the step-back
 (352.44,'c10',120.0,{}),                             # The next day, Harden gave his own review
 (355.18,'d10b',30.5,{}),                             # The defense's tape from the season before was absurd
 (358.58,'d10b',51.5,{}),                             # 36.1 a game
 (361.58,'d10b',54.0,{}),                             # the most since Michael Jordan
 (364.58,'d1',178.0,{}),                              # 37 in 1986-87
 (367.25,'d10b',32.5,{'flash':1}),                        # fast burst only here (sb's list #11): five streak games, 0.3 s each, flash on every cut
 (367.55,'d10b',52.5,{'flash':1}),
 (367.85,'d10b',57.5,{'flash':1}),
 (368.15,'d10b',62.6,{'flash':1}),
 (368.45,'d10b',110.5,{'flash':1}),
 (368.78,'d10b',93.0,{}),                             # 30 or more in 32 straight games
 (370.48,'d10b',108.0,{}),                            # a run only Wilt Chamberlain ever topped
 (373.18,'d1',186.0,{}),                              # his step-back threes: 1.20 a shot
 (376.98,'d1',222.0,{}),                              # better than the Warriors' league-leading 1.15
 (380.28,'c11',28.0,{}),                              # That November, Westbrook was asked what he thought
 (384.88,'d10b',42.0,{}),                             # the player four franchises believed they were getting
 (387.38,'d10b',117.5,{}),
 (389.38,'d10b',120.4,{'freeze':1}),                       # If you're still on this jury, SUBSCRIBE: his grin, frozen
 # ---------------- Charge 3 · the franchises
 (394.26,'p12a',30.0,{'flash':1}),                       # Four different franchises traded for James Harden: Brooklyn
 (396.00,'p12b',126.0,{'flash':1}),                      # Philadelphia
 (397.79,'r03',200.0,{'flash':1}),                       # the Clippers
 (398.99,'h12b',33.0,{'flash':1,'z':1.3,'x':.4,'y':.45}),                        # Cleveland; none of them read the scouting report
 (401.32,'f02',420.0,{}),                                 # trying to leave Houston: December 2020, late to camp
 (407.46,'c12w',3.3,{'frame':1}),                        # what is on tape is January 12, 2021
 (412.92,'black',0,{'img':'f3w'}),                       # two days later he was traded
 (415.12,'black',0,{'img':'f3c'}),                       # Brooklyn wanted a superteam: Harden, Durant, Irving
 (418.52,'p12a',200.0,{}),                               # a mountain of picks
 (422.12,'f05',6.0,{}),                                # 2021 playoffs, first minute of the second round (NBA's own upload, no watermark)
 (425.32,'f05',25.4,{'r':.6}),                         # the hamstring: he walks down the tunnel
 (428.02,'f06',300.0,{}),                                # Game 5: 5 points on 1 for 10
 (432.62,'f07',185.0,{}),                                # Game 7 in Brooklyn, 53 minutes
 (435.52,'f07',312.15,{'r':.4}),                               # 22, 9, 9, an overtime loss
 (440.17,'f07b',21.0,{'r':.45,'z':1.1}),               # only after the series: a grade two strain (Game 7, hands on his hips after his late three; the tunnel already played at 9:33)
 (445.32,'p12b',162.0,{}),                               # a year later, traded again
 (447.82,'black',0,{'img':'f8hm'}),                      # OBJECTION. one of the men who bought him was Daryl Morey, who traded for Harden in 2012 (Harden and Morey together: the Morey headshot already played at 0:40 and 3:01)
 (456.32,'black',0,{'img':'f9t','flash':1}),             # months after Sixth Man of the Year
 (458.22,'black',0,{'img':'f9l','flash':1}),             # and Olympic gold
 (459.92,'co1',110.0,{}),                                # eight years building a team around his step-backs
 (462.82,'d1',200.0,{}),                                 # and free throws
 (465.77,'black',0,{'img':'f8p'}),                       # if anybody knew what he was capable of, it was him
 (471.07,'black',0,{'img':'f10j'}),                      # February 2022, running the Sixers, he bought him again
 (475.12,'p12b',15.0,{}),                                # at first it looked like genius
 (478.22,'p12b',84.0,{}),                                # after their first game together
 (481.77,'f11',300.0,{}),                                # three months later, Miami knocked Philly out
 (484.52,'f11',400.0,{}),                                # Harden scored 11 in the closeout game
 (486.52,'c14',4.6,{'z':1.0}),                                # the same center got asked about him again
 (489.12,'h01a',100.0,{}),                               # turned down a $47 million option
 (493.42,'d09',186.0,{}),                                # so Philly could sign P.J. Tucker and Danuel House (runs through the quote)
 (498.62,'d09',404.0,{}),                                # the next season he led the league in assists
 (510.37,'black',0,{'img':'f10p'}),                      # the man who built his career became the villain
 (514.87,'h01c',100.0,{}),                               # summer 2023: opted in, about $35.6 million, asked to be traded
 (519.32,'h01c',300.0,{}),                               # Philly kept him
 (523.72,'c16e',20.0,{'frame':1,'cx':(.297,.703)}),                                # days later, an Adidas event in China
 (530.17,'black',0,{'img':'f14c'}),                      # fined $100,000; the players union challenged it (clean CBS capture)
 (538.22,'c1',27.2,{'z':1.35}),                          # his side (2023 sit-down, Harden alone; was Tatum), as Shams Charania reported it
 (541.82,'black',0,{'img':'f15'}),                       # Morey told him he'd trade him "quickly": Shams's own post (the CBS article played once already)
 (549.22,'h01b',331.05,{'r':.2}),                                 # the man on trial for conning everybody said he got conned
 (554.12,'r03',260.0,{}),                                # ten weeks later he was a Clipper
 (556.32,'black',0,{'img':'f18'}),                       # then came Cleveland, this February, for Darius Garland
 (576.83,'d1',98.0,{}),                                  # the prosecution: paid for the Houston Harden
 (582.24,'r03',184.6,{}),                                # the defense (Harden takes it end to end, Clippers 2025; was a dunk by someone else): a playmaker who'd take less money
 (587.96,'d1',260.0,{}),                                 # and they paid for the highlight tape anyway
 (589.86,'h07',100.0,{}),                                # the tape gets tested in May
 # ---------------- Charge 4 · himself
 (593.11,'h13',104.0,{}),                                # the victim might be Harden himself
 (598.26,'h01a',169.0,{'r':.45,'z':1.3,'x':.5,'y':.15}),                        # three games (Harden close-up, Game 5 in Boston), three fourth quarters, zero points
 (602.26,'h01a',170.75,{'freeze':1,'z':1.3,'x':.4,'y':.15}),  # Boston 2023: held on him while the fourth-quarter board builds, games 5, 6 and 7
 (606.26,'h01c',534.45,{'r':.55,'z':1.2,'x':0,'y':.3}),                       # 32 minutes without a point: Harden on the bench, Game 7, 2:36 left (was Jaylen Brown)
 (610.74,'h01a',176.0,{'rev':1,'r':3.0,'z':1.2,'x':.5,'y':.15}),   # note 46: OBJECTION. Start four games earlier: the Game 5 tape rewinds at speed
 (613.40,'c17',405.95,{'r':.95}),                        # In game 1, Embiid out, Harden dropped 45 in Boston: Harden close up, Game 1 2023, the big 45 lands on the word
 (618.46,'c18',0.0,{}),                                  # Game 4, back in Philly
 (622.94,'h01c',300.0,{}),                               # Game 7: 9 on 3 of 11
 (626.81,'h01c',420.0,{}),                               # a 24-point loss
 (630.11,'h01a',551.8,{}),                               # OBJECTION. Game 5, Philly won by 12 in Boston. Sustained.
 (636.71,'h01b',400.0,{}),                               # up three games to two, and they never won again
 (641.01,'c19',180.0,{}),                                # by Sunday night, Stephen A. had a suggestion
 (644.71,'h03',60.0,{}),                                 # the 2015 West Finals: 45 to keep Houston alive
 (649.34,'h03',118.0,{}),
 (652.91,'h04',36.0,{}),                                 # 13 turnovers, a playoff record
 (657.02,'h04',80.0,{}),                                 # afterwards called it unacceptable
 (659.16,'black',0,{'img':'h5b'}),                       # Lil B: the turnovers were his curse
 (664.39,'black',0,{'img':'h5c'}),                       # he offered to lift it
 (666.70,'h06',12.0,{}),                                 # 2018, Game 7 against Golden State
 (670.10,'h06',40.0,{}),                                 # 27 threes in a row
 (675.10,'h06',34.0,{}),                                 # OBJECTION. 32 that night, Chris Paul out hurt
 (679.60,'h07',100.0,{}),                                # 2025: 7 points in a Game 7 in Denver
 (683.80,'h07',300.0,{}),
 (686.80,'black',0,{'img':'t1'}),                        # the first player to lose a Game 7 with four teams (StatMuse)
 (691.80,'black',0,{'img':'h8'}),                        # the defense calls a reporter: Haberstroh
 (697.80,'h10',1062.0,{'z':1.5,'x':1.0,'y':.35,'r':.6}),     # every player since 1983-84 with five Game 7s: Harden, close up, Denver Game 7 2025 (TNT's stat panel cropped off the left)
 (705.60,'h01c',18.6,{'z':1.25,'x':.35,'y':.45,'r':.8}),  # 1st in steals, 4th in assists, Duncan in blocks: 'bad pass, stolen by Harden', Game 7 2023 in Boston
 (714.20,'h12b',126.8,{'r':.6}),                        # scoring down about 8 percent: HARDEN 1 from behind, Game 7 2026
 (721.90,'r01',177.134,{'freeze':1,'snap':1,'z':1.45,'x':0,'y':1,'pop':[(560,60,1240,1080)]}), # back to charge one: the Hezonja contact, frozen again
 (727.40,'h07',600.0,{}),                                # .433 a game, .29 in Game 7s
 (737.30,'h07',620.0,{}),                                # OBJECTION. Do the math
 (750.16,'h10',2170.0,{}),                               # stop counting whistles and watch one possession
 (753.52,'h10',2176.0,{'r':.68}),                        # Denver, Game 7, 2025: the whole possession runs, matched to the words (Westbrook on the hip, the shot, no whistle, the run-out)
 (778.27,'h10',2186.0,{'freeze':1}),                     # Harden never got back to box him out
 (783.00,'h10',2245.0,{}),                               # a one-possession game turned into a bigger one
 (792.12,'c21',0.0,{}),                                  # a defense nobody expected: Arenas
 (803.63,'h04',95.5,{}),                                 # By his count, 55 career playoff games: Game 5, 2015 West finals (2-of-11, 13 turnovers)
 (806.43,'h01c',15.0,{'z':1.35,'x':.3,'y':.45}),         # with five or fewer made field goals: Game 7, 2023 in Boston, the 27-footer off the mark (3-of-11)
 (808.43,'h10',1394.6,{'r':.85}),                        # against 9 for LeBron, 8 for Curry, 4 for Durant: Game 7, 2025 in Denver, Harden on the bench (2-of-8)
 (812.63,'c25',3050.0,{}),                               # Harden has testified on this himself
 (824.43,'co1',30.0,{}),                                 # hunting the call that worked in January
 (829.33,'h07',604.0,{}),                                # and trusting it to show up in May
 (832.53,'h12b',224.0,{'z':1.3,'x':.4,'y':.45}),                                # 2026 punched a hole in the theory
 (835.93,'h12b',30.5,{'z':1.3,'x':.4,'y':.45}),                               # Game 7 against Toronto (was Jaylon Tyson's interview)
 (839.33,'h12b',38.5,{'z':1.3,'x':.4,'y':.45}),                       # Harden went 11 for 13: Harden close up beside Scottie Barnes, same game
 (841.93,'h12',944.0,{}),                                # Cleveland won (the broadcast's own final, both logos)
 (844.33,'h12b',227.5,{'z':1.3,'x':.4,'y':.45,'r':.66}),
 (850.13,'h13',20.0,{}),                                 # 30 in an overtime Game 5 against the Pistons
 (852.93,'h13',102.0,{}),                                # (his real stat line on the broadcast)
 (855.33,'h14',816.0,{}),                                # Game 7 in Detroit by 31
 (858.83,'h14',895.0,{}),                                # two Game 7 wins in two weeks (the broadcast's own graphic)
 (861.43,'h15',331.0,{}),                                # then the Knicks swept them
 (863.93,'h15',66.0,{}),                                 # 17.9 percent from three, 17 turnovers
 (868.63,'c22',300.0,{}),                                # Nightcap had already seen enough
 (871.93,'c23',190.0,{}),                                # after Game 4, Harden graded himself
 (874.63,'c24e',10.0,{}),                                # his co-star took his side
 # ---------------- closing argument and verdict (VO 880.3 to the end)
 (877.47,'v01',14.5,{}),                                   # the defense gets the last word: Harden walking up to the MVP stage (black and white, film.js)
 (881.47,'d10b',97.0,{'flash':1}),                         # colour back, the resume runs fast: 11 All-Star teams
 (884.22,'v01',66.5,{'flash':1}),                          # an MVP: the trophy in his hands
 (885.52,'r01b',2905.0,{'flash':1}),                       # three scoring titles
 (886.72,'d09',404.0,{'flash':1}),                         # two assists titles
 (888.32,'v02',812.5,{'flash':1}),                         # the 75th anniversary team: his own walk-out, the ceremony's caption
 (891.47,'v03',7.0,{}),                                    # passing Shaq for ninth: the three, then the broadcast's own caption
 (897.12,'v03',32.0,{}),                                   # second all-time in made threes
 (899.57,'cur',9.0,{'flash':1}),                           # behind only our last defendant: the Curry episode's ON TRIAL
 (901.22,'v04',149.0,{}),                                  # Christmas Eve 2026, Cleveland at Washington
 (903.27,'v04',151.2,{}),                                  # top ten in points and assists, the other one is LeBron
 (910.17,'r01',177.134,{'freeze':1,'z':1.45,'x':0,'y':1,'pop':[(560,60,1240,1080)]}),   # Here's our verdict. On the referees (the Hezonja print again)
 (916.27,'d8b',36.78,{'z':1.15,'x':1,'y':0,'freeze':1,'pop':[(440,240,1380,1080)]}),  # on the defenders
 (923.67,'p12a',30.0,{}),                                  # on the franchises
 (928.97,'h13',104.0,{}),                                  # on conning himself
 (935.82,'v01',140.0,{'r':.4}),                           # James Harden spent years figuring out... (the quiet close-up, MVP night)
 (942.17,'d8b',36.0,{}),                                   # he fooled defenders
 (943.47,'d03',14.53,{'r':.4}),                            # he fooled officials, at least once on the record
 (946.22,'c7',0.0,{}),                                     # the league rethinking how it calls the game
 (948.92,'r15b',58.0,{}),                                  # his own front office arguing he was the one being robbed
 (952.22,'h10',2184.3,{'r':.5}),                           # the same tricks would be there when he needed them most: no whistle in Denver
 (958.42,'h01c',534.55,{'r':.3}),                           # his biggest victim might be James Harden: the bench, Game 7 in Boston, slowed
 (965.57,'d1',55.86,{}),                                   # or he understood basketball better than everyone who tried to stop him
 (969.07,'r01',188.686,{'r':.6}),                          # the rest of us got conned into calling it a trick
 (972.72,'v03',11.0,{'r':.5}),                             # You're the jury. Your verdict goes in the comments.
 (VO_END,'black',0,{'end':1})]
assert all(a[0]<=b[0] for a,b in zip(SH,SH[1:]))
SEG=R+'/render/segs'; fr=lambda t:round(t*30)
_LEN={}
def srclen(k):
    if k not in _LEN: _LEN[k]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',S[k]],capture_output=True,text=True).stdout.strip() or 1e9)
    return _LEN[k]
def rows():
    o=[]
    for i,(a,k,ss,op) in enumerate(SH):  # narration shots
        o.append([ins_start(a) if op.get('end') else film(a),k,ss,op,'n'])
    for a,i_,k,ss,d,op,x in INS:      # the clips themselves
        if not k and not (op.get('img') or op.get('ph')): continue   # holds and quiet pauses: the shot before runs through them
        o.append([ins_start(a),k or 'black',ss,dict(op,ins=i_),'i'])
    for r in o: r[0]=round(r[0]*30)/30   # every shot starts on a whole frame, so the picture and the video agree (a shot starting between frames left one black frame at the cut)
    o.sort(key=lambda r:(r[0],r[4]=='n')); out=[]
    for j,r in enumerate(o): out.append(r+[(o[j+1][0] if j+1<len(o) else DUR)-r[0]])
    return out
def popframe(k,ss,vf,boxes): # sb's list #3: the freeze in black and white, only Harden and his defender keep their colour, with a soft glow
    import numpy as np,cv2,onnxruntime as ort
    out=f"{SEG}/pop_{hashlib.md5(json.dumps([k,ss,vf,boxes]).encode()).hexdigest()[:14]}.png"
    if os.path.exists(out): return out
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',S[k],'-vf',vf.replace(',format=yuv420p',''),'-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    f=np.frombuffer(raw,np.uint8).reshape(1080,1920,3).astype(np.float32)/255
    N=ort.InferenceSession(os.path.expanduser('~/.rembg/models/isnet-general-use/isnet-general-use.onnx'),providers=['CPUExecutionProvider']); i0=N.get_inputs()[0].name
    x=cv2.resize(f,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1]; x=x/max(x.max(),1e-6)-.5; y=N.run(None,{i0:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; y=(y-y.min())/max(y.max()-y.min(),1e-6)
    m=cv2.resize(y,(1920,1080),interpolation=cv2.INTER_CUBIC); m=np.clip((m-.35)/.4,0,1)
    b=np.zeros((1080,1920),np.float32)
    for x0,y0,x1,y1 in boxes: b[y0:y1,x0:x1]=1
    b=cv2.GaussianBlur(b,(0,0),18); m=cv2.GaussianBlur(m*b,(0,0),1.2)
    gray=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[...,None].repeat(3,2); gray=np.clip((gray-.5)*1.12+.5,0,1)*.78
    glow=np.clip(cv2.GaussianBlur(m,(0,0),26)-m,0,1)[...,None]*np.array([.75,.85,1.0],np.float32)*.26
    o=gray*(1-m[...,None])+f*m[...,None]+glow
    cv2.imwrite(out,(np.clip(o,0,1)*255).astype(np.uint8)); return out
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000','-an']
def seg(r):
    t0,k,ss,op,kind,d=r; n=fr(t0+d)-fr(t0); z=op.get('z',1); rr=op.get('r',1)
    if k=='black': i=['-f','lavfi','-i','color=black:s=1920x1080:r=30']; vf='null'
    else:
        i=['-ss',f'{ss:.3f}','-i',S[k]]; w,h=round(1920/z/2)*2,round(1080/z/2)*2
        if op.get('rev'): span=n/30*rr; i=['-ss',f'{max(0,ss-span):.3f}','-t',f'{span+.05:.3f}','-i',S[k]]   # creative pass: "Run it back" really runs it back
        cov="scale=1920:1080:force_original_aspect_ratio=increase:in_range=auto:out_range=tv,crop=1920:1080"
        if op.get('frame'): # square or narrow interview: whole picture at its own shape on a dark, softly lit room
            vf=f"setpts=(PTS-STARTPTS)/{rr},fps=30,split[a][b];[a]{cov},boxblur=40:3,eq=brightness=-0.32:saturation=.6[bg];[b]crop=iw:ih*{1-op.get('cut',(0,0))[0]-op.get('cut',(0,0))[1]:.4f}:0:ih*{op.get('cut',(0,0))[0]:.4f},scale=-2:960:in_range=auto:out_range=tv[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1"
        else:
            vf=f"setpts=(PTS-STARTPTS)/{rr},fps=30,{cov},crop={w}:{h}:(iw-{w})*{op.get('x',.5)}:(ih-{h})*{op.get('y',.42)},scale=1920:1080:flags=lanczos,setsar=1"
        if op.get('cx'): x0,x1=op['cx']; vf=vf.replace('fps=30,',f'fps=30,crop=iw*{x1-x0:.4f}:ih:iw*{x0:.4f}:0,',1)   # keep only the real video inside a re-post's own graphics (bars, arrows, handle)
        if op.get('freeze'): vf=vf.replace('fps=30,','fps=30,trim=end_frame=1,loop=loop=-1:size=1:start=0,setpts=N/30/TB,',1)
        if op.get('rev'): vf='reverse,'+vf
        if op.get('blur'): vf+=',boxblur=22:2,eq=brightness=-0.12'
    if k!='black' and not op.get('freeze') and not op.get('rev') and ss+n/30*op.get('r',1)>srclen(k)-.03: vf+=',tpad=stop_mode=clone:stop_duration=3'   # the source ends before the shot does: hold its last frame instead of black (CLIP 12 at 12:19.6)
    vf+=',format=yuv420p'
    if op.get('pop'): i=['-loop','1','-i',popframe(k,ss,vf.replace('trim=end_frame=1,loop=loop=-1:size=1:start=0,setpts=N/30/TB,',''),op['pop'])]; vf='format=yuv420p'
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
