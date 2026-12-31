// Sheroski 05 · The Greatest Con Artist in NBA History? Cold open + Charge 1 (VO 0:00-3:37). All times below are VO seconds, F() turns them into film seconds.
(function () {
  'use strict';
  const K = window.KIT, { g, W, H, F, INS, DUR, cl, eo, lerp, land, serif, shade, words, page, flash, missing, BONE, RED, ROCK } = K;
  const TITLE = INS(35.30), END = INS(881.6), Q15 = INS(497.7);
  // the real screenshots: where the camera looks (image pixels) and which words get the red pen
  const PAGES = [   // vo: the VO second the screenshot shot starts
    { img: 'r13', vo: 22.9, blur: 1, keys: [[0, [820, 240, 1800, 760]]] },
    { img: 'morey', vo: 26.7, blur: 1, keys: [[0, [0, 0, 2400, 1597]]] },
    { img: 'r5', vo: 91.3, keys: [[0, [0, 0, 850, 560]]] },
    { img: 'r6w', vo: 106.7, keys: [[0, [0, 0, 1440, 530]]], marks: [[106.97, 416, 523, 500, 28], [109.09, 284, 492, 345, 64]] },        // Nov 7, 2013 · "flopping"
    { img: 'r8', vo: 111.2, keys: [[0, [0, 0, 1440, 530]]], marks: [[111.35, 990, 1222, 275, 64], [111.9, 445, 560, 500, 28]] },          // "fined $5k" · Nov 11, 2013
    { img: 'r10', vo: 137.55, crop: [0, 900, 2175, 1000], keys: [[0, [140, 905, 880, 975]]], marks: [[142.53, 552, 853, 958, 36]] },   // only the NBA's headline: the stock photo above it confused the line // "Non-basketball moves"; the Oct 1 date is cropped off (the narrator says August)
    { img: 'r10', vo: 165.3, crop: [0, 900, 2175, 1000], keys: [[0, [140, 905, 880, 975]]] },
    { img: 'morey', vo: 185.3, keys: [[0, [0, 0, 2400, 1597]]] },
    { img: 'r13', vo: 192.9, keys: [[0, [820, 240, 1800, 500]]] },                                                                 // ESPN headline, byline and date
    { img: 'r13', vo: 198.8, keys: [[0, [820, 1170, 1800, 1290]]], marks: [[198.96, 1246, 1340, 1266, 31]] },                          // 18.6 points
    { img: 'r13', vo: 201.6, keys: [[0, [820, 780, 1800, 880]]], marks: [[203.48, 836, 1366, 827]] },                              // "Referees likely changed the eventual NBA champion"
    { img: 'r13', vo: 206.1, keys: [[0, [820, 890, 1800, 1020]]], marks: [[207.28, 972, 1238, 935]] },                             // never actually sent the memo
    { img: 'd5', vo: 268.3, keys: [[0, [0, 0, 1656, 560]], [270.4, [0, 1960, 1656, 2330]]], marks: [[271.3, 50, 530, 2226, 58]] },          // Iguodala tags @OfficialNBARefs (Dec 18, 2018)
    { img: 'd6', vo: 272.8, keys: [[0, [0, 0, 1656, 600]]], marks: [[273.4, 822, 1582, 488, 56], [274.0, 50, 538, 556, 56]] },             // "We missed this one - it is a traveling violation."
    { img: 'f3w', vo: 412.6, keys: [[0, [0, 0, 2400, 1600]]] },
    { img: 'f3c', vo: 414.8, keys: [[0, [0, 0, 1568, 1003]]] },
    { img: 'morey', vo: 447.5, keys: [[0, [0, 0, 2400, 1597]]] },
    { img: 'f8hm', vo: 453.75, keys: [[0, [0, 0, 1895, 1422]]] },
    { img: 'f9t', vo: 456.0, keys: [[0, [0, 0, 600, 445]]] },
    { img: 'f9l', vo: 457.9, keys: [[0, [0, 0, 640, 521]]] },
    { img: 'f8p', vo: 465.45, keys: [[0, [0, 0, 2000, 1500]]] },
    { img: 'f10j', vo: 470.75, keys: [[0, [0, 0, 2400, 1600]]] },
    { img: 'f10p', vo: 510.05, keys: [[0, [0, 0, 1800, 1200]]] },
    { img: 't7', vo: 529.41, ins: 1, keys: [[0, [0, 0, 744, 958]]] },                                                                  // Kyrie's reply under Woj's tweet (Aug 14, 2023)
    { img: 'f14c', vo: 529.85, keys: [[0, [100, 80, 1600, 760]]], marks: [[530.4, 536, 876, 438, 60], [536.2, 1146, 1374, 512, 60], [536.5, 164, 580, 584, 60]] },   // CBS: fined $100K... NBPA to challenge ruling
    { img: 'f14c', vo: 541.5, keys: [[0, [100, 520, 1300, 760]]], marks: [[542.4, 164, 838, 642, 32]] },                                // "Harden says Morey promised him he would be traded"
    { img: 'f18', vo: 556.0, keys: [[0, [0, 0, 1280, 720]]] },
    { img: 'h5b', vo: 661.2, keys: [[0, [0, 0, 1656, 753]]] },                                                                         // Lil B, May 28, 2015
    { img: 'h5c', vo: 666.7, keys: [[0, [0, 0, 1656, 825]]] },                                                                         // "lift the curse... world record for turnovers"
    { img: 't1', vo: 689.2, keys: [[0, [0, 0, 744, 746]]] },                                                                           // StatMuse, May 3, 2025
    { img: 't8', vo: 693.75, ins: 1, keys: [[0, [0, 0, 744, 1046]]] },                                                                 // Shea Serrano, same night
    { img: 'h8', vo: 694.2, keys: [[0, [500, 100, 1700, 1360]]] },                                                                     // Haberstroh: "The mystery of James Harden's Game 7s"
  ];
  const pageFor = s => PAGES.find(p => p.img === s.o.img && Math.abs((p.ins ? INS(p.vo) : F(p.vo)) - s.t0) < .05);
  const WD = (s, t0) => s.split(' ').map((w, i, a) => [w, t0[i]]);

  function type(t) {
    // ---- cold open
    shade(t, F(1.88), F(4.40), 'l', .5);
    land(t, F(1.88), F(2.24), 'CON', 120, 640, 300, { ls: 4 });
    land(t, F(2.24), F(4.40), 'CON', 120, 640, 300, { ls: 4, from: 1 }); land(t, F(2.24), F(4.40), 'ARTIST', 120, 900, 300, { ls: 4 });
    shade(t, F(8.34), F(9.20), 'b', .6); land(t, F(8.34), F(9.20), 'DEFENDANT', W / 2, 960, 210, { align: 'center', ls: 10 });
    // the four charges, four different builds
    shade(t, F(11.52), F(12.90), 'b', .6); serif(t, F(11.24), F(12.90), 'conning the', 110, 800, 54); land(t, F(11.52), F(12.90), 'REFEREES', 100, 1010, 230, { ls: 2 });
    shade(t, F(12.90), F(14.55), 'r', .6); serif(t, F(12.90), F(14.55), 'conning the', 1810, 210, 54, { align: 'right' }); land(t, F(12.90), F(14.55), 'DEFENDERS', 1810, 430, 200, { align: 'right' });
    shade(t, F(14.55), F(16.30), 'l', .6); land(t, F(14.55), F(16.30), 'FOUR', 110, 560, 330); land(t, F(14.96), F(16.30), 'FRANCHISES', 118, 720, 130, { ls: 14 });
    if (t >= F(17.80) && t < F(18.90)) { shade(t, F(17.80), F(18.90), 'c', .45); land(t, F(17.80), F(18.90), 'HIMSELF', W / 2, 560, 250, { align: 'center' }); land(t, F(17.80), F(18.90), 'HIMSELF', W / 2, 600, 250, { align: 'center', sy: -1, a: .22 }); }
    serif(t, F(31.84), F(33.30), '“liar.”', 1500, 620, 150, { align: 'center' });
    // ---- logo hit then the title over the building
    if (t >= TITLE && t < TITLE + .7) { const m = K.IM.banner, u = t - TITLE, s = eo(u / .3), q = cl((t - (TITLE + .57)) / .13), z = lerp(1.09, 1, s) * (1 + .5 * q * q);
      g.save(); g.globalAlpha = .55; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); if (m) { g.save(); g.filter = `blur(${(9 * (1 - s) + 16 * q * q).toFixed(1)}px)`; g.translate(W / 2, H / 2); g.scale(z, z); g.drawImage(m, -W / 2, -H / 2, W, H); g.restore(); } flash(t, TITLE, .16); }
    if (t >= TITLE + .7 && t < TITLE + 3.6) { shade(t, TITLE + .7, TITLE + 3.6, 'c', .5);
      land(t, TITLE + .7, TITLE + 3.6, 'THE GREATEST', W / 2, 400, 96, { align: 'center', ls: 16 }); land(t, TITLE + .85, TITLE + 3.6, 'CON ARTIST', W / 2, 700, 310, { align: 'center', ls: 6 });
      serif(t, TITLE + 1.1, TITLE + 3.6, 'in NBA history?', W / 2, 820, 76, { align: 'center' }); }
    // ---- Charge 1
    shade(t, F(35.87), F(39.80), 't', .6); land(t, F(35.87), F(39.80), 'CHARGE 1', 110, 170, 64, { ls: 18, col: ROCK }); land(t, F(36.0), F(39.80), 'THE REFEREES', 104, 380, 210, { ls: 2 });
    shade(t, F(41.14), F(45.0), 'b', .6); land(t, F(41.14), F(45.0), 'JANUARY 30, 2018', 110, 960, 120, { ls: 6 }); serif(t, F(43.30), F(45.0), 'Houston vs. Orlando', 116, 1030, 46);
    // the freeze: two readings of one frame, your call in the silence, then the whistle
    if (t >= F(57.18) && t < F(60.90)) { shade(t, F(57.18), F(60.90), 'l', .5); shade(t, F(58.66), F(60.90), 'r', .5); }
    land(t, F(57.18), F(60.90), 'FOUL', 130, 600, 250, { ls: 6 }); serif(t, F(57.40), F(60.90), 'he fouled him', 140, 680, 44);
    land(t, F(58.66), F(60.90), 'FLOP', 1790, 600, 250, { align: 'right', ls: 6 }); serif(t, F(58.80), F(60.90), 'he jumped into him', 1780, 680, 44, { align: 'right' });
    serif(t, F(59.78), F(60.90), 'your call.', 1780, 960, 64, { align: 'right' });
    if (t >= F(62.76) && t < F(63.60)) { shade(t, F(62.76), F(63.60), 'r', .55); land(t, F(62.76), F(63.60), 'FOUL.', 1810, 720, 380, { from: 1.8, align: 'right' }); }
    // 18 free throws, one miss: the 8 gives way to a 7
    shade(t, F(75.14), F(78.0), 'r', .55);
    land(t, F(75.14), F(77.02), '18', 1800, 640, 400, { align: 'right' }); serif(t, F(75.74), F(77.02), 'free throws', 1790, 730, 52, { align: 'right' });
    land(t, F(77.02), F(78.0), '17', 1800, 640, 400, { align: 'right', from: 1.15 }); serif(t, F(77.02), F(78.0), 'of 18. one miss.', 1790, 730, 52, { align: 'right' });
    // after the 2025 All-Star break: 26 and the next best at 11, small
    shade(t, F(83.96), F(86.30), 'l', .5); land(t, F(83.96), F(86.30), '26', 140, 700, 520, { col: BONE }); serif(t, F(84.74), F(86.30), 'fouls on threes', 160, 800, 54);
    serif(t, F(86.60), F(89.20), 'nobody else more than', 140, 930, 34); land(t, F(88.18), F(89.20), '11', 560, 935, 120);
    // a name line, nothing else
    shade(t, F(91.41), F(96.20), 'b', .6); serif(t, F(91.41), F(96.20), 'J.B. Bickerstaff', 110, 950, 78, { it: false, w: 600 });
    // the Harden Rule
    shade(t, F(149.59), F(150.60), 'c', .45); serif(t, F(148.81), F(150.60), 'reporters called it', W / 2, 400, 52, { align: 'center' }); land(t, F(149.59), F(150.60), 'THE HARDEN RULE', W / 2, 640, 230, { align: 'center', ls: 4 });
    // OBJECTION on his celebration
    if (t >= F(164.57) && t < F(165.30)) { const j = (1 - cl((t - F(164.57)) / .25)) * 14; g.save(); g.translate(K.hash(Math.floor(t * 30)) * j - j / 2, K.hash(Math.floor(t * 30) + 7) * j - j / 2); shade(t, F(164.57), F(165.30), 'c', .55); land(t, F(164.57), F(165.30), 'OBJECTION.', W / 2, 640, 290, { align: 'center', from: 1.7, col: BONE }); g.restore(); }
    // the league's own words
    if (t >= F(169.81) - .1 && t < F(173.50)) { shade(t, F(169.81), F(173.50), 'b', .7);
      words(t, WD('“changes to interpretations, not to the rules themselves.”', [169.81, 170.07, 170.39, 171.53, 171.83, 172.05, 172.15, 172.35]), F(173.50), 110, 880, 68, 1650); }
    // the case flips: the word turns over
    if (t >= F(179.50) && t < F(180.60)) { const p = eo((t - F(179.50)) / .35); shade(t, F(179.50), F(180.60), 'c', .5); serif(t, F(179.06), F(180.60), 'then the case', W / 2, 400, 58, { align: 'center' }); land(t, F(179.50), F(180.60), 'FLIPS', W / 2, 660, 300, { align: 'center', from: 1, sy: lerp(-1, 1, p) }); }
    shade(t, F(188.38), F(190.0), 'b', .6); serif(t, F(188.38), F(190.0), 'Daryl Morey', 110, 950, 78, { it: false, w: 600 }); land(t, F(188.8), F(190.0), 'ROCKETS GENERAL MANAGER', 114, 1012, 40, { ls: 6, from: 1 });
    if (t >= F(214.38) - .1 && t < F(217.0)) { shade(t, F(214.38), F(217.0), 'b', .7);
      words(t, WD('“We do not agree with their methodology.”', [214.38, 214.48, 214.60, 214.92, 215.28, 215.50, 215.66]), F(217.0), 110, 930, 76, 1700); }
    // ---- Charge 2
    shade(t, F(217.19), F(222.6), 'r', .6); land(t, F(217.19), F(222.6), 'CHARGE 2', 1810, 820, 64, { ls: 18, col: ROCK, align: 'right' }); land(t, F(217.4), F(222.6), 'THE DEFENDERS', 1810, 1010, 190, { align: 'right', ls: 2 });
    // a legal one: the count lands beside him, left to right
    if (t >= F(242.49) && t < F(248.4)) { shade(t, F(242.49), F(248.4), 'r', .45);
      land(t, F(242.49), F(248.4), 'GATHER', 1180, 380, 90, { ls: 10 }); land(t, F(244.57), F(248.4), '1', 1220, 640, 260); land(t, F(245.35), F(248.4), '2', 1460, 640, 260);
      serif(t, F(246.25), F(248.4), 'legal.', 1230, 760, 90); }
    // the replay: the count piles up down the side, the third step in red
    if (t >= F(257.58) && t < F(261.2)) { shade(t, F(257.58), F(261.2), 'l', .55);
      land(t, F(257.58), F(261.2), 'GATHER', 110, 250, 80, { ls: 10 }); land(t, F(258.62), F(261.2), '1', 110, 520, 230); land(t, F(259.22), F(261.2), '2', 330, 520, 230); land(t, F(260.14), F(261.2), '3', 560, 560, 330, { col: RED, from: 1.8 }); }
    // 22 for 56, then the objection in the quote voice and the real average
    shade(t, F(313.09), F(317.3), 'l', .5); land(t, F(313.09), F(317.3), '22', 120, 640, 380); serif(t, F(313.75), F(317.3), 'for 56', 140, 760, 80);
    if (t >= F(317.37) && t < F(322.5)) { shade(t, F(317.37), F(322.5), 'c', .5); serif(t, F(317.37), F(322.5), 'Objection.', W / 2, 420, 150, { align: 'center' });
      land(t, F(320.19), F(322.5), '32.5', W / 2, 760, 300, { align: 'center' }); serif(t, F(321.0), F(322.5), 'points a game, same two games', W / 2, 850, 46, { align: 'center' }); }
    // 2018-19: three numbers, three builds
    shade(t, F(366.18), F(370.1), 'b', .55); land(t, F(366.18), F(370.1), '36.1', W / 2, 860, 330, { align: 'center' }); serif(t, F(367.46), F(370.1), 'points a game', W / 2, 960, 52, { align: 'center' });
    shade(t, F(374.3), F(378.7), 'r', .55); land(t, F(374.3), F(378.7), '32', 1800, 640, 420, { align: 'right' }); serif(t, F(374.98), F(378.7), 'straight games of 30+', 1790, 740, 50, { align: 'right' });
    if (t >= F(380.06) && t < F(385.8)) { shade(t, F(380.06), F(385.8), 't', .6); land(t, F(380.06), F(385.8), '1.2', 110, 300, 230); serif(t, F(380.44), F(385.8), 'his step-back threes, per shot', 120, 380, 44);
      land(t, F(384.08), F(385.8), '1.15', 640, 300, 130, { a: .8 }); serif(t, F(384.3), F(385.8), 'the Warriors, best in the league', 646, 360, 34); }
    // ---- Charge 3
    if (t >= F(395.47) && t < F(399.3)) { shade(t, F(395.47), F(399.3), 'c', .45); land(t, F(395.47), F(399.3), 'CHARGE 3', W / 2, 430, 64, { ls: 18, col: ROCK, align: 'center' }); land(t, F(395.6), F(399.3), 'THE FRANCHISES', W / 2, 640, 200, { align: 'center', ls: 2 }); }
    shade(t, F(430.6), F(432.3), 'l', .55); land(t, F(430.6), F(432.3), '1-10', 120, 640, 330); serif(t, F(430.9), F(432.3), 'from the field, Game 5', 140, 740, 50);
    if (t >= F(434.12) && t < F(439.85)) { shade(t, F(434.12), F(439.85), 'b', .65); const B = [[434.12, '53', 'MIN'], [435.64, '22', 'PTS'], [436.88, '9', 'REB'], [437.86, '9', 'AST']];
      B.forEach(([v, n, l], i) => { land(t, F(v), F(439.85), n, 160 + i * 420, 960, 170); land(t, F(v) + .05, F(439.85), l, 170 + i * 420, 1020, 40, { ls: 10, from: 1, a: .8 }); });
      serif(t, F(438.98), F(439.85), 'an overtime loss', 1780, 860, 46, { align: 'right' }); }
    serif(t, F(447.53), F(448.5), 'objection.', 1800, 980, 90, { align: 'right' });
    if (t >= F(490.97) && t < F(497.7)) { shade(t, F(490.97), Q15, 'r', .55); land(t, F(490.97), Q15, '$47M', 1800, 560, 260, { align: 'right' }); land(t, F(493.51), Q15, '−$15M', 1800, 760, 150, { align: 'right', col: RED }); serif(t, F(494.0), Q15, 'so Philly could sign two more', 1790, 840, 44, { align: 'right' }); }
    if (t >= Q15 && t < Q15 + 4.5) { shade(t, Q15, Q15 + 4.5, 'c', .62); const L = ['“Sign who we needed to sign', 'and give me whatever', 'is left over.”'];
      L.forEach((l, i) => serif(t, Q15 + .25 + i * .9, Q15 + 4.5, l, W / 2, 440 + i * 110, 84, { align: 'center' })); }
    shade(t, F(500.83), F(502.0), 'l', .55); land(t, F(500.83), F(502.0), '10.7', 120, 620, 300); serif(t, F(500.9), F(502.0), 'assists a game, most in the league', 140, 710, 46);
    serif(t, F(547.59), F(548.9), 'never proven.', 1780, 1000, 70, { align: 'right' });
    // ---- Charge 4
    shade(t, F(594.7), F(599.85), 'l', .6); land(t, F(594.7), F(599.85), 'CHARGE 4', 110, 820, 60, { ls: 18, col: ROCK }); land(t, F(596.4), F(599.85), 'HIMSELF', 104, 1010, 210, { ls: 4 });
    if (t >= F(602.4) && t < F(603.85)) { shade(t, F(602.4), F(603.85), 'c', .55); land(t, F(602.4), F(603.85), '0', W / 2, 700, 560, { align: 'center' }); serif(t, F(602.6), F(603.85), 'fourth-quarter points', W / 2, 800, 52, { align: 'center' }); }
    serif(t, F(612.3), F(613.2), 'objection.', 110, 980, 80);
    if (t >= F(627.7) && t < F(631.7)) { shade(t, F(627.7), F(631.7), 'r', .55); land(t, F(627.7), F(631.7), '9', 1800, 520, 300, { align: 'right' }); land(t, F(628.6), F(631.7), '3-11', 1800, 680, 120, { align: 'right' }); land(t, F(629.8), F(631.7), '−24', 1800, 820, 120, { align: 'right', col: RED }); }
    serif(t, F(637.3), F(638.3), 'Sustained.', W / 2, 560, 130, { align: 'center' });
    shade(t, F(655.8), F(658.8), 'l', .55); land(t, F(655.8), F(658.8), '13', 120, 640, 400, { col: RED }); serif(t, F(656.5), F(658.8), 'turnovers, a playoff record', 140, 740, 50);
    if (t >= F(673.5) && t < F(677.5)) { shade(t, F(673.5), F(677.5), 'b', .6); land(t, F(673.5), F(677.5), '27', 110, 960, 300); serif(t, F(674.3), F(677.5), 'threes missed in a row', 120, 1030, 44); land(t, F(675.7), F(677.5), '10', 760, 960, 160, { col: RED }); serif(t, F(676.1), F(677.5), 'of them his', 770, 1030, 40); }
    serif(t, F(677.5), F(678.5), 'objection.', 1800, 980, 80, { align: 'right' });
    statCard(t);
    shade(t, F(717.7), F(724.3), 'l', .55); land(t, F(717.7), F(724.3), '−8%', 120, 640, 300); serif(t, F(718.4), F(724.3), 'scoring, from his normal playoff level', 140, 740, 46);
    if (t >= F(732.0) && t < F(739.7)) { shade(t, F(732.0), F(739.7), 'c', .55); land(t, F(732.0), F(739.7), '.433', 640, 600, 220, { align: 'center' }); serif(t, F(732.9), F(739.7), 'shooting fouls a game, other playoff games', 640, 690, 36, { align: 'center' });
      land(t, F(736.2), F(739.7), '.29', 1300, 600, 220, { align: 'center' }); serif(t, F(736.4), F(739.7), 'in Game 7s', 1300, 690, 36, { align: 'center' }); land(t, F(737.6), F(739.7), '−32%', W / 2, 880, 140, { align: 'center', col: RED }); }
    serif(t, F(739.7), F(740.8), 'objection.', 110, 980, 80);
    if (t >= F(741.8) && t < F(753.5)) { shade(t, F(741.8), F(753.5), 'c', .6); land(t, F(741.8), F(753.5), '.14 × 3', W / 2, 520, 200, { align: 'center' }); land(t, F(748.2), F(753.5), '< ½ point', W / 2, 760, 170, { align: 'center' }); serif(t, F(749.4), F(753.5), 'over seven games', W / 2, 850, 50, { align: 'center' }); }
    serif(t, F(771.9), F(775.0), 'no whistle.', 1780, 980, 90, { align: 'right' });   // over the live play, which keeps running
    if (t >= F(787.1) && t < F(791.75)) { shade(t, F(787.1), F(791.75), 'b', .6); land(t, F(787.1), F(791.75), '−5', 140, 960, 220); land(t, F(789.6), F(791.75), '−7', 520, 960, 220, { col: RED }); serif(t, F(787.3), F(791.75), 'Clippers 43, Denver 48... then 50', 150, 1030, 40); }
    if (t >= F(808.8) && t < F(816.4)) { shade(t, F(808.8), F(816.4), 'b', .65); land(t, F(808.8), F(816.4), '55', 140, 900, 280); serif(t, F(809.3), F(816.4), 'playoff games, five makes or fewer', 150, 980, 40);
      [[813.0, '9', 'LeBron'], [814.2, '8', 'Curry'], [815.3, '4', 'Durant']].forEach(([v, n, l], i) => { land(t, F(v), F(816.4), n, 900 + i * 300, 900, 160); serif(t, F(v) + .1, F(816.4), l, 905 + i * 300, 980, 40); }); }
    shade(t, F(843.9), F(846.0), 'r', .55); land(t, F(843.9), F(846.0), '11-13', 1800, 620, 220, { align: 'right' }); serif(t, F(844.6), F(846.0), 'at the line, Game 7', 1790, 710, 48, { align: 'right' });
    shade(t, F(868.3), F(872.7), 'l', .55); land(t, F(868.3), F(872.7), '17.9%', 120, 600, 220); serif(t, F(869.5), F(872.7), 'from three', 130, 690, 46); land(t, F(870.7), F(872.7), '17', 120, 880, 180, { col: RED }); serif(t, F(871.0), F(872.7), 'turnovers, four games', 130, 950, 44);
    if (t >= END) serif(t, END + .2, DUR + 1, 'The verdict comes next.', W / 2, H / 2 + 20, 44, { align: 'center', a: .6 });
  }

  // Haberstroh's Game 7 ranks, set like a broadcast stat card (sb: "show it like actual stat card")
  function statCard(t) {
    const a = F(707.6), b = F(716.6); if (t < a || t >= b) return; const p = eo((t - a) / .3), x = 1060, y = 230, w = 780, rh = 150;
    shade(t, a, b, 'r', .55); g.save(); g.globalAlpha = p; g.translate((1 - p) * 40, 0);
    g.fillStyle = 'rgba(10,10,14,.82)'; g.fillRect(x, y, w, 150 + rh * 3); g.fillStyle = ROCK; g.fillRect(x, y, 8, 150 + rh * 3);
    g.font = `34px ${K.ANTON}`; g.letterSpacing = '6px'; g.fillStyle = BONE; g.textAlign = 'left'; g.fillText('JAMES HARDEN · GAME 7s', x + 48, y + 64);
    g.letterSpacing = '0px'; g.font = `italic 500 28px ${K.SERIF}`; g.fillStyle = 'rgba(241,237,227,.7)'; g.fillText('rank among 95 players with 5+ Game 7s since 1983-84', x + 48, y + 108); g.restore();
    const R = [[709.62, '1ST', 'STEALS', ''], [711.10, '4TH', 'ASSISTS', 'ahead of Jokic, Bird and LeBron'], [714.46, 'T-', 'BLOCKS', 'tied with Tim Duncan']];
    R.forEach(([v, n, l, note], i) => { const ry = y + 150 + i * rh; if (t < F(v)) return;
      g.save(); g.globalAlpha = p * .25; g.fillStyle = BONE; g.fillRect(x + 40, ry, w - 80, 1.5); g.restore();
      land(t, F(v), b, n, x + 48, ry + 112, 96, { from: 1.25 }); land(t, F(v) + .05, b, l, x + 270, ry + 72, 44, { ls: 6, from: 1 });
      if (note) serif(t, F(v) + (i === 1 ? .66 : .3), b, note, x + 272, ry + 118, 30); });
  }

  // ---- the Houston Harden scale: 36.1, the player every team traded for, then what each franchise got.
  // Points a game over his whole stay with each team (Basketball-Reference, checked 2026-12-31). One row that grows; no extra big number (Charge 3 already has three of those).
  const TEAMS = [['HOUSTON ’19', '36.1', BONE], ['BROOKLYN', '23.4', BONE], ['PHILADELPHIA', '21.0', '#2D8FE0'], ['CLIPPERS', '21.1', '#E8464A'], ['CLEVELAND', '20.1', '#FDBB30']];
  const STEPS = [[414.30, 421.80, 1, 414.40, 'points a game in Brooklyn'], [470.85, 475.10, 2, 472.15], [553.80, 556.00, 3, 554.90], [556.00, 558.95, 4, 556.45]];   // [from, to, team, lands on its word, unit line]
  function scaleRow(t, a, b, n, at, unit) {
    if (t < F(a) || t >= F(b)) return; shade(t, F(a), F(b), 't', .62);
    const sw = 300, x0 = W / 2 - (n + 1) * sw / 2;
    for (let i = 0; i <= n; i++) { const cx = x0 + i * sw + sw / 2, cur = i === n, [nm, v, c] = TEAMS[i], dim = cur || i === 0 ? 1 : .62;
      if (i) { const p = cl((t - F(a)) / .2); g.save(); g.globalAlpha = .28 * p; g.fillStyle = BONE; g.fillRect(x0 + i * sw, 78, 2, cur ? 190 : 120); g.restore(); }
      land(t, cur ? F(at) : F(a), F(b), nm, cx, 108, cur ? 30 : 24, { align: 'center', ls: 6, from: 1, a: dim });
      if (cur) land(t, F(at), F(b), v, cx, 262, 150, { align: 'center', col: c });
      else land(t, F(a), F(b), v, cx, 186, i === 0 ? 74 : 58, { align: 'center', from: 1, a: dim }); }
    if (unit) serif(t, F(at) + .3, F(b), unit, W / 2 + (n + 1) * sw / 2 - sw / 2, 322, 34, { align: 'center' });
  }
  function scaleAll(t) {   // "four franchises paid for the Houston Harden and got somebody else": the whole row at once, Houston turns red on its word
    const a = F(576.62), b = F(582.10), hou = F(579.40); if (t < a || t >= b) return; shade(t, a, b, 'c', .55);
    const sw = 330, x0 = W / 2 - 5 * sw / 2;
    TEAMS.forEach(([nm, v, c], i) => { const cx = x0 + i * sw + sw / 2, at = a + .1 + i * .14, red = i === 0 && t >= hou;
      if (i) { g.save(); g.globalAlpha = .28 * cl((t - at) / .2); g.fillStyle = BONE; g.fillRect(x0 + i * sw, 420, 2, 200); g.restore(); }
      land(t, at, b, nm, cx, 455, 28, { align: 'center', ls: 6, from: 1 });
      if (red) land(t, hou, b, v, cx, 600, 150, { align: 'center', col: ROCK, from: 1.25 });
      else land(t, at, b, v, cx, 600, i === 0 ? 150 : 118, { align: 'center', col: i === 0 ? BONE : c }); });
    serif(t, a + .9, b, 'points a game, his whole stay with each team', W / 2, 690, 38, { align: 'center', a: .85 });
  }

  // ---- evidence markers: numbered yellow tents standing on the real floor, only on the frozen frames. [VO second of the freeze, number, floor point x, y, size]
  // The count runs through the whole trial; the Hezonja freeze comes back in Charge 4 with its 1 still standing.
  const MARKS = [[55.15, 1, 980, 1015, 130], [304.95, 2, 610, 1010, 120], [724.30, 1, 980, 1015, 130], [782.60, 3, 1045, 972, 82]];   // Utah's marker removed (sb: wrong spot)
  function tent(t, s, n, x, y, S) {
    const a = s.t0 + .35, p = eo((t - a) / .18); if (p <= 0) return;
    const z = lerp(1, 1.08, K.eio(cl((t - s.t0) / s.d)));   // follow the freeze's slow push, which scales about the centre
    const X = W / 2 + (x - W / 2) * z, Y = H / 2 + (y - H / 2) * z, sz = S * z, fy = Y - (1 - p) * sz * .45, w = sz * .95, h = sz * 1.05, top = fy - h;
    g.save(); g.globalAlpha = cl(p * 2.5);
    g.filter = `blur(${(sz * .09).toFixed(1)}px)`; g.fillStyle = `rgba(10,8,6,${.55 * p})`; g.beginPath(); g.ellipse(X + sz * .06, Y + sz * .02, sz * .78 * (.6 + .4 * p), sz * .13, 0, 0, 7); g.fill();   // contact shadow, grows as it lands
    g.filter = 'blur(0.6px)';
    const L = X - w / 2, R = X + w / 2, t1x = X - w * .3, t2x = X + w * .3;
    g.fillStyle = '#9C7006'; g.beginPath(); g.moveTo(R, fy); g.lineTo(R + w * .18, fy - sz * .06); g.lineTo(t2x + w * .14, top + sz * .04); g.lineTo(t2x, top); g.closePath(); g.fill();   // side face, in shade
    const gr = g.createLinearGradient(0, top, 0, fy); gr.addColorStop(0, '#FFD94A'); gr.addColorStop(1, '#E2AE10');
    g.fillStyle = gr; g.beginPath(); g.moveTo(L, fy); g.lineTo(R, fy); g.lineTo(t2x, top); g.lineTo(t1x, top); g.closePath(); g.fill();                                                    // front face
    g.strokeStyle = '#FFE98E'; g.lineWidth = Math.max(2, sz * .03); g.beginPath(); g.moveTo(t1x, top); g.lineTo(t2x, top); g.stroke();                                                  // lit top edge
    g.strokeStyle = 'rgba(60,40,0,.35)'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(L, fy); g.lineTo(R, fy); g.stroke();
    g.fillStyle = '#15120E'; g.font = `${Math.round(sz * .62)}px ${K.ANTON}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(n), X, fy - h * .45);
    g.restore();
  }

  window.renderOut = function (t) {
    t = cl(+t || 0, 0, DUR - .001); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'none';
    const s = K.picture(t), o = s.o || {};
    if (o.img) { const p = pageFor(s); if (p) page(p.img, t, s.t0, s.d, p.keys, { blur: p.blur, marks: p.marks, crop: p.crop }); }
    if (o.ph === 'R-3') missing('R-3', 'Harden fouled on threes after the 2025 All-Star break');
    if (o.ph === 'SMART') missing('SMART', 'Smart slides for the charge, Harden stops; then the shimmy and the brick (Oct 18, 2022)');
    if (o.ph === 'FT') missing('R-1 FT', 'Harden at the free-throw line, Jan. 30, 2018 vs Orlando');
    if (o.end) { g.fillStyle = '#000'; g.fillRect(0, 0, W, H); }
    if (o.flash) flash(t, s.t0, .12);
    if (o.freeze) for (const [vo, n, x, y, S] of MARKS) if (Math.abs(F(vo) - s.t0) < .05) tent(t, s, n, x, y, S);
    if (o.snap) flash(t, s.t0, .1);   // the camera flash on the frame the shutter clicks
    type(t);
    for (const [a, b, n, at, unit] of STEPS) scaleRow(t, a, b, n, at, unit);
    scaleAll(t);
  };
  window.VH_SCENES = [['Cold open', 0], ['Logo and title', TITLE], ['Charge 1: Exhibit 1, the 60-point night', F(35.3)], ['The freeze: your call', F(55.15)], ['Free throws and fouled threes', F(74.8)],
    ['Bickerstaff', F(91.3)], ['Flopping warning and fine', F(104.2)], ['Drew League and Arenas', F(116.75)], ['The Harden Rule', F(137.55)], ['The bonus question and the whistle', F(155.25)],
    ['Objection', F(164.15)], ['The case flips: Morey and the memo', F(178.6)], ['Charge 2: the defenders', F(217.0)], ['Exhibit 2: the step-back rule', F(227.7)], ['Utah: is this legal?', F(248.4)], ['Iguodala and the refs', F(268.3)], ['Curry takes the stand', F(282.1)], ['Bledsoe', F(296.0)], ['Smart', F(322.5)], ['The crackdown: D\'Antoni and Harden', F(348.1)], ['2018-19 and Westbrook', F(360.7)], ['Charge 3: the franchises', F(395.4)], ['Houston: can\'t be fixed', F(401.8)], ['Brooklyn', F(412.6)], ['Morey, twice', F(447.5)], ['Philadelphia: Embiid', F(470.75)], ['The pay cut and Arenas', F(488.8)], ['Liar: Morey and Kyrie', F(510.05)], ['Clippers and Cleveland', F(553.8)], ['Charge 4: himself', F(594.7)], ['Boston 2023', F(599.85)], ['2015 and Lil B', F(646.3)], ['2018: 27 straight', F(669.1)], ['Denver 2025 and StatMuse', F(682.0)], ['Haberstroh\'s study', F(694.2)], ['Film room: Denver', F(753.5)], ['Arenas and his own words', F(796.45)], ['2026', F(836.6)], ['Knicks sweep and the co-star', F(865.5)], ['End of this pass', END]].map(([name, t0], i, a) => ({ name, t0, t1: a[i + 1] ? a[i + 1][1] : DUR }));
  (async () => { await Promise.all([K.fonts, K.img('banner', 'banner.png'), ...['r13', 'morey', 'r5', 'r6w', 'r8', 'r10', 'd5', 'd6', 'f14c', 't7', 't1', 't8', 'h5b', 'h5c', 'h8'].map(n => K.img(n, 'img/' + n + (n === 'morey' || n === 'r5' ? '.jpg' : '.png'))), ...['f3w', 'f3c', 'f8hm', 'f8p', 'f9t', 'f9l', 'f10j', 'f10p', 'f18'].map(n => K.img(n, 'img/' + n + '.jpg')), K.loadPic(0)]);
    window.READY = true; for (let i = 1; i < K.PIC.length; i++) await K.loadPic(i); })();
})();
