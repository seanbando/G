// Sheroski 05 · The Greatest Con Artist in NBA History? Cold open + Charge 1 (VO 0:00-3:37). All times below are VO seconds, F() turns them into film seconds.
(function () {
  'use strict';
  const K = window.KIT, { g, W, H, F, INS, DUR, cl, eo, lerp, land, serif, shade, words, pull, page, flash, missing, BONE, RED, ROCK } = K;
  const TITLE = INS(35.37), END = INS(877.53), Q15 = INS(498.17);
  // the real screenshots: where the camera looks (image pixels) and which words get the red pen
  const PAGES = [   // vo: the VO second the screenshot shot starts
    { img: 'r13', vo: 22.90, blur: 1, keys: [[0, [820, 240, 1800, 760]]] },
    { img: 'morey', vo: 26.70, blur: 1, keys: [[0, [0, 0, 2400, 1597]]] },
    { img: 'r5', vo: 91.30, keys: [[0, [0, 0, 850, 560]]] },
    { img: 'r6w', vo: 106.81, keys: [[0, [0, 0, 1440, 530]]], marks: [[106.87, 416, 523, 500, 28], [109.03, 284, 492, 345, 64]] },        // Nov 7, 2013 · "flopping"
    { img: 'r8', vo: 111.34, keys: [[0, [0, 0, 1440, 530]]], marks: [[111.47, 990, 1222, 275, 64], [111.98, 445, 560, 500, 28]] },          // "fined $5k" · Nov 11, 2013
    { img: 'r10', vo: 161.80, crop: [0, 900, 2175, 1000], keys: [[0, [140, 905, 880, 975]]] },
    { img: 'morey', vo: 181.80, keys: [[0, [0, 0, 2400, 1597]]] },
    { img: 'r13', vo: 189.40, keys: [[0, [820, 240, 1800, 500]]] },                                                                 // ESPN headline, byline and date
    { img: 'r13', vo: 195.30, keys: [[0, [820, 1170, 1800, 1290]]], marks: [[195.46, 1246, 1340, 1266, 31]] },                          // 18.6 points
    { img: 'r13', vo: 198.10, keys: [[0, [820, 780, 1800, 880]]], marks: [[199.98, 836, 1366, 827]] },                              // "Referees likely changed the eventual NBA champion"
    { img: 'r13', vo: 203.00, keys: [[0, [820, 890, 1800, 1020]]], marks: [[203.78, 972, 1238, 935]] },                             // never actually sent the memo
    { img: 'd5', vo: 264.80, keys: [[0, [0, 0, 1656, 560]], [266.90, [0, 1960, 1656, 2330]]], marks: [[267.80, 50, 530, 2226, 58]] },          // Iguodala tags @OfficialNBARefs (Dec 18, 2018)
    { img: 'd6', vo: 269.30, keys: [[0, [0, 0, 1656, 600]]], marks: [[269.90, 822, 1582, 488, 56], [270.50, 50, 538, 556, 56]] },             // "We missed this one - it is a traveling violation."
    { img: 'f3w', vo: 412.92, keys: [[0, [0, 0, 2400, 1600]]] },
    { img: 'f3c', vo: 415.12, keys: [[0, [0, 0, 1568, 1003]]] },
    { img: 'f8hm', vo: 447.82, keys: [[0, [0, 0, 1895, 1422]], [450.2, [300, 120, 1600, 1100]]] },   // one photo, slow push in, instead of the Morey headshot a third time
    { img: 'f9t', vo: 456.32, keys: [[0, [0, 0, 600, 445]]] },
    { img: 'f9l', vo: 458.22, keys: [[0, [0, 0, 640, 521]]] },
    { img: 'f8p', vo: 465.77, keys: [[0, [0, 0, 2000, 1500]]] },
    { img: 'f10j', vo: 471.07, keys: [[0, [0, 0, 2400, 1600]]] },
    { img: 'f10p', vo: 510.37, keys: [[0, [0, 0, 1800, 1200]]] },
    { img: 't7', vo: 529.73, ins: 1, keys: [[0, [0, 600, 744, 860]]], marks: [[-.45, 214, 684, 756, 30]] },                                                                  // Kyrie's reply under Woj's tweet (Aug 14, 2023)
    { img: 'f14c', vo: 530.17, keys: [[0, [100, 80, 1600, 760]]], marks: [[530.72, 536, 876, 438, 60], [536.52, 1146, 1374, 512, 60], [536.82, 164, 580, 584, 60]] },   // CBS: fined $100K... NBPA to challenge ruling
    { img: 'f15', vo: 541.82, keys: [[0, [30, 200, 1620, 600]]], marks: [[544.52, 1050, 1300, 432, 40]] },                                // Shams, Aug 21 2023: Morey telling Harden he will trade him "quickly"
    { img: 'f18', vo: 556.32, keys: [[0, [0, 0, 1280, 720]]] },
    { img: 'h5b', vo: 659.16, keys: [[0, [0, 0, 1656, 753]]] },                                                                         // Lil B, May 28, 2015
    { img: 'h5c', vo: 664.39, keys: [[0, [0, 0, 1656, 825]]] },                                                                         // "lift the curse... world record for turnovers"
    { img: 't1', vo: 686.80, keys: [[0, [0, 0, 744, 746]]] },                                                                           // StatMuse, May 3, 2025
    { img: 'h8', vo: 691.80, keys: [[0, [500, 100, 1700, 1360]]] },                                                                     // Haberstroh: "The mystery of James Harden's Game 7s"
  ];
  const pageFor = s => PAGES.find(p => p.img === s.o.img && Math.abs((p.ins ? INS(p.vo) : F(p.vo)) - s.t0) < .05);
  const WD = (s, t0) => s.split(' ').map((w, i, a) => [w, t0[i]]);

  // the witnesses' own words float up as they say them (sb's list #2): quote face, curly quotes, a slow rise; only the key phrase is big
  function strike(t, a, x0, x1, y) { const p = K.eio(cl((t - a) / .22)); if (p <= 0) return; g.save(); g.strokeStyle = RED; g.lineWidth = 14; g.lineCap = 'round'; g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 6;
    g.beginPath(); g.moveTo(x0 - 10, y + 18); g.lineTo(lerp(x0 - 10, x1 + 10, p), y + 18 - 36 * p); g.stroke(); g.restore(); }
  function hollow(t, a, b, s, x, y, size) { if (t < a || t >= b) return; const p = cl((t - a) / .2), z = lerp(1.4, 1, eo(p)); g.save(); g.translate(x, y); g.scale(z, z); g.globalAlpha = cl(p * 3);
    g.font = `${size}px ${K.ANTON}`; g.textAlign = 'center'; g.lineWidth = 10; g.strokeStyle = BONE; g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 24; g.strokeText(s, 0, 0); g.restore(); }   // an empty zero
  function dots(t, a, b, n, made, xr, y) { if (t < a || t >= b) return; const r = 30, gap = 86; for (let i = 0; i < n; i++) { const at = a + i * .07, q = eo(cl((t - at) / .18)); if (q <= 0) continue;
      const x = xr - (n - 1 - i) * gap; g.save(); g.globalAlpha = q; g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 14; g.beginPath(); g.arc(x, y, r * lerp(.4, 1, q), 0, 7);
      if (i < made) { g.fillStyle = BONE; g.fill(); } else { g.lineWidth = 6; g.strokeStyle = 'rgba(241,238,230,.7)'; g.stroke(); } g.restore(); } }   // one circle per shot, the makes filled in
  function tally(t, a, a2, b, n, red, x0, y) { if (t < a || t >= b) return; const dur = 1.6;
    for (let i = 0; i < n; i++) { const grp = Math.floor(i / 5), k = i % 5, at = a + i * dur / n, q = K.eio(cl((t - at) / .08)); if (q <= 0) continue;
      const gx = x0 + grp * 150; g.save(); g.lineCap = 'round'; g.lineWidth = 9; g.strokeStyle = (t >= a2 && (i * 7) % n < red) ? '#FF4B4B' : BONE; g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 8; g.beginPath();
      if (k < 4) { const x = gx + k * 28 + (K.hash(i) - .5) * 4; g.moveTo(x, y - 90); g.lineTo(x + (K.hash(i + 9) - .5) * 6, y - 90 + 90 * q); } else { g.moveTo(gx - 14, y - 70); g.lineTo(gx - 14 + 126 * q, y - 70 + 50 * q); }
      g.stroke(); g.restore(); } }   // 27 strokes, five to a gate; ten turn red on "ten of them"
  function typed(t, a, b, s, x, y, size) { if (t < a || t >= b) return; const n = Math.min(s.length, Math.floor((t - a) / .045) + 1); g.save(); g.font = `500 ${size}px ${K.SERIF}`; g.textAlign = 'center'; g.fillStyle = BONE; g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 18; g.fillText(s.slice(0, n), x, y); g.restore(); }
  function testimony(t, t0, end, Q, side) {
    if (t < t0 || t >= end) return; shade(t, t0 + Q[0][0], end, side, .5);
    for (const [at, s, x, y, size, o] of Q) { const a = t0 + at; if (t < a) continue; serif(t, a, end, s, x, y - 16 * cl((t - a) / 4), size, o || {}); }
  }
  function type(t) {
    // the four objections (sb: "keep the objections since viewers dont know when they're coming"): never the same look twice
    typed(t, F(447.85), F(449.20), 'Objection.', W / 2, 980, 72);
    shade(t, F(658.11), F(659.19), 'r', .5); pull(t, F(658.11), F(659.49), [{ at: F(658.11), parts: [['unacceptable.”', 1, 1.25]] }], { x: 1790, y: 600, size: 96, align: 'r', who: 'Harden, after 13 turnovers · 2015', whoAt: F(658.29) });   // Harden's own word, 2015, in the quote face
    land(t, F(313.88), F(314.70), 'OBJECTION!', W / 2, 170, 110, { align: 'center', sx: 1.5, ls: 4 });                  // stretched wide across the top
    serif(t, F(630.05), F(630.89), 'Objection!', 160, 560, 170, { w: 700 });                                              // the big italic one                                        // typed out like a court stenographer
    if (t >= F(610.71) && t < F(611.89)) { const k = cl((t - F(610.71)) / .12); g.save(); g.translate((1 - k) * 14 * Math.sin(t * 90), 0); shade(t, F(610.71), F(611.89), 'c', .45); land(t, F(610.71), F(611.89), 'OBJECTION!', W / 2, 620, 250, { align: 'center', from: 2 }); g.restore(); }   // slammed in with the gavel, one shake
    if (t >= F(675.10) && t < F(676.39)) { shade(t, F(675.10), F(676.39), 'r', .5); land(t, F(675.10), F(676.39), 'OBJECTION', 1700, 110, 150, { rot: Math.PI / 2, ls: 14 }); }   // down the right edge
    serif(t, F(737.30), F(738.63), '…objection.', 1840, 1040, 38, { align: 'right', a: .85 });           // a tired whisper in the corner, the fourth time
    // ---- closing: the resume lands one line per cut (sb's list #8/#11), then TOP 10, then YOUR VERDICT
    shade(t, F(882.47), F(884.22), 'l', .5); land(t, F(882.47), F(884.22), '11×', 120, 640, 300); serif(t, F(883.27), F(884.22), 'All-Star', 132, 740, 64);
    shade(t, F(884.37), F(885.52), 'r', .5); land(t, F(884.37), F(885.52), 'MVP', 1800, 640, 300, { align: 'right' });
    shade(t, F(885.67), F(886.72), 'l', .5); land(t, F(885.67), F(886.72), '3', 120, 640, 300); serif(t, F(885.87), F(886.72), 'scoring titles', 300, 600, 64);
    shade(t, F(886.87), F(888.32), 'r', .5); land(t, F(886.87), F(888.32), '2', 1800, 640, 300, { align: 'right' }); serif(t, F(887.17), F(888.32), 'assists titles', 1620, 600, 64, { align: 'right' });
    shade(t, F(905.37), F(910.17), 't', .55); land(t, F(905.37), F(910.17), 'TOP 10', W / 2, 300, 200, { align: 'center', ls: 8 }); serif(t, F(906.37), F(910.17), 'in points and in assists', W / 2, 380, 52, { align: 'center' });
    land(t, F(908.87), F(910.17), 'LEBRON · HARDEN', W / 2, 520, 110, { align: 'center', ls: 6 });
    if (t >= F(973.87) && t < INS(975.72)) { shade(t, F(973.87), INS(975.72), 'c', .6); land(t, F(973.87), INS(975.72), 'YOUR VERDICT', W / 2, 600, 210, { align: 'center', ls: 6 }); serif(t, F(974.87), INS(975.72), 'in the comments.', W / 2, 690, 60, { align: 'center' }); }
    if (t >= INS(975.72)) { const u = K.eio(cl((t - INS(975.72)) / .7)), y = lerp(600, 250, u), z = lerp(1, .68, u);   // 15 s end card: the verdict line glides up, the middle stays clear for YouTube's end-screen tiles
      g.save(); g.translate(W / 2, y); g.scale(z, z); g.font = `210px ${K.ANTON}`; g.textAlign = 'center'; g.letterSpacing = '6px'; g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 24; g.fillStyle = BONE; g.fillText('YOUR VERDICT', 0, 0);
      g.font = `italic 500 60px ${K.SERIF}`; g.letterSpacing = '0px'; g.fillText('in the comments.', 0, 90); g.restore(); }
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
    pull(t, F(31.84), F(33.30), [{ at: F(31.84), parts: [['liar.”', 1, 1.3]] }], { x: 1500, y: 640, size: 120, align: 'c', who: 'Harden, on Morey · 2023', whoAt: F(32.20) });
    // ---- logo hit then the title over the building
    if (t >= TITLE && t < TITLE + .7) { const m = K.IM.banner, u = t - TITLE, s = eo(u / .3), q = cl((t - (TITLE + .57)) / .13), z = lerp(1.09, 1, s) * (1 + .5 * q * q);
      g.save(); g.globalAlpha = .55; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); if (m) { g.save(); g.filter = `blur(${(9 * (1 - s) + 16 * q * q).toFixed(1)}px)`; g.translate(W / 2, H / 2); g.scale(z, z); g.drawImage(m, -W / 2, -H / 2, W, H); g.restore(); } flash(t, TITLE, .16); }
    if (t >= TITLE + .7 && t < TITLE + 3.6) { shade(t, TITLE + .7, TITLE + 3.6, 'c', .5);
      land(t, TITLE + .7, TITLE + 3.6, 'THE GREATEST', W / 2, 400, 96, { align: 'center', ls: 16 }); land(t, TITLE + .85, TITLE + 3.6, 'CON ARTIST', W / 2, 700, 310, { align: 'center', ls: 6 });
      serif(t, TITLE + 1.1, TITLE + 3.6, 'in NBA history?', W / 2, 820, 76, { align: 'center' }); }
    // ---- Charge 1
    shade(t, F(41.14), F(45.00), 'b', .6); land(t, F(41.14), F(45.00), 'JANUARY 30, 2018', 110, 960, 120, { ls: 6 }); serif(t, F(43.30), F(45.00), 'Houston vs. Orlando', 116, 1030, 46);
    // the freeze: two readings of one frame, your call in the silence, then the whistle
    if (t >= F(57.18) && t < F(60.90)) { shade(t, F(57.18), F(60.90), 'l', .5); shade(t, F(58.66), F(60.90), 'r', .5); }
    land(t, F(57.18), F(60.90), 'FOUL', 130, 600, 250, { ls: 6 }); serif(t, F(57.40), F(60.90), 'he fouled him', 140, 680, 44);
    land(t, F(58.66), F(60.90), 'FLOP', 1790, 600, 250, { align: 'right', ls: 6 }); serif(t, F(58.80), F(60.90), 'he jumped into him', 1780, 680, 44, { align: 'right' });
    serif(t, F(59.78), F(60.90), 'your call.', 1780, 960, 64, { align: 'right' });
    if (t >= F(62.76) && t < F(63.60)) { shade(t, F(62.76), F(63.60), 'r', .55); land(t, F(62.76), F(63.60), 'FOUL.', 1810, 720, 380, { from: 1.8, align: 'right' }); }
    // 18 free throws, one miss: the 8 gives way to a 7
    shade(t, F(75.14), F(78.00), 'r', .55);
    tally(t, F(75.14), F(75.14), F(78.00), 18, 1, 1180, 700); serif(t, F(76.40), F(78.00), '18 free throws. one miss.', 1180, 790, 52);
    // after the 2025 All-Star break: 26 and the next best at 11, small
    shade(t, F(83.96), F(86.30), 'l', .5); land(t, F(83.96), F(86.30), '26', 140, 700, 520, { col: BONE }); serif(t, F(84.74), F(86.30), 'fouls on threes', 160, 800, 54);
    serif(t, F(86.60), F(89.20), 'nobody else more than', 140, 930, 34); land(t, F(88.18), F(89.20), '11', 560, 935, 120);
    // a name line, nothing else
    // the Harden Rule
    shade(t, F(149.28), F(150.27), 'c', .45); serif(t, F(148.52), F(150.27), 'reporters called it', W / 2, 400, 52, { align: 'center' }); land(t, F(149.28), F(150.27), 'THE HARDEN RULE', W / 2, 640, 230, { align: 'center', ls: 4 });
    // OBJECTION on his celebration
    if (t >= F(161.07) && t < F(161.80)) { const j = (1 - cl((t - F(161.07)) / .25)) * 14; g.save(); g.translate(K.hash(Math.floor(t * 30)) * j - j / 2, K.hash(Math.floor(t * 30) + 7) * j - j / 2); shade(t, F(161.07), F(161.80), 'c', .55); land(t, F(161.07), F(161.80), 'OBJECTION.', W / 2, 640, 290, { align: 'center', from: 1.7, col: BONE }); g.restore(); }
    land(t, F(129.02), F(130.50), '42', 1760, 560, 300, { align: 'right' }); serif(t, F(129.20), F(130.50), 'points, that night', 1752, 640, 46, { align: 'right' });   // creative: the 42 drops in on the swish
    // the league's own words
    if (t >= F(166.31) - .1 && t < F(170.00)) { shade(t, F(166.31), F(170.00), 'l', .7);
      pull(t, F(166.32), F(170.00), [{ at: F(166.32), parts: [['changes to ', 0], ['interpretations,', 1]] }, { at: F(168.06), parts: [['not to the rules themselves.”', 0]] }], { x: 190, y: 600, size: 74, align: 'l', who: 'NBA head of referee development', whoAt: F(168.70) }); }
    // the case flips: the word turns over
    if (t >= F(176.00) && t < F(177.10)) { const p = eo((t - F(176.00)) / .35); shade(t, F(176.00), F(177.10), 'c', .5); serif(t, F(175.56), F(177.10), 'then the case', W / 2, 400, 58, { align: 'center' }); { const q = eo(cl((t - F(176.00)) / .55)); land(t, F(176.00), F(177.10), 'FLIPS', W / 2, 660, 300, { align: 'center', from: 1, sy: Math.cos(Math.PI * 2 * (1 - q)) * (q < 1 ? 1 : 1), col: q < .5 ? ROCK : BONE }); } }
    if (t >= F(210.88) - .1 && t < F(213.50)) { shade(t, F(210.88), F(213.50), 'c', .66);
      pull(t, F(210.84), F(213.50), [{ at: F(210.84), parts: [['We do not agree with their', 0]] }, { at: F(211.70), parts: [['methodology.”', 1, 1.9]] }], { x: W / 2, y: 470, size: 66, align: 'c', who: 'The NBA, to the Rockets', whoAt: F(212.30) }); }
    // ---- Charge 2
    // a legal one: the count lands beside him, left to right
    if (t >= F(239.00) && t < F(244.90)) { shade(t, F(239.00), F(244.90), 'r', .45);
      land(t, F(239.00), F(244.90), 'GATHER', 1440, 380, 90, { ls: 10 }); land(t, F(241.08), F(244.90), '1', 1480, 640, 260); land(t, F(241.62), F(244.90), '2', 1700, 640, 260);
      serif(t, F(242.75), F(244.90), 'legal.', 1490, 760, 90); }
    // the replay: the count piles up down the side, the third step in red
    if (t >= F(254.08) && t < F(257.70)) { shade(t, F(254.08), F(257.70), 'l', .55);
      land(t, F(254.08), F(257.70), 'GATHER', 110, 250, 80, { ls: 10 }); land(t, F(255.12), F(257.70), '1', 110, 520, 230); land(t, F(255.72), F(257.70), '2', 330, 520, 230); land(t, F(256.64), F(257.70), '3', 560, 560, 330, { col: RED, from: 1.8 }); }
    // 22 for 56, then the objection in the quote voice and the real average
    shade(t, F(309.59), F(319.00), 'l', .5); land(t, F(309.59), F(319.00), '22', 120, 640, 380); serif(t, F(310.25), F(319.00), 'for 56', 140, 760, 80);
    if (t >= F(316.69) && t < F(319.00)) { shade(t, F(316.69), F(319.00), 'r', .5);
      land(t, F(316.69), F(319.00), '32.5', 1800, 640, 300, { align: 'right' }); serif(t, F(317.50), F(319.00), 'points a game, same two games', 1790, 740, 46, { align: 'right' }); }
    // the one subscribe ask (sb's spot, end of Charge 2): Harden's grin frozen, the word lands on its syllable
    shade(t, F(390.95), F(394.24), 'l', .5); land(t, F(391.10), F(394.24), 'SUBSCRIBE', 120, 600, 170); serif(t, F(392.20), F(394.24), 'two charges left.', 128, 680, 54);
    // 2018-19: three numbers, three builds
    shade(t, F(360.66), F(364.58), 'b', .55); land(t, F(360.66), F(364.58), '36.1', W / 2, 860, 330, { align: 'center' }); serif(t, F(361.94), F(364.58), 'points a game', W / 2, 960, 52, { align: 'center' });
    shade(t, F(368.78), F(373.18), 'r', .55); land(t, F(368.78), F(373.18), '32', 1800, 640, 420, { align: 'right' }); serif(t, F(369.46), F(373.18), 'straight games of 30+', 1790, 740, 50, { align: 'right' });
    // ---- Charge 3
    shade(t, F(430.92), F(432.62), 'l', .55); land(t, F(430.92), F(432.62), '1-10', 120, 640, 330); serif(t, F(431.22), F(432.62), 'from the field, Game 5', 140, 740, 50);
    if (t >= F(434.44) && t < F(440.17)) { shade(t, F(434.44), F(440.17), 't', .65); const B = [[434.44, '53', 'MIN'], [435.96, '22', 'PTS'], [437.20, '9', 'REB'], [438.18, '9', 'AST']];
      B.forEach(([v, n, l], i) => { land(t, F(v), F(440.17), n, 160 + i * 360, 260, 170); land(t, F(v) + .05, F(440.17), l, 170 + i * 360, 320, 40, { ls: 10, from: 1, a: .8 }); });
    }
    if (t >= F(491.29) && t < Q15) { shade(t, F(491.29), Q15, 'r', .55); land(t, F(491.29), Q15, '$47M', 1800, 560, 260, { align: 'right' }); strike(t, F(493.60), 1800 - 560, 1800, 470); land(t, F(493.83), Q15, '−$15M', 1800, 760, 150, { align: 'right', col: RED }); serif(t, F(494.32), Q15, 'so Philly could sign two more', 1790, 840, 44, { align: 'right' }); }
    if (t >= Q15 && t < Q15 + 4.5) { shade(t, Q15, Q15 + 4.5, 'l', .78); pull(t, Q15 + .25, Q15 + 4.5, [{ at: Q15 + .25, parts: [['Sign who we needed to sign', 0]] }, { at: Q15 + 1.15, parts: [['and give me ', 0], ['whatever', 1]] }, { at: Q15 + 2.05, parts: [['is left over.”', 1]] }], { x: 110, y: 600, size: 60, align: 'l', who: 'James Harden', whoAt: Q15 + 2.6 }); }
    serif(t, F(547.91), F(549.22), 'never proven.', 1780, 1000, 70, { align: 'right' });
    // ---- Charge 4
    // Stephen A. (CLIP 19) and Nightcap (CLIP 22): offsets are seconds into each clip, read off the clip's own audio
    testimony(t, INS(644.21), INS(644.21) + 10.4, [[1.14, '“so awful,”', 560, 230, 62], [2.64, '“so bad,”', 1360, 230, 62, { align: 'right' }], [5.02, '“shave his beard”', W / 2, 400, 128, { align: 'center' }], [6.66, '“…hide his identity.”', W / 2, 480, 52, { align: 'center', a: .9 }]], 't');
    testimony(t, INS(871.56), INS(871.56) + 10.8, [[0.68, '“six turnovers”', 300, 800, 62], [5.96, '“five.”', 1620, 800, 62, { align: 'right' }], [8.82, '“more turnovers than buckets.”', W / 2, 920, 96, { align: 'center' }]], 'b');
    // the fourth-quarter board (sb note 42: show his numbers): three zeros land on "5, 6 and 7", then the minutes and the points
    if (t >= F(602.26) && t < F(610.71)) { shade(t, F(602.26), F(610.71), 'l', .76);
      serif(t, F(602.59), F(610.71), 'FOURTH QUARTERS · BOSTON 2023', 130, 300, 30, { align: 'left', it: false, w: 600, ls: 5 });
      [[604.41, 'GAME 5', 230], [605.15, 'GAME 6', 470], [605.71, 'GAME 7', 700]].forEach(([v, s, x]) => { serif(t, F(v) - .1, F(610.71), s, x, 380, 28, { align: 'center', it: false, w: 600, ls: 4 }); land(t, F(v), F(610.71), '0', x, 610, 230, { align: 'center' }); });
      { const p = eo(cl((t - F(606.27)) / .3)); if (p > 0) { g.fillStyle = ROCK; g.fillRect(130, 668, 680 * p, 4); } }
      land(t, F(606.43), F(610.71), '32 MIN', 130, 820, 120, {});
      land(t, F(609.55), F(610.71), '0 PTS', 810, 820, 120, { align: 'right', col: ROCK }); }
    if (t >= F(600.81) && t < F(602.26)) { shade(t, F(600.81), F(602.26), 'c', .55); hollow(t, F(600.81), F(602.26), '0', W / 2, 700, 560); serif(t, F(601.01), F(602.26), 'fourth-quarter points', W / 2, 800, 52, { align: 'center' }); }
    if (t >= F(627.01) && t < F(630.11)) { shade(t, F(627.01), F(630.11), 'r', .55); dots(t, F(627.01), F(630.11), 11, 3, 1790, 560); serif(t, F(627.99), F(630.11), '3 of 11 in Game 7', 1790, 660, 54, { align: 'right' }); }
    serif(t, F(635.71), F(636.71), 'Sustained.', W / 2, 560, 130, { align: 'center' });
    shade(t, F(654.03), F(657.02), 'l', .55); land(t, F(654.03), F(657.02), '13', 120, 640, 400, { col: RED }); serif(t, F(654.71), F(657.02), 'turnovers, a playoff record', 140, 740, 50);
    if (t >= F(671.10) && t < INS(674.90)) { shade(t, F(671.10), INS(674.90), 'b', .6); tally(t, F(671.10), F(673.30), INS(674.90), 27, 10, 120, 930); serif(t, F(671.90), INS(674.90), '27 threes missed in a row', 124, 1040, 46); serif(t, F(673.70), INS(674.90), 'ten of them his', 760, 1040, 46, { col: '#FF6B6B' }); }
    statCard(t);
    // "Do the math!" (sb, 15:50: "confused the shit out of me"): the sum is worked out on screen as it's said, like a receipt
    if (t >= F(738.27) && t < F(750.15)) { const a = F(738.27), b = F(750.15), X = 1200, L = 1080; shade(t, a, b, 'c', .66);
      land(t, a, b, '.433', X, 290, 104, { align: 'right' }); serif(t, a + .1, b, 'shot fouls a game, other playoff games', X + 30, 270, 34, {});
      land(t, a + .25, b, '−.29', X, 400, 104, { align: 'right' }); serif(t, a + .35, b, 'in Game 7s', X + 30, 380, 30, {});
      { const p = eo(cl((t - F(739.40)) / .25)); if (p > 0) { g.fillStyle = BONE; g.fillRect(X - 300 * p, 430, 300 * p, 4); } }
      land(t, F(739.63), b, '.14', X, 540, 104, { align: 'right' }); serif(t, F(740.41), b, 'fewer trips to the line a game', X + 30, 520, 34, {});
      land(t, F(743.67), b, '× 3', X, 650, 104, { align: 'right' }); serif(t, F(744.03), b, 'free throws, all made', X + 30, 630, 34, {});
      { const p = eo(cl((t - F(745.63)) / .25)); if (p > 0) { g.fillStyle = ROCK; g.fillRect(X - 300 * p, 680, 300 * p, 4); } }
      const sh = 1 - .55 * K.eio(cl((t - F(748.79)) / .45));   // "explains nothing": the answer shrinks
      land(t, F(745.87), b, '0.42', X, 800, 130 * sh, { align: 'right', col: ROCK }); serif(t, F(746.87), b, 'points a game', X + 30, 780, 40 * sh, {}); }
    // .433 then .29: a chart that builds as it's said (sb's list #9). The second bar starts at the first one's height and drops; the lost part burns off red.
    if (t >= F(729.60) && t < F(737.30)) { const a = F(729.60), b = F(737.30), d = F(733.80), e = F(735.20); shade(t, a, b, 'c', .62);
      const base = 860, k = 1200, h1 = .433 * k, h2 = .29 * k, x1 = 720, x2 = 1200, bw = 210;
      const push = K.eio(cl((t - d) / .6)) * (1 - K.eio(cl((t - e - .2) / .7))), z = 1 + .07 * push;   // lean in on the drop, ease back out for the verdict
      g.save(); g.translate(x2, base - h2); g.scale(z, z); g.translate(-x2, -(base - h2));
      g.globalAlpha = eo(cl((t - a) / .25)); g.fillStyle = 'rgba(241,238,230,.35)'; g.fillRect(560, base, 860, 3);                       // the floor line
      const g1 = K.eio(cl((t - a) / .55)); g.fillStyle = BONE; g.globalAlpha = .94; g.fillRect(x1 - bw / 2, base - h1 * g1, bw, h1 * g1);
      if (t >= a + .3) { const q = eo(cl((t - a - .9) / .6)); g.globalAlpha = 1; land(t, a + .3, b, '.433', x1, base - h1 - 30, 120, { align: 'center' }); }
      if (t >= d - .15) { const u = K.eio(cl((t - d) / .5)), hh = lerp(h1, h2, u), burn = cl((t - d - .5) / .6);
        g.globalAlpha = .94; g.fillStyle = BONE; g.fillRect(x2 - bw / 2, base - hh, bw, hh);
        if (u > 0) { g.globalAlpha = .9 * (1 - burn); g.strokeStyle = RED; g.lineWidth = 4; g.setLineDash([14, 10]); g.strokeRect(x2 - bw / 2, base - h1, bw, h1 - h2); g.setLineDash([]); g.fillStyle = RED; g.globalAlpha = .28 * (1 - burn); g.fillRect(x2 - bw / 2, base - h1, bw, (h1 - h2) * u); }
        g.globalAlpha = 1; land(t, d + .5, b, '.29', x2, base - h2 - 30, 120, { align: 'center' }); }
      g.restore();
      serif(t, a + .9, b, 'shooting fouls a game, other playoff games', x1, base + 62, 32, { align: 'center' });
      serif(t, d + .2, b, 'in Game 7s', x2, base + 62, 32, { align: 'center' });
      land(t, e, b, '−32%', x2 + 330, base - h1 + 120, 130, { align: 'center', col: RED }); }
    // (the old "< ½ point / over seven games" card is gone: the worked sum above says it, and "over seven games" was what confused sb)
    // sb notes 43-44: the old small italic line was lost on the floor. Now it lands big in the dark top corner on "whistle", over the live play
    if (t >= F(769.47) && t < F(771.13)) { shade(t, F(769.47), F(771.13), 't', .62); land(t, F(769.53), F(771.13), 'NO WHISTLE.', 1790, 250, 150, { align: 'right' }); serif(t, F(769.67), F(771.13), 'Kirkland keeps it in his mouth', 1786, 320, 40, { align: 'right' }); }
    serif(t, F(547.90), F(549.05), 'Harden\u2019s account. Never proven.', W / 2, 1010, 44, { align: 'center' });   // under Shams's post
    // the NBA's own headline rides in over the footage instead of sitting alone on a black screen (pre-master review, weakest sequence #1)
    { const a = F(138.06), b = F(143.38), m = K.IM.r10; if (m && t >= a - .2 && t < b) { const p = eo(cl((t - a + .2) / .35)), q = t > b - .2 ? eo(cl((b - t) / .2)) : 1, sc = 1.9, w = 740 * sc, h = 95 * sc, x = (W - w) / 2, y = 790 + (1 - p) * 60;
      g.save(); g.globalAlpha = p * q; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 40; g.shadowOffsetY = 12; g.fillStyle = '#fff'; g.fillRect(x - 24, y - 18, w + 48, h + 36); g.shadowColor = 'transparent'; g.drawImage(m, 140, 905, 740, 95, x, y, w, h); g.restore();
      if (p >= 1) K.pen(t, F(142.43), x + (552 - 140) * sc, x + (876 - 140) * sc, y + (958 - 905) * sc - 4, 44); } }
    // note 46: "Start four games earlier!" the tape rewinds and the game counter runs back from 5 to 1
    { const a = F(611.61), b = F(613.47); if (t >= F(610.99) && t < b) { const u = cl((t - a) / (b - a)), n = Math.max(1, 5 - Math.floor(u * 5.2)), sh = t >= a, q = t > b - .2 ? (b - t) / .2 : 1;
      g.save(); g.globalAlpha = q; g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, 0, W, H);
      for (let i = 0; i < 6; i++) { const y = ((t * 900 + i * 197) % (H + 40)) - 20; g.fillStyle = 'rgba(255,255,255,.07)'; g.fillRect(0, y, W, 6 + (i % 3) * 4); }   // tape lines rolling through
      if (sh) { g.font = `150px ${K.ANTON}`; g.textAlign = 'right'; g.fillStyle = BONE; g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 20; g.fillText('\u25C0\u25C0', W - 110, 250);
      g.fillText('GAME ' + n, W - 110, 420); g.font = `italic 500 52px ${K.SERIF}`; g.fillText('2023, Boston vs Philadelphia', W - 114, 500); } g.restore(); } }
    // 12:46: the 45 lands on the word, over Harden in Game 1 (it pays off in CLIP 17: "Harden's got forty-five!")
    if (t >= F(616.11) && t < F(617.95)) { shade(t, F(616.11), F(617.95), 'l', .55); land(t, F(616.11), F(617.95), '45', 110, 620, 380, { col: RED, from: 1.8 }); serif(t, F(616.45), F(617.95), 'points in Game 1, in Boston', 118, 720, 50); }
    // 16:53: Arenas's number as a board over three of the games it counts (the podcast comes back for his own words)
    { const a = F(803.63), b = F(812.37); if (t >= a && t < b) { const q = t > b - .25 ? (b - t) / .25 : 1, inn = eo(cl((t - a) / .35));
      const G = [['Game 5 \u00B7 2015 West finals', '2-of-11, 13 turnovers', 803.63], ['Game 7 \u00B7 2023, Boston', '3-of-11', 806.43], ['Game 7 \u00B7 2025, Denver', '2-of-8', 808.43]];
      g.save(); g.globalAlpha = q; const gr = g.createLinearGradient(W * .42, 0, W, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.35, 'rgba(0,0,0,.72)'); gr.addColorStop(1, 'rgba(0,0,0,.82)'); g.fillStyle = gr; g.globalAlpha = q * inn; g.fillRect(0, 0, W, H); g.globalAlpha = q;
      const X0 = 1020, XL = 1800, rows = [['HARDEN', 55, 805.23, RED], ['LEBRON', 9, 808.93, BONE], ['CURRY', 8, 810.23, BONE], ['DURANT', 4, 811.13, BONE]];
      g.font = `600 30px ${K.SERIF}`; g.letterSpacing = '4px'; g.fillStyle = BONE; g.textAlign = 'left'; g.globalAlpha = q * inn; g.fillText('PLAYOFF GAMES WITH 5 OR FEWER MADE FG', X0, 205); g.globalAlpha = q;
      rows.forEach(([nm, v, at, col], i) => { const p = eo(cl((t - F(at)) / .5)); if (p <= 0) return; const y = 330 + i * 170, n = Math.round(v * p), wb = (XL - X0 - 230) * v / 55 * p;
        g.globalAlpha = q * cl(p * 2); g.font = `64px ${K.ANTON}`; g.letterSpacing = '3px'; g.fillStyle = BONE; g.fillText(nm, X0, y);
        g.fillStyle = col; g.fillRect(X0, y + 24, Math.max(6, wb), i ? 26 : 40); g.font = `${i ? 110 : 190}px ${K.ANTON}`; g.letterSpacing = '0px'; g.textAlign = 'right'; g.fillText(String(n), XL, y + (i ? 40 : 90)); g.textAlign = 'left'; });
      const c = G.filter(r => t >= F(r[2])).pop(); if (c) { g.globalAlpha = q; g.font = `italic 500 44px ${K.SERIF}`; g.fillStyle = BONE; g.shadowColor = 'rgba(0,0,0,.8)'; g.shadowBlur = 14; g.fillText(c[0], 110, 120); g.font = `600 36px ${K.SERIF}`; g.fillText('Harden: ' + c[1], 110, 170); }
      g.restore(); } }
    // creative pass, batch 2: TRADED. slams in on the word; a year later it slams in again and AGAIN. lands under it (the repeat is the joke)
    if (t >= F(414.14) && t < F(415.40)) { shade(t, F(414.14), F(415.40), 't', .6); land(t, F(414.14), F(415.40), 'TRADED.', 940, 250, 190, { align: 'right', from: 1.9, rot: -.03, ls: 4 }); }
    if (t >= F(446.46) && t < F(447.80)) { shade(t, F(446.46), F(447.80), 't', .6); land(t, F(446.46), F(447.80), 'TRADED.', 940, 250, 190, { align: 'right', from: 1.9, rot: -.03, ls: 4 }); land(t, F(446.78), F(447.80), 'AGAIN.', 990, 250, 190, { align: 'left', from: 1.9, rot: .03, ls: 4, col: ROCK }); }
    if (t >= F(783.00) && t < F(787.68)) { shade(t, F(783.00), F(787.68), 'b', .6); land(t, F(783.00), F(787.68), '−5', 140, 960, 220); land(t, F(785.58), F(787.68), '−7', 520, 960, 220, { col: RED }); serif(t, F(783.19), F(787.68), 'Clippers 43, Denver 48... then 50', 150, 1030, 40); }
    shade(t, F(839.83), F(841.93), 'r', .55); land(t, F(839.83), F(841.93), '11-13', 1800, 620, 220, { align: 'right' }); serif(t, F(840.53), F(841.93), 'at the line, Game 7', 1790, 710, 48, { align: 'right' });
    shade(t, F(864.23), F(868.63), 'l', .55); land(t, F(864.23), F(868.63), '17.9%', 120, 600, 220); serif(t, F(865.43), F(868.63), 'from three, with 17 turnovers in four games', 130, 690, 46);
  }

  // Haberstroh's Game 7 ranks, set like a broadcast stat card (sb: "show it like actual stat card")
  function statCard(t) {
    const a = F(705.20), b = F(714.20); if (t < a || t >= b) return; const p = eo((t - a) / .3), x = 1060, y = 230, w = 780, rh = 150;
    shade(t, a, b, 'r', .55); g.save(); g.globalAlpha = p; g.translate((1 - p) * 40, 0);
    g.fillStyle = 'rgba(10,10,14,.82)'; g.fillRect(x, y, w, 150 + rh * 3); 
    g.font = `34px ${K.ANTON}`; g.letterSpacing = '6px'; g.fillStyle = BONE; g.textAlign = 'left'; g.fillText('JAMES HARDEN · GAME 7s', x + 48, y + 64);
    g.letterSpacing = '0px'; g.font = `italic 500 28px ${K.SERIF}`; g.fillStyle = 'rgba(241,237,227,.7)'; g.fillText('rank among 95 players with 5+ Game 7s since 1983-84', x + 48, y + 108); g.restore();
    const R = [[707.22, '1ST', 'STEALS', ''], [708.70, '4TH', 'ASSISTS', 'ahead of Jokic, Bird and LeBron'], [712.06, 'T-', 'BLOCKS', 'tied with Tim Duncan']];
    R.forEach(([v, n, l, note], i) => { const ry = y + 150 + i * rh; if (t < F(v)) return;
      g.save(); g.globalAlpha = p * .25; g.fillStyle = BONE; g.fillRect(x + 40, ry, w - 80, 1.5); g.restore();
      land(t, F(v), b, n, x + 48, ry + 112, 96, { from: 1.25 }); land(t, F(v) + .05, b, l, x + 270, ry + 72, 44, { ls: 6, from: 1 });
      if (note) serif(t, F(v) + (i === 1 ? .66 : .3), b, note, x + 272, ry + 118, 30); });
  }

  // ---- the Houston Harden scale: 36.1, the player every team traded for, then what each franchise got.
  // Points a game over his whole stay with each team (Basketball-Reference, checked 2026-12-31). One row that grows; no extra big number (Charge 3 already has three of those).
  const TEAMS = [['HOUSTON ’19', '36.1', BONE], ['BROOKLYN', '23.4', BONE], ['PHILADELPHIA', '21.0', '#2D8FE0'], ['CLIPPERS', '21.1', '#E8464A'], ['CLEVELAND', '20.1', '#FDBB30']];
  const STEPS = [[414.62, 422.12, 1, 414.72, 'points a game in Brooklyn'], [471.17, 475.42, 2, 472.47], [554.12, 556.32, 3, 555.22], [556.32, 559.27, 4, 556.77]];   // [from, to, team, lands on its word, unit line]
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
    const a = F(576.83), b = F(582.24), hou = F(579.53); if (t < a || t >= b) return; shade(t, a, b, 'c', .55);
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
  const MARKS = [[55.15, 1, 980, 1015, 130], [301.45, 2, 610, 1010, 120], [721.90, 1, 980, 1015, 130], [778.27, 3, 1045, 972, 82]];   // Utah's marker removed (sb: wrong spot)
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


  // ---- the charge cards (sb, 2026-12-31): the live picture shrinks into a print pinned to an evidence board in that charge's team colour,
  // a torn paper label under it. Four boards, four colours, the photo tilts a different way each time. The footage keeps playing inside the print.
  const CARDS = [
    [35.87, 39.80, 1, 'THE REFEREES', '#8E1328', -4.5, .42],    // Houston red: the Orlando night
    [213.69, 219.10, 2, 'THE DEFENDERS', '#0E2240', 3.5, .58],  // Utah navy: the defenders' side of the floor
    [394.68, 398.99, 3, 'THE FRANCHISES', '#1E1E22', -2, .5],    // Brooklyn black: the first team that paid
    [593.11, 598.26, 4, 'HIMSELF', '#5A1A2C', 4, .4],            // Cleveland wine: where it ends
    // the verdicts: each charge's board comes back with what the court found, written on a second strip as it's said
    [911.37, 916.27, 1, 'THE REFEREES', '#8E1328', 3, .5, 'GUILTY*', 913.07, '*of working them. Not of breaking a rule.', 914.27],
    [916.37, 923.57, 2, 'THE DEFENDERS', '#0E2240', -3, .5, 'NOT GUILTY', 917.67, 'they lost to a real move', 921.47],
    [923.77, 928.87, 3, 'THE FRANCHISES', '#1E1E22', 2.5, .5, 'NOT PROVEN', 925.27, 'they bought him anyway', 927.77],
    [929.07, 935.77, 4, 'HIMSELF', '#5A1A2C', -2, .5, 'GUILTY?', 930.57, 'small sample, two Game 7 wins pushing back', 932.57],
  ];
  const SNAP = document.createElement('canvas'); SNAP.width = W; SNAP.height = H; const sg = SNAP.getContext('2d');
  const GRAIN = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'), d = x.createImageData(256, 256);
    for (let i = 0; i < 256 * 256; i++) { const v = 128 + (K.hash(i * 1.37) - .5) * 60; d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 22; } x.putImageData(d, 0, 0); return c; })();
  function torn(x0, y0, x1, y1, seed) { // a paper strip with ragged short ends and slightly wavy long edges
    g.beginPath(); g.moveTo(x0, y0);
    for (let i = 1; i <= 24; i++) g.lineTo(x0 + (x1 - x0) * i / 24, y0 + (K.hash(seed + i) - .5) * 3);
    for (let i = 1; i <= 10; i++) g.lineTo(x1 + (K.hash(seed + 40 + i) - .5) * 16, y0 + (y1 - y0) * i / 10);
    for (let i = 23; i >= 0; i--) g.lineTo(x0 + (x1 - x0) * i / 24, y1 + (K.hash(seed + 80 + i) - .5) * 3);
    for (let i = 9; i >= 1; i--) g.lineTo(x0 + (K.hash(seed + 120 + i) - .5) * 16, y0 + (y1 - y0) * i / 10);
    g.closePath();
  }
  function caseCard(t) {
    for (const [va, vb, n, title, col, tilt, cxr, vd, vat, vnote, vnat] of CARDS) {
      const a = F(va), b = F(vb); if (t < a || t >= b) continue;
      const u = K.eio(cl((t - a) / .5)), sc = lerp(1, .6, u), rot = tilt * .6 * Math.PI / 180 * u, cx = lerp(W / 2, W * cxr, u), cy = lerp(H / 2, H * .40, u);
      sg.setTransform(1, 0, 0, 1, 0, 0); sg.drawImage(g.canvas, 0, 0);                       // this frame of the footage becomes the print
      const bg = g.createRadialGradient(W / 2, H * .45, 200, W / 2, H / 2, 1250); bg.addColorStop(0, col); bg.addColorStop(1, '#050506');
      g.save(); g.globalAlpha = u; g.fillStyle = bg; g.fillRect(0, 0, W, H); g.fillStyle = g.createPattern(GRAIN, 'repeat'); g.fillRect(0, 0, W, H); g.restore();
      const pw = W * sc, ph = H * sc, bd = 26 * u;
      g.save(); g.translate(cx, cy); g.rotate(rot);
      g.shadowColor = `rgba(0,0,0,${.6 * u})`; g.shadowBlur = 50 * u; g.shadowOffsetY = 22 * u; g.fillStyle = '#F1EEE6'; g.fillRect(-pw / 2 - bd, -ph / 2 - bd, pw + bd * 2, ph + bd * 2 + 40 * u);   // the print, a wider bottom margin
      g.shadowColor = 'transparent'; g.drawImage(SNAP, -pw / 2, -ph / 2, pw, ph);
      g.restore();
      // the pin, pressed in as the print lands
      const pp = K.eo(cl((t - a - .42) / .14)); if (pp > 0) {
        const px = cx + Math.sin(rot) * (ph / 2 + bd - 18), py = cy - Math.cos(rot) * (ph / 2 + bd - 18), r = 15 * (1.35 - .35 * pp);
        g.save(); g.globalAlpha = pp; g.fillStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.ellipse(px + 7, py + 9, r * 1.05, r * .8, 0, 0, 7); g.fill();
        const pg = g.createRadialGradient(px - r * .35, py - r * .4, 1, px, py, r); pg.addColorStop(0, '#FF8A80'); pg.addColorStop(.45, '#D91F26'); pg.addColorStop(1, '#6E0A0E');
        g.fillStyle = pg; g.beginPath(); g.arc(px, py, r, 0, 7); g.fill(); g.restore(); }
      // the torn label, laid across the bottom edge at its own angle
      const lp = K.eo(cl((t - a - .52) / .18)); if (lp > 0) {
        g.save(); g.font = `150px ${K.ANTON}`; const tw = g.measureText(title).width, lw = Math.max(tw + 140, 600), lh = 250;
        const off = ph / 2 + bd + lh / 2 - 36, lx = cx - Math.sin(rot) * off, ly = cy + Math.cos(rot) * off;
        g.translate(lx, ly + (1 - lp) * 30); g.rotate(-tilt * .6 * Math.PI / 180); g.globalAlpha = lp;
        g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 24; g.shadowOffsetY = 10; g.fillStyle = '#ECE4D2'; torn(-lw / 2, -lh / 2, lw / 2, lh / 2, n * 17); g.fill(); g.shadowColor = 'transparent';
        g.fillStyle = 'rgba(120,90,40,.10)'; g.fillRect(-lw / 2, lh / 2 - 26, lw, 18);                                          // a faint crease
        g.textBaseline = 'alphabetic'; g.textAlign = 'center';
        g.fillStyle = ROCK; g.font = `52px ${K.ANTON}`; if ('letterSpacing' in g) g.letterSpacing = '16px'; g.fillText('CHARGE ' + n, 8, -lh / 2 + 76);
        if ('letterSpacing' in g) g.letterSpacing = '2px'; g.fillStyle = '#17130E'; g.font = `150px ${K.ANTON}`; g.fillText(title, 0, lh / 2 - 34);
        g.restore(); }
      if (vd && t >= F(vat)) { const q = K.eo(cl((t - F(vat)) / .16)), y0 = cy + 150;   // the verdict lands like a pen hitting paper: fast, a little overshoot
        g.save(); g.translate(cx + W * .5 * .5 - 150, y0); g.rotate((-8 + tilt) * Math.PI / 180); g.scale(lerp(1.25, 1, q), lerp(1.25, 1, q)); g.globalAlpha = q;
        g.font = `120px ${K.ANTON}`; const vw = g.measureText(vd).width + 90; g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 20; g.shadowOffsetY = 8; g.fillStyle = '#ECE4D2'; torn(-vw / 2, -82, vw / 2, 70, n * 31); g.fill(); g.shadowColor = 'transparent';
        g.fillStyle = vd.startsWith('NOT') ? '#17130E' : '#B3122E'; g.textAlign = 'center'; if ('letterSpacing' in g) g.letterSpacing = '3px'; g.fillText(vd, 0, 42); g.restore();
        if (vnote) serif(t, F(vnat), F(vb), vnote, cx, H - 40, 40, { align: 'center' }); }
    }
  }
  const TR = [
    [96.300, 'whipR', ['2025', '50 vs Detroit']], [107.500, 'whipL', ['2018', '60 vs Orlando']],
    [241.633, 'whipR', ['2019-20', 'Houston']], [246.733, 'whipL', ['2018', 'West finals, Game 7']],
    [535.900, 'dip', ['DECEMBER 2020', 'Houston']],
    [726.900, 'whipR', null], [737.833, 'tag', null], [743.567, 'whipL', ['2018-19', 'Houston']], [745.467, 'whipR', ['2025', 'Game 7, Denver']], [753.867, 'dip', ['2023', 'East semis, Boston']],
    [1065.500, 'whipR', ['2025', 'Game 7, Denver']], [1068.700, 'whipL', ['2026', 'Game 7 vs Toronto']], [1086.300, 'whipR', ['2026', 'vs Detroit, Game 5']], [1091.500, 'tag', ['GAME 7', 'in Detroit']], [1097.600, 'whipL', ['2026', 'swept by the Knicks']],
  ];
  const FX = [
    ['shake', F(62.62), F(62.62) + .35, 26],                // "Foul." the whistle lands like a hit
    ['punch', F(159.30), F(160.65), 1.2, .86, .52],          // "like he'd hit a game winner": in on the celebration
    ['punch', F(304.36), F(306.90), 1.25, .82, .32],          // "waiting in line behind Harden at the grocery store": in on the two of them
    ['punch', F(552.44), F(553.90), 1.25, .42, .35],          // "...was the one who got conned": in on his face
    ['shake', F(782.33), F(782.33) + .3, 18],                // "never got back to box him out."
    // batch 2
    ['punch', F(208.36), F(210.80), 1.18, .3, .35],          // "The league's answer fit in one sentence": in on Harden, the music cuts out
    ['punch', F(279.76), F(283.70), 1.15, .58, .3],          // "a surprise witness took the stand": in on Curry
    ['shake', F(357.44), F(357.44) + .35, 16],               // "was absurd."
    ['punch', F(474.40), F(475.80), 1.2, .5, .45],           // "he bought him again": in on the jersey photo
    ['punch', F(513.02), F(514.40), 1.25, .38, .45],         // "became the villain": in on Morey
    ['shake', F(663.71), F(663.71) + .3, 14],                // Lil B's "based God curse."
    ['punch', F(664.73), F(666.80), 1.1, .5, .45],          // "Hours later, he offered to lift it": in on "lift the curse"
    ['punch', F(687.25), F(690.00), 1.25, .5, .55],          // "the first player ever to lose a Game 7 with 4 different teams": in on the four jerseys
    ['punch', F(833.95), F(836.40), 1.25, .3, .32],          // "2026 punched a hole in the theory"
    ['punch', F(962.97), F(965.55), 1.15, .45, .35],         // "his biggest victim might be James Harden": in on his face, music out
  ];
  window.renderOut = function (t) {
    t = cl(+t || 0, 0, DUR - .001); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'none';
    const s = K.picture(t), o = s.o || {};
    if (o.img) { const p = pageFor(s); if (p) page(p.img, t, s.t0, s.d, p.keys, { blur: p.blur, marks: p.marks, circles: p.circles, crop: p.crop }); }
    if (o.ph === 'R-3') missing('R-3', 'Harden fouled on threes after the 2025 All-Star break');
    if (o.ph === 'SMART') missing('SMART', 'Smart slides for the charge, Harden stops; then the shimmy and the brick (Oct 18, 2022)');
    if (o.ph === 'FT') missing('R-1 FT', 'Harden at the free-throw line, Jan. 30, 2018 vs Orlando');
    if (o.end) { g.fillStyle = '#000'; g.fillRect(0, 0, W, H); }
    if (o.flash) flash(t, s.t0, .12);
    if (o.freeze) for (const [vo, n, x, y, S] of MARKS) if (Math.abs(F(vo) - s.t0) < .05) tent(t, s, n, x, y, S);
    if (o.snap) flash(t, s.t0, .1);   // the camera flash on the frame the shutter clicks
    // the cold open stays in colour (sb, 2026-12-31: the rapid-fire open replaced it); black and white only for the closing walk-up and the shutter freezes
    { const a = F(877.47), b = F(881.47); if (t >= a && t < b) { sg.setTransform(1, 0, 0, 1, 0, 0); sg.drawImage(g.canvas, 0, 0); g.save(); g.filter = 'grayscale(1) contrast(1.14) brightness(.9)'; g.drawImage(SNAP, 0, 0); g.restore(); } }
    // creative pass (sb, 2026-12-31: "edit like a creative editor"): punch-ins on reactions, a jolt on the hard hits. [kind, film start, film end, zoom/amp, cx, cy]
    for (const [kind, a, b, z, cx, cy] of FX) { if (t < a || t >= b) continue; sg.setTransform(1, 0, 0, 1, 0, 0); sg.drawImage(g.canvas, 0, 0); g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
      if (kind === 'punch') { const p = eo(cl((t - a) / .14)), s = 1 + (z - 1) * p, X = cx * W, Y = cy * H; g.translate(X, Y); g.scale(s, s); g.translate(-X, -Y); if (p < 1) g.filter = `blur(${((1 - p) * 4).toFixed(1)}px)`; }
      else { const f = Math.floor(t * 30), d = (1 - (t - a) / (b - a)) * z; g.translate(W / 2 + (K.hash(f) - .5) * d, H / 2 + (K.hash(f + 9) - .5) * d); g.scale(1.04, 1.04); g.translate(-W / 2, -H / 2); }
      g.drawImage(SNAP, 0, 0); g.restore(); }
    // transitions (sb, 2026-12-31: "we just switch shit ... dont want it feel like we just spamming highlights"): a whip pan on a jump between games or eras,
    // a dip to black on the chapter turn, and a small tag on the new shot saying where we landed. [film time of the cut, kind, tag]
    for (const [T, kind, tag] of TR) {
      const d = (t - T) / .14;
      if (kind !== 'tag' && d > -1 && d < 1) { sg.setTransform(1, 0, 0, 1, 0, 0); sg.drawImage(g.canvas, 0, 0); g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
        if (kind === 'dip') { g.fillStyle = `rgba(0,0,0,${(1 - Math.abs(d)).toFixed(3)})`; g.fillRect(0, 0, W, H); }
        else { const dir = kind === 'whipL' ? -1 : 1, e = d < 0 ? -eo(1 + d) * 0 + -(1 - (1 - (1 + d)) ** 2) * 0 : 0, off = d < 0 ? -dir * W * .45 * (1 + d) ** 2 : dir * W * .45 * (1 - d) ** 2, sm = W * .03 * (1 - Math.abs(d) * .6);
          g.fillStyle = '#000'; g.fillRect(0, 0, W, H); for (let i = -3; i <= 3; i++) for (const k of [-1, 0, 1]) { g.globalAlpha = .24; g.drawImage(SNAP, off + i * sm + k * W, 0); } }
        g.restore(); }
      if (tag && t >= T && t < T + 1.9) { const p = eo(cl((t - T - .12) / .3)), q = t > T + 1.6 ? (T + 1.9 - t) / .3 : 1; if (p > 0) { g.save(); g.globalAlpha = p * q;
        g.fillStyle = RED; g.fillRect(60, 64, 6, 52); g.font = `40px ${K.ANTON}`; g.letterSpacing = '3px'; g.fillStyle = BONE; g.shadowColor = 'rgba(0,0,0,.85)'; g.shadowBlur = 16; g.textAlign = 'left'; g.fillText(tag[0], 82 - (1 - p) * 20, 102);
        if (tag[1]) { g.font = `italic 500 30px ${K.SERIF}`; g.letterSpacing = '0px'; g.fillText(tag[1], 84 - (1 - p) * 20, 146); } g.restore(); } }
    }
    caseCard(t);
    type(t);
    for (const [a, b, n, at, unit] of STEPS) scaleRow(t, a, b, n, at, unit);
    scaleAll(t);
  };
  window.VH_SCENES = [['Cold open', 0], ['Logo and title', TITLE], ['Charge 1: Exhibit 1, the 60-point night', F(35.30)], ['The freeze: your call', F(55.15)], ['Free throws and fouled threes', F(74.80)],
    ['Bickerstaff', F(91.30)], ['Flopping warning and fine', F(104.20)], ['Drew League and Arenas', F(116.69)], ['The Harden Rule', F(137.48)], ['The bonus question and the whistle', F(152.24)],
    ['Objection', F(160.65)], ['The case flips: Morey and the memo', F(175.10)], ['Charge 2: the defenders', F(213.50)], ['Exhibit 2: the step-back rule', F(224.20)], ['Utah: is this legal?', F(244.90)], ['Iguodala and the refs', F(264.80)], ['Curry takes the stand', F(278.60)], ['Bledsoe', F(292.50)], ['Smart', F(319.00)], ['The crackdown: D\'Antoni and Harden', F(342.58)], ['2018-19 and Westbrook', F(355.18)], ['Charge 3: the franchises', F(394.26)], ['Houston: can\'t be fixed', F(401.32)], ['Brooklyn', F(412.92)], ['Morey, twice', F(447.82)], ['Philadelphia: Embiid', F(471.07)], ['The pay cut and Arenas', F(489.12)], ['Liar: Morey and Kyrie', F(510.37)], ['Clippers and Cleveland', F(554.12)], ['Charge 4: himself', F(593.11)], ['Boston 2023', F(598.26)], ['2015 and Lil B', F(644.71)], ['2018: 27 straight', F(666.70)], ['Denver 2025 and StatMuse', F(679.60)], ['Haberstroh\'s study', F(691.80)], ['Film room: Denver', F(750.16)], ['Arenas and his own words', F(792.38)], ['2026', F(832.53)], ['Knicks sweep and the co-star', F(861.43)], ['End of this pass', END]].map(([name, t0], i, a) => ({ name, t0, t1: a[i + 1] ? a[i + 1][1] : DUR }));
  (async () => { await Promise.all([K.fonts, K.img('banner', 'banner.png'), ...['r13', 'morey', 'r5', 'r6w', 'r8', 'r10', 'd5', 'd6', 'f14c', 'f15', 't7', 't1', 't8', 'h5b', 'h5c', 'h8'].map(n => K.img(n, 'img/' + n + (n === 'morey' || n === 'r5' ? '.jpg' : '.png'))), ...['f3w', 'f3c', 'f8hm', 'f8p', 'f9t', 'f9l', 'f10j', 'f10p', 'f18'].map(n => K.img(n, 'img/' + n + '.jpg')), K.loadPic(0)]);
    window.READY = true; for (let i = 1; i < K.PIC.length; i++) await K.loadPic(i); })();
})();
