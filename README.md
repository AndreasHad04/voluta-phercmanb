# VOLUTA PHerc. MANB: a first pass, 48 turns, no ink found, 17 to 18% of the papyrus still missing

[![Strip](figures/strip.jpg)](https://andreashad04.github.io/voluta-phercmanb/)
*In violet there's a hole under the turn. Yellow is pulled too long, orange has a number I don't trust, and red marks a step onto other layers. White has no papyrus below it.*

**[Open the strip in your browser](https://andreashad04.github.io/voluta-phercmanb/)**, [roll it open](https://andreashad04.github.io/voluta-phercmanb/unroll/) or watch [the film](https://andreashad04.github.io/voluta-phercmanb/film/).

This is a first pass over PHerc. MANB from the public 2.4 µm scan (volume 20260323091048, places are z, y, x in its voxels). I made it with winding model v3 by Sean Johnson and the team, round the centre line by David Josey (379 points). That's 48 turns and 4,557 cm², or 4,480 when only full squares count. In a row they reach 3.3 m.

17 to 18% of the papyrus is on none of my turns when I ask for one within 77 µm. At 50 µm it's 37%. It happens often that a turn jumps to the sheet next to it, so keep the scan open beside them.

**No ink yet.** I tried two public ink models on 315 cm² of it, Studio by Priyank Aranke and Reader V4 by Domenico Russo. No writing came out.

## Use a turn

VC3D opens the folders in `turns/`, one tifxyz a turn with 64 voxels from point to point. `mark.tif` says how far I trust a point. 1 has papyrus close by, 2 is over a hole, 3 was stretched, 4 has a number in doubt. 5 steps onto other layers and 6 has nothing under it. Mark 1 has 75% of the area, 5 has 2.2% and 6 has 2.0%.

There's a zip with just mark 1 on the [release page](https://github.com/AndreasHad04/voluta-phercmanb/releases/latest), and one with a point every 32 voxels.

`winding.tif` is the turn number with its fraction at every point, for spiral fits. If you've got a segment of your own, `python locate.py turns my_segment` finds the turns it's on.

![Plane](figures/plane.jpg)
*A plane of the scan, and the same one with the turns drawn in.*

## How good is it?

- **Faults in 40 windows picked at random.** Checked line by line, once, with marks 5 and 6 left out. On 527 cm of line there are 24 places where a turn jumps to another sheet. With the missed ones it's about 38, maybe up to 61, so one every 14 cm or so. The marked steps come on top, about every 1.6 cm.
- **Fibres.** The team traced 413 fibres through this scroll, 20.8 m. By the public test of Abd Elilah Tauil the fine files have a turn on 89.2% of that length. 84.3% keeps one number to within a turn, 65.1% to within a quarter. I used these fibres to mend my count, so it's no blind test.
- **Where the numbers are weak.** Below plane 18,000 the few fibres on turns 18 to 24 are up to 1.1 of a number off. Below plane 30,000 turns 12 to 17 rest on one fibre. Between turns 7 and 14 sheets are missing beside the core. At the sharp fold nearly every row of turns 11 to 29 steps across the layers.
- **A sheet without a number.** Between turns 16 and 17 one more sheet lies on one side of the scroll at nearly every height, and there are more such places (`double_layers.csv`, mark 4). Glued joints or turns I passed over, the scan doesn't show which.
- **The outside.** From turn 47 on the holes are big. Turns 50 and 51 are pieces, 39% and 60% of them in air.

## More

- All measurements and files are listed in [NOTES.md](NOTES.md). How I work stands in [METHOD.md](https://github.com/AndreasHad04/voluta/blob/main/METHOD.md).
- Thanks to David Josey for the centre line and to the team for the rest.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. The program follows in January 2027.
