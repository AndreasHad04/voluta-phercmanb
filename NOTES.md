# Notes on VOLUTA PHerc. MANB: how it was made and what I measured

**This is a first pass, not a finished scroll.** 17 to 18 % of the papyrus is on none of the turns (16 % when the smaller second layers count too), that means none within 77 um. Within 50 um it's 37 %. In many places a turn jumps onto the neighbouring sheet. A step across the layers that carries mark 5 comes about every 1.6 cm of line (63.5 m on 24 planes), and with the places of marks 5 and 6 left out a turn still jumps about once every 14 cm.
2.2 % of the area carries the mark for a step across the layers and 2.0 % the mark for no papyrus. 2.5 % runs over holes where no sheet was found, 0.2 % is stretched, and on 18 % the number of the turn is in doubt.
All of that is marked node by node. Look at the spot in the scan before you build on it.

The [README](README.md) is the short version, [METHOD.md](https://github.com/AndreasHad04/voluta/blob/main/METHOD.md) says how my scrolls are made. This is the long one.

[![The unrolled strip of PHerc. MANB, doubtful places in colour](figures/strip.jpg)](https://andreashad04.github.io/voluta-phercmanb/)

*The strip in 3 rows, 3.4 m with its gaps, from the outermost turn (top left) to the core (bottom right), with the numbers of the turns. Below, the framed piece from near, 7.1 cm wide.
In colour what this set doubts itself: violet lies over a hole, yellow is stretched, orange is where the number is in doubt, red is where the surface steps across the layers, and under white there's no papyrus. A place without colour can be wrong too. Of turns 50 and 51 there are pieces and no more, and 39 and 60 % of these run through air. The hole that runs along turn 22 lies at the sharp fold of the scroll.*

The strip in the browser, nothing to install: <https://andreashad04.github.io/voluta-phercmanb/>

[![The closed scroll rolls open, a film of 23 seconds](figures/film.jpg)](https://andreashad04.github.io/voluta-phercmanb/film/)

*23 seconds, the closed scroll rolls open turn by turn. Shape and papyrus come from the scan and these meshes, faults included. The colours, the light and the table are added. It was made before the numbers were mended and before the last places went out.*

## Why

PHerc. MANB is a carbonised papyrus scroll from Herculaneum, and it's still rolled up. A voluta is one turn of a rolled papyrus. Sheets are usually traced by hand or from a hand set seed, piece by piece. I wanted to know what happens when a computer counts all sheets of a scroll at once,
without a traced surface or a seed, and where that breaks. The only thing set by hand is the centre line of the scroll, 379 points by David Josey, public data of the Vesuvius Challenge.

## Doubtful places stay in and are marked

In my older sets I cut a place out when the scan said that the surface had left its sheet there. That took away good papyrus too. So here such places stay in, and `mark.tif` in every mesh folder says for every node what stands behind it:

| mark | what it says | share of the area |
|---|---|---|
| 1 | found on papyrus | 75 % |
| 2 | runs on over a hole, both sides of it have this number | 2.5 % |
| 3 | stretched more than 1.5 times, or an edge of its square is longer than 0.6 mm | 0.2 % |
| 4 | the number is in doubt: the winding model contradicts it, it lies beside a place marked 5 or beside a border where I changed the numbers, the surface slants across the layers, or a sheet without a number lies between this turn and the next one | 18 % |
| 5 | a step across the layers was found here, so the surface very likely goes over to another sheet | 2.2 % |
| 6 | the scan shows no papyrus here, the surface runs through air | 2.0 % |

Leave out 5 and 6 and 4,365 of the 4,557 cm2 are left, nearly the surfaces that were checked in the random windows further down.

Three things are out, because the scan shows no papyrus there: 13.0 cm2 where the masked scan holds nothing at all, 0.6 cm2 on or beside the sample holder, and 2.0 cm2 that lay on the even wall of the case. Most of that had mark 6 before.

What it brings, by a public test. The team's annotators followed 413 papyrus fibres through this scroll by hand, 20.8 m. They never went into the count, but I chose the settings that mended the numbers with them (step 7 below), so this is no blind test. The program spiral-fit-repair by Abd Elilah Tauil, unchanged, asks how much of their length has a turn, and how much of it keeps one number to within a quarter, a half or one turn:

| set | has a turn | within a quarter | within a half | within one turn |
|---|---|---|---|---|
| before the numbers were mended, a node every 32 voxels (not in this release) | 90.5 % | 62.6 % | 76.5 % | 84.7 % |
| now, without the places marked 5 and 6, a node every 32 voxels | 85.9 % | 63.3 % | 75.8 % | 81.4 % |
| `turns/`, a node every 64 voxels | 87.3 % | 63.5 % | 76.9 % | 82.7 % |
| `PHercMANB_turns_fine.zip`, a node every 32 voxels | 89.2 % | 65.1 % | 78.4 % | 84.3 % |

Within half a turn and closer the mended numbers do better, within a whole turn they don't. The loss sits where parts with a new number meet parts with the old one. The test sees places where fibres were followed, and nothing else. It's also the reason why the doubtful places stay in, so what they bring here is no independent result.

## What I tried

1. **Winding phase.** The public winding surface model v3 runs over the scan at 9.6 um in tiles of 192 voxels, one every 96. In every tile its phase is a whole number on each sheet, but each tile starts counting anywhere.
2. **One number for every sheet.** All steps from sheet to sheet that the tiles see are solved together. A number that no sheet carries costs something, and so does moving a point away from the first count.
3. **Which way round.** The same votes can be counted in two directions. One kept 98.33 % of them, the other 98.20 %. That's close, so sheets were followed once around the core in the scan alone: they come back 0.11 of a number off, where 0 is right and 2 would be the other direction.
4. **Laying flat.** The points of one turn are laid into the plane as rigidly as possible, then every node is set onto its own sheet again. Where two layers carry one number (folds, crushed places) the smaller one goes into `second_layers`.
5. **Marking.** The way from every point of a turn to the next one is measured across the layers of the scan. A sheet with its gap is about 10 voxels thick at 9.6 um, so 10 voxels or more across the layers (9 where a point between them is missing) mean that the surface has left its sheet. This asks the scan and not the winding model.
   No two neighbours in the grid of a mesh lie more than 8 grid steps (1.2 mm) apart in the scan. Longer steps were plates across a gap, 4.6 cm2 went out for that.
6. **Wrong sheets went out.** Between two neighbouring turns the papyrus was weighed in the scan. Where a number has no sheet of its own it's gone, 83.2 cm2. Scraps at the edge of the masked scan are gone too, and with them turn 52, 19.3 cm2, and 11.6 cm2 where the public scan is masked out.
7. **The numbers were mended.** The first count had slipped. The steps between the sheets were solved again for large parts of the turns, and these parts moved by one: turns 43 and up went down by one below plane 33,000, on the lower side turns 41 and up as far as planes 55,000 to 65,000. At plane 33,000 the masked scan has a black band of 60 to 150 planes, there the count had lost its number.
   Turns 3 to 15 went up by one, because number 16 had almost no papyrus, and turns 4 to 11 by one more above the tear at planes 61,000 to 66,000. That's why the set begins with turn 4. Where a larger sheet already has the new number the part is a second layer now. 60 cm2 are out, there the count has no points and another sheet has the number. 0.6 mm to each side of every border carries mark 4.
   I tried about 15 settings of this step and chose between them with the hand traced fibres.

What goes in besides the scan are the winding model and the centre line of the scroll, that is the public one of the Vesuvius Challenge, 379 points set by hand by David Josey ([the file](https://vesuvius-challenge-open-data.s3.amazonaws.com/PHercMANB/representations/umbilicus/20260323091048-umbilicus-20261125111649.json)). The code follows under MIT in January 2027.

## What came out

48 flat meshes, one a turn, 4,557 cm2 over 16.5 cm of the height (planes 3,419 to 72,378 of the 2.399 um scan), or 4,480 cm2 when a square of the grid counts with all four corners. Side by side they are a strip of 3.3 m. Where the torn edges of two neighbours overlap (0.2 % of the area) the strip shows one of them, the single pictures show both.

![A plane of the scan with the turns drawn in](figures/plane.jpg)

*Plane 36,826 of the scan, left as it is, right with the turns drawn in (blue and green in turn, marked places in the colours of the first picture). Below, the framed 5.4 mm, there the turns are thin dots so that the scan under them stays visible. The piece was not picked: it lies halfway out, right of the centre, on the plane in the middle of the scroll.*

- **Jumps.** Where the sheets are pressed or fan out, a turn can change its sheet, and the marks catch a part of it. 5 of the 24 jumps found in the random windows carry no mark. On mark 1 alone that's about one jump in 50 cm of line, an estimate from 5 jumps on 396 cm (it can be 25 to 110 cm).
- **The two folds.** The scroll was pressed flat, so every turn has two sharp bends, at about .24 to .34 and .74 to .87 of the way round (counted from the seam, as in `winding.tif`). 69 % of the marked steps lie there on 52 % of the area. The sharper one, at about .30, has such a step in 83 to 96 % of the rows of turns 11 to 29. Much of the papyrus is broken there, so what joins the numbers of the two sides is mostly the winding model and not a sheet that can be followed.
- **What is missing.** 17 to 18 % of the papyrus has no turn within 77 um, 16 % no second layer either. Those are two samples: 17.4 % on 16 planes over the height, 16.9 % on 24 planes between them. Papyrus is every voxel above the Otsu level of the scan, without the outermost 0.15 mm of the masked scan, because the wall of the case lies there.
- **The numbers of the turns** grow outwards by one and start at 4. They and the file names stay as they are from now on. The first one is the innermost sheet I found, so they are names and not a count from the centre. There is no turn 3, it got the number 4 when the numbers were mended.
- **No ink.** I tried two public ink models on 315 cm2 of it, on both faces of the sheets: Studio by Priyank Aranke and Reader V4 by Domenico Russo. No writing came out.

**How much is missing depends on the rule.** A sheet with its gap is about 100 um thick, so a missed sheet that touches one of mine counts as found within 77 um. The stricter rule of 50 um sees more of them, and it also counts places where my surface lies at the edge of its sheet. A second program measured both, with the outermost 0.15 mm of the scan in:

| papyrus without a turn within | 38 um | 50 um | 60 um | 77 um |
|---|---|---|---|---|
| 16 planes over the height | 55.5 % | 37.3 % | 29.2 % | 18.5 % |
| 24 planes between them | 55.2 % | 36.9 % | 28.7 % | 17.9 % |
| control: every turn moved a quarter round the middle | 82.6 % | 76.0 % | 73.0 % | 69.1 % |

## How I measured

**Random windows.** 40 windows of 5 x 5 mm were drawn at random over all grid points, the seeds (5127 and 5128) were fixed before. Every line in them was followed once from edge to edge, 527 cm in all, on the surfaces without the places marked 5 and 6. No window was followed twice. The surfaces had the older numbers then. They are the same surfaces now, but a few places were cut or got another number since, so the count can be a little off for this set. 71 places were called.
These were mixed with 19 random places and 12 jumps made on purpose, and all 102 were judged again, across the scroll and along it, without saying which was which. 24 of the 71 are real jumps, 3 of them on second layers. On 9 the scan doesn't decide it, on 4 the line changes to the other side of its own sheet, and 34 are fine. 10 of the 12 made ones were seen, and none of the random ones was called a jump.

One pass misses some. In another data set of mine it found 43 of 56 jumps made on purpose, and the second judgement saw 10 of 12. With both that's about 38 jumps, or 26 to 61 in 90 % of all cases, one every 14 cm. That's an estimate. It holds when real jumps are missed as often as made ones. It is the rate of the turns without marks 5 and 6. With them in there is a marked step about every 1.6 cm. The places stand in `known_places.csv` and `by_lot.csv`, the windows in `windows.csv`.

**A sheet between two numbers.** On 120 planes the papyrus between every turn and the next one was weighed in the scan, in units of one sheet. Where it's over 1.5 sheets for 3 mm or more, the scan was asked whether a sheet of its own lies in between, with a dark gap on both sides. In the table "sheet" means that such gaps show on 40 % of the length or more, on half of the planes or more. Two controls for that bar: at 308 places I struck out a number, so that a real sheet had none, and 77 % of them pass it. Of 384 single steps with nothing in between 6 % do. I set the bar with these controls, on 32 planes. On 6 other planes 69 % of 320 struck out ones pass it and 2 % of 459 single steps. So a quarter to a third of the sheets like that are missed. "Heavy" means that the papyrus weighs too much and no more than that. The weight alone proves nothing: on Paris 4, where people have counted 1,680 steps, it's over 1.6 sheets at 3.9 % of the places where my step is right.

| turns | what | planes | part of the way round | wide, mm | cm2 | too heavy on planes | sheet seen on |
|---|---|---|---|---|---|---|---|
| 16 and 17 | sheet | 4,861 to 71,497 | 0.32 to 0.80 | 20.1 | 28.3 | 106/117 | 73 |
| 45 and 46 | sheet | 7,733 to 64,601 | 0.23 to 0.26 | 5.8 | 9.5 | 99/100 | 57 |
| 14 and 15 | sheet | 27,265 to 66,901 | 0.64 to 0.80 | 9.3 | 8.6 | 65/70 | 54 |
| 15 and 16 | sheet | 4,861 to 28,989 | 0.43 to 0.79 | 11.8 | 6.7 | 42/43 | 31 |
| 35 and 36 | sheet | 8,309 to 45,645 | 0.30 to 0.32 | 7.0 | 5.6 | 52/66 | 32 |
| 37 and 38 | sheet | 35,305 to 62,305 | 0.84 to 0.92 | 10.1 | 5.6 | 43/48 | 43 |
| 19 and 20 | sheet | 23,245 to 54,261 | 0.76 to 0.82 | 7.3 | 5.2 | 39/55 | 25 |
| 36 and 37 | sheet | 6,009 to 41,049 | 0.26 to 0.29 | 5.4 | 4.3 | 50/62 | 29 |
| 43 and 44 | sheet | 8,309 to 32,433 | 0.51 to 0.66 | 7.2 | 4.3 | 43/43 | 41 |
| 35 and 36 | sheet | 4,861 to 26,117 | 0.73 to 0.81 | 11.4 | 4.1 | 25/38 | 15 |
| 27 and 28 | sheet | 29,561 to 64,029 | 0.29 to 0.31 | 5.5 | 3.9 | 45/61 | 30 |
| 27 and 28 | sheet | 30,709 to 65,177 | 0.85 to 0.90 | 4.9 | 3.0 | 40/61 | 21 |
| 24 and 25 | heavy | 6,009 to 58,285 | 0.34 to 0.66 | 13.7 | 19.8 | 89/92 | 17 |
| 42 and 43 | heavy | 8,309 to 70,921 | 0.49 to 0.69 | 9.7 | 14.6 | 100/110 | 37 |
| 44 and 45 | heavy | 7,733 to 64,601 | 0.17 to 0.25 | 9.4 | 12.6 | 96/100 | 40 |
| 21 and 22 | heavy | 11,181 to 68,049 | 0.30 to 0.33 | 8.1 | 9.2 | 79/100 | 34 |
| 28 and 29 | heavy | 17,501 to 70,345 | 0.30 to 0.42 | 8.4 | 8.6 | 60/93 | 24 |
| 12 and 13 | heavy | 7,161 to 70,921 | 0.70 to 0.79 | 6.2 | 8.4 | 92/112 | 36 |
| 18 and 19 | heavy | 6,009 to 65,749 | 0.26 to 0.30 | 5.8 | 8.1 | 93/105 | 21 |
| 43 and 44 | heavy | 22,093 to 61,729 | 0.83 to 0.87 | 9.5 | 8.0 | 57/70 | 9 |

These are the 12 zones with a sheet and the 8 largest heavy ones. `double_layers.csv` has all 35. On the planes where the sheet is seen both turns beside it carry mark 4. The heavy ones carry no mark for it, but `winding_ok.tif` in the fine archive is 0 beside them too.
One random place of every zone was looked at in the scan too (the last columns of the table in the repository). In all 12 zones with a sheet papyrus of its own lies there between the two turns, in 4 of them loose or broken. In the 23 heavy ones there's a sheet or a thin layer at 8 places, loose papyrus at 4, and nothing of its own at 11.

- **Between 16 and 17** the papyrus is too heavy on 106 of 117 planes, on a stretch that is 20.1 mm wide in the middle of all planes, and on 73 of them the sheet is seen. It runs from the sharp fold over the upper side of the scroll (where y is smaller) and round the bend at the other end. Its end behind the bend was looked at in the scan on 14 planes. On 7 of them it ends free there, at .85 to .90 of the way round (planes 23,001, 26,001, 29,001, 30,601, 31,001, 38,001 and 65,001), on the others the sheets are pressed too close to tell. The other end lies in the crushed fold and can't be seen.
- **Is it a turn I passed over?** Then it would go on round the lower side, and there nothing weighs a sheet too much between turns 16 and 21 (0.0 sheets too many in the middle of five heights, on the upper side it's 1.7). Only near the top, above plane 45,000, the lower side has 0.6 to 1.1 too many. Two hand traced fibres near plane 33,000 run round the bend, one inside and one outside of this sheet: 5.5 sheets lie between them on the upper side, 4.9 right behind the bend and 3.5 further on. So one or two layers end between them, and that speaks for a glued joint or a broken piece. It's no proof.
- **Glued joints.** A roll was made of sheets glued one onto the next, and the edge of such a sheet runs straight up the scroll. I found two straight ends like that at 3 zones: between turns 37 and 38 (planes 35,305 to 62,305, 10.1 mm wide), 43 and 44 (planes 8,309 to 32,433, 7.2 mm wide) and 27 and 28 (planes 30,709 to 65,177, 4.9 mm wide). I take them for glued joints, but it isn't proven, so the turns beside them carry mark 4 all the same. The two ends of the stretch between 16 and 17 wander by 4.4 and 5.9 mm over the height.
- **Between 24 and 25** it's too heavy on 89 of 92 planes, but a sheet of its own shows on only 17 of them. The rest can be thick places, or two sheets pressed or glued together without a gap. On turn 25 the people who followed fibres marked the end of a glued sheet at 3 places, .91 to .97 of the way round, near planes 23,500, 39,600 and 41,500.
- **The two sides of the scroll.** The inner one of these fibres lies on turn 16 on the lower side and on turn 15 on the upper one. So near plane 33,000 the numbers from 16 inwards are one apart between the two sides. Two more fibres near plane 39,000 lie on one sheet on the lower side and 4.5 sheets apart on the upper one, where a spiral allows one. Either the people who followed them lost the sheet at the sharp fold, or more layers end there.

**Does a turn keep its number over the height?** A fibre stays in one sheet, so it shows where a number slips on the way up. For every fibre the number of my turn was taken in bands of the height and compared with planes 50,000 to 62,000, where most fibres are. The table has the change of the middle fibre and, in brackets, how many fibres there were. The bands are in thousands of planes.

| turns | 0 to 6 | 6 to 12 | 12 to 18 | 18 to 24 | 24 to 30 | 30 to 36 | 36 to 42 | 42 to 48 | 48 to 54 | 60 to 66 | 66 to 72 | 72 to 78 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 to 11 |  | -0.1 (1) | -0.1 (1) | -0.1 (2) | -0.1 (2) | -0.2 (3) | -0.2 (3) | -0.1 (4) | +0.1 (5) | -0.1 (5) | +0.3 (4) |  |
| 12 to 17 | +0.2 (1) | +0.2 (1) | +0.2 (1) | +0.1 (2) | +0.1 (2) | -0.3 (2) | -0.2 (3) | -0.2 (3) | +0.1 (4) | -0.1 (3) | +0.1 (3) |  |
| 18 to 24 | +1.1 (2) | -0.6 (2) | +0.3 (4) | 0.0 (5) | 0.0 (5) | -0.1 (5) | 0.0 (5) | 0.0 (5) | +0.1 (6) | -0.1 (3) | +0.1 (1) |  |
| 25 to 31 | -0.3 (4) | 0.0 (6) | -0.1 (8) | 0.0 (9) | 0.0 (10) | -0.1 (13) | 0.0 (16) | 0.0 (19) | 0.0 (28) | 0.0 (19) | 0.0 (7) |  |
| 32 to 38 |  | -0.3 (1) | -0.1 (3) | 0.0 (3) | 0.0 (3) | 0.0 (4) | 0.0 (4) | 0.0 (7) | 0.0 (9) | 0.0 (5) | -0.1 (1) |  |
| 39 to 45 | +0.1 (1) | +0.2 (3) | +0.1 (5) | 0.0 (5) | +0.1 (6) | +0.1 (10) | 0.0 (13) | 0.0 (17) | 0.0 (23) | 0.0 (25) | -0.1 (7) | -0.1 (3) |
| 46 to 51 |  | +0.2 (1) | +0.2 (1) | +0.1 (1) | +0.1 (1) | 0.0 (3) | 0.0 (5) | 0.0 (14) | 0.0 (23) | 0.0 (10) | -0.1 (5) | -0.1 (1) |

- **With three fibres and more in a band the middle one is never more than 0.3 of a number off.** These fibres helped to choose the settings, so the table shows that the mending holds along them and not that the numbers are right.
- **Turns 18 to 24 below plane 18,000 aren't settled.** The 2 fibres there stand 1.1 of a number too high in the lowest band and 0.6 too low in the one above it.
- **Turns 12 to 17 below plane 30,000** rest on one fibre in most bands.
- **Turns 20 to 23** carry mark 4 in many places below plane 24,000, on the upper side turns 20 to 22 up to plane 36,500. The steps between the sheets want them one lower, and no fibre decides it.

**Turns that run across the layers.** On 12 planes the angle between the turns and the layers of the papyrus was measured. On 11 of them there's a spot where 10 or more turns in a row run across the layers, 17 at the most. I had wanted less than 10 everywhere. The biggest spot of every one of these planes is in `known_places.csv`.

**The length of a turn.** A turn has the same length at every height when it stays on its sheet, so a slip of the count shows as a step of about one turn's growth. The table has groups of turns, ten bands from the lower to the upper end, and by how many turns the length differs from the bands in the middle. A star stands where it is more than 1.2 and every turn of the group says the same. The last number says how many mm a turn is longer than the one inside it. From turn 40 on that's less than 1 mm and the test can't judge, so these turns aren't in the table.

```
t004-007  -0.8   -0.5   -1.3*  -0.5    --     +1.5*   --      --      --      --    step 3.27
t008-011  -1.6*  -0.7   -0.4   -0.5   +0.2   +0.0   -0.3   +0.8   +0.3   -0.4  step 3.01
t012-015  +0.4   +1.0   +0.3   -0.1   -0.0   +0.1   -0.6   -0.7   -0.1   +2.0* step 2.8
t016-019  -0.4   -0.3   -0.2   -0.4   -0.2   -0.0   +0.0   +0.1   +0.5   +1.5* step 2.62
t020-023  +0.1   +0.1   +0.0   -0.1   -0.0   -0.0   -0.0   +0.2   +0.4   +0.7  step 2.72
t024-027  -0.6   -0.4   +0.0   +0.1   +0.0   -0.1   -0.1   -0.1   +0.3   +1.0  step 2.66
t028-031  -0.5   -0.3   -0.1   -0.2   -0.3   -0.1   +0.0   -0.1   +0.1   +0.3  step 2.21
t032-035  -1.0   -0.3   -0.0   +0.0   -0.1   +0.0   +0.3   +0.5   -0.2   -2.7* step 1.91
t036-039  -2.6*  -0.8   -0.0   +0.1   -0.0   -0.0   +0.9   +1.1   -1.4*  -9.7* step 1.48
```

**My own test.** It is quick and it is mine, so read it with care.

| | | what it cannot see |
|---|---|---|
| papyrus that has a turn within 77 um | 83 % | whether it is the right turn |

I had wanted 84 % of the papyrus within 77 um. This share is measured on a scan with the film of the sample holder taken out, on the scan as it's published it's 82.5 %.

**Pictures on their meshes.** Every picture was compared with the scan read at the nodes of its mesh. The correlation is 0.87 in the middle and 0.67 at the lowest, and none fits better when it's moved.

## What did not work

- **Beside the core.** Between turns 7 and 14 sheets are missing on the lower side of the core, that is where y is larger, for example at z y x 28414 15066 15193 and 39330 13955 14751, both between turns 9 and 10. Turns 12 to 17 keep one number over the height now, but below plane 30,000 one traced fibre is all that speaks for it.
- **The lower end of turns 18 to 24.** Below plane 18,000 the fibres don't agree with my numbers, and they don't agree with each other either.
- **Mending without a loss.** Within one turn the fibres do a little worse than before. The joints between old and new numbers cost that.
- **The sharp fold.** Turn 22 has a hole of 4.6 cm2 at the sharp fold, from plane 21,200 to 46,000. It looks like the sheet broke there, but I can't prove it.
- **The outer turns.** From turn 47 on the holes are big, and of turns 50 and 51 there are pieces and no more. 39 % of turn 50 and 60 % of turn 51 run through air (mark 6).
- **The two ends.** Near the lower and the upper end less papyrus has a turn, 66 and 70 % on the worst planes and 85 % in between.
- **Finding every step.** The test wants a way of 10 voxels across the layers. Softer steps get past it.
- **Judging it by the winding model.** The model that made the count finds few of its own mistakes. That's why the marks 5 and 6 ask the scan alone.

## What you can do with it

- **Look around.** The [page](https://andreashad04.github.io/voluta-phercmanb/) goes from the strip down to single fibres. Lay the second layers over it, switch the doubtful places on, click a spot to get its turn, its place in the scan and a link to that view, or type a scan coordinate and land on the sheet there. When a place lies on none of my turns the page says so and tells how far the nearest one is. The [second page](https://andreashad04.github.io/voluta-phercmanb/unroll/) opens the closed scroll with a slider, turn by turn.
- **Open the turns in your own tools.** Every folder in `turns/` is a plain tifxyz on the 2.399 um volume 20260323091048, in full resolution coordinates, seen from the inner side. It opens in VC3D or in any tool that takes a published segment. Where a sheet stands free in the scan (15,861 of 60,000 points drawn at random) it is about 82 um thick, and my surface lies about 14 um from its middle, towards the core. To render the layers yourself: the folders have the usual orientation of a segment, so in `vc_render_tifxyz` the layers run away from the core and with `--flip-normals` towards the reader.
- **Take the fine files for work near the surface.** `PHercMANB_turns_fine.zip` in the release has the same turns and second layers with a node every 32 voxels. Row r, column c of `turns/` is row 2r, column 2c there. Every turn has its `winding.tif` there too, and `winding_ok.tif`, a mask for fits: 1 where the mark is 1 to 3, the point has a winding number and no place of `double_layers.csv` lies beside it.
- **Find out where your own segment lies.** `python locate.py turns my_segment` lists the turns it lies on, or says that it's on none, so you see if it changes sheet on the way. `python locate.py turns 36409 11072 13314` does the same for one point, and `--csv` with the name of a table writes a winding number for every node. Two pieces of one sheet fit together, two sheets on top of each other differ by one.

The meshes alone are in the [release](https://github.com/AndreasHad04/voluta-phercmanb/releases/latest) as four zips: the turns, the turns with just the points of mark 1 (with `locate.py` and `centre.csv`), the second layers, and both with a node every 32 voxels. For training labels take the one with the points of mark 1: villa's voxelize_objs samples a whole turn as finely as its longest edge needs, and the edges over holes are long. A turn of PHerc. 1667 took 460 s with all points and 20 s with the points of mark 1.

## Files

| path | content |
|---|---|
| `turns/PHercMANB_t004` to `t051` | one tifxyz a turn, a node every 64 voxels of the 2.399 um scan, and `mark.tif`. `winding.tif` has the turn number with its fraction at every point (float32, right at the seam too, kept to 1/16384 of a turn), as `locate.py` counts it. It is -1 where there is no point, and at 309 points of the innermost turns that lie so close to the centre line that the angle jumps. 4,573 points of turns 4 to 8 have a number that lies outside of their own turn, by up to half a turn, because the angle turns fast beside the centre line |
| `second_layers/` | 125 smaller pieces (160 cm2) where a second layer carries the number of a turn. On the page they lie about 0.1 mm beside their place |
| `pictures/` | every turn and second layer as a picture, 38 um a pixel. Row r, column c of the mesh is pixel (4c, 4r) |
| `turns.csv` | area, first and last plane, share of each mark and second layers of every turn |
| `known_places.csv` | 57 places where a turn is wrong as far as these checks can tell: the 24 jumps of the random windows, and 33 examples of larger faults and of turns whose number isn't settled. Turn, place in the scan, how far it lies from that turn in mm, what is wrong, how it was found |
| `double_layers.csv` | 35 zones where one sheet more lies between two numbers (12, "sheet") or the papyrus between them is too heavy for one (23, "heavy"): the two turns, planes, part of the way round, how wide, on how many planes, one place in the scan, and what lies at a random second one |
| `creases.csv` | 404 places where a strip of papyrus is folded away between two rows (43.7 cm2) and 134 where a gap is drawn too wide (12.0 cm2): kind, turn, how wide, how many mm, both sides in the scan and in the grid |
| `by_lot.csv`, `windows.csv` | the jumps once more with their marks, and the 40 windows with the number of jumps in each |
| `locate.py`, `centre.csv` | which turns a point or a segment lies on, and the centre line it uses for the winding number |

All sheets lie upright (high z is the top of the scroll) and are seen from the inner side.

## Licence and credits

Scripts: MIT. Meshes and pictures: CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
Scan and hand traced fibres: Vesuvius Challenge and EduceLab. Centre line: David Josey, Vesuvius Challenge. Winding surface model v3: Sean Johnson and the Vesuvius Challenge team. Public fibre test: spiral-fit-repair by Abd Elilah Tauil (MIT). The page uses OpenSeadragon.

This work was supported by computing time awarded on the Aphroditi infrastructure of the High Performance Computing and AI Facility of The Cyprus Institute under project ID 423.
