"""locate.py turns Z Y X          which turn passes through a point of the scan, and where on its mesh
locate.py turns SEGMENT_FOLDER  which turns a tifxyz segment of yours lies on
locate.py turns SEGMENT_FOLDER --csv numbers.csv   the same for every node: row, column, turn, winding number, distance, distance of the next turn

Coordinates are full resolution voxels of the 2.399 um volume 20260323091048. Multiply points taken from level 2 of it by 4 yourself. VC3D shows x, y, z, here it's z, y, x.
A segment that starts at another angle lies on two neighbouring turns, that is normal. Three or more turns on a
segment of one turn mean that the segment, or my turn, changes sheet somewhere.

The winding number has a fraction and runs on over the seam between two turns: 27.98, 28.00, 28.02. It grows outwards by one per
turn, so two points on one sheet differ by the part of a turn between them, and two sheets on top of each other by one."""
import argparse
import json
from pathlib import Path

import numpy as np
import tifffile
from scipy.spatial import cKDTree

UM = 2.399
SEAM = 0.2452                                                # the turns meet at this angle, in parts of a full turn


def winding(turn, p):
    """turn number plus the part of the turn behind it, from the angle round the centre line of the scroll (centre.csv)"""
    z, y, x = np.loadtxt(Path(__file__).with_name('centre.csv'), delimiter=',', skiprows=1).T
    a = np.arctan2(p[:, 1] - np.interp(p[:, 0], z, y), p[:, 2] - np.interp(p[:, 0], z, x))
    return turn + ((a / (2 * np.pi) - SEAM)) % 1


def part(q, ok, column):
    """where a column of a turn should lie on the way round: a straight line through its nodes away from the seam"""
    f, c = winding(0, q[ok]), np.argwhere(ok)[:, 1]
    i = (f > .1) & (f < .9)
    b, a = np.polyfit(c[i], f[i], 1) if i.sum() > 9 and np.ptp(c[i]) > 9 else (0, .5)
    return a + b * column


def runs_on(turn, p, should):
    """the winding number of points on a turn. Its last nodes can lie just past the seam, there it goes on over the whole number"""
    return turn + should + (winding(0, p) - should + .5) % 1 - .5


def load(folder):
    if not (folder / 'z.tif').is_file():
        raise SystemExit(f'{folder}: no x.tif, y.tif and z.tif there')
    q = np.stack([tifffile.imread(folder / f'{c}.tif') for c in 'zyx'], -1).astype(np.float32)
    return q, (q > 0).all(-1)


def near(q, ok, p, reach=240):
    """distance of every point in p to the sheet (bilinear between its nodes), and the row and column there, inf beyond reach"""
    if len(p) > 200_000:                                         # a big segment would take several GB at once
        D, A = zip(*(near(q, ok, p[i:i + 200_000], reach) for i in range(0, len(p), 200_000)))
        return np.concatenate(D), np.concatenate(A)
    ok_near = ok & ((q > p.min(0) - 160) & (q < p.max(0) + 160)).all(-1)
    rc = np.argwhere(ok_near)
    D, A = np.full(len(p), np.inf), np.zeros((len(p), 2))
    if len(rc) < 4:
        return D, A
    d0, k = cKDTree(q[ok_near], balanced_tree=False, compact_nodes=False).query(p, distance_upper_bound=reach)
    here = np.flatnonzero(k < len(rc))
    p, d0, k = p[here], d0[here], k[here]
    s = np.arange(-4, 5) / 4
    a, b = (u.ravel() for u in np.meshgrid(s, s, indexing='ij'))
    best, at = d0.copy(), rc[k].astype(float)
    for u, v in zip(a, b):
        r, c = rc[k, 0] + u, rc[k, 1] + v
        i, j = np.floor(r).astype(int).clip(0, ok.shape[0] - 2), np.floor(c).astype(int).clip(0, ok.shape[1] - 2)
        f, g = (r - i)[:, None], (c - j)[:, None]
        full = ok[i, j] & ok[i + 1, j] & ok[i, j + 1] & ok[i + 1, j + 1] & (f[:, 0] >= 0) & (f[:, 0] <= 1) & (g[:, 0] >= 0) & (g[:, 0] <= 1)
        x = q[i, j] * (1 - f) * (1 - g) + q[i + 1, j] * f * (1 - g) + q[i, j + 1] * (1 - f) * g + q[i + 1, j + 1] * f * g
        d = np.where(full, np.linalg.norm(x - p, axis=1), np.inf)
        w = d < best
        best[w], at[w] = d[w], np.stack([r, c], 1)[w]
    D[here], A[here] = best, at
    return D, A


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('turns', type=Path)
    ap.add_argument('what', nargs='+', help='Z Y X, or the folder of a segment')
    ap.add_argument('--far', type=float, default=31, help='voxels, farther than this is not on the sheet')
    ap.add_argument('--samples', type=int, default=5000)
    ap.add_argument('--csv', type=Path, help='numbers of every node of the segment')
    a = ap.parse_args()
    a.what = [w.rstrip(',') for w in a.what]                     # VC3D writes its places with commas
    point = len(a.what) == 3 and not Path(a.what[0]).is_dir()
    if not point and len(a.what) > 1:
        ap.error('one segment at a time, or Z Y X')
    if point:
        p = np.array([a.what], np.float32)
    else:
        q, ok = load(Path(a.what[0]))
        p, rc = q[ok], np.argwhere(ok)
        if not a.csv:
            p = p[np.random.default_rng(0).permutation(len(p))[:a.samples]]
    D, A, T, E = [], [], [], []
    if not a.turns.is_dir():
        raise SystemExit(f'{a.turns}: no such folder')
    for f in sorted(x.parent for x in a.turns.glob('*/meta.json')):
        m = json.loads((f / 'meta.json').read_text())
        lo, hi = (np.array(b[::-1]) for b in m['bbox'])                    # stored as x, y, z
        if ((p >= lo - 240) & (p <= hi + 240)).all(1).any():
            q0, ok0 = load(f)
            d, at = near(q0, ok0, p, 240 if point else a.far + 72)
            D.append(d.astype(np.float32)), A.append(at.astype(np.float32)), T.append(m['turn']), E.append(part(q0, ok0, at[:, 1]).astype(np.float32))
    if not T:
        raise SystemExit('no turn reaches that place')
    D, A, T, E = np.array(D), np.array(A), np.array(T), np.array(E)
    if point:
        d = D.min() * UM / 1000
        print('at z {} y {} x {}:'.format(*a.what), 'on this turn' if d <= .08 else 'on none of my turns, the nearest:' if np.isfinite(d) else f'no turn within {240 * UM / 1000:.2f} mm')
        for k in np.argsort(D[:, 0])[:3]:
            if np.isfinite(D[k, 0]):
                print(f'turn {T[k]:3d}  winding {runs_on(T[k], p, E[k])[0]:6.2f}  {D[k, 0] * UM / 1000:6.3f} mm away  mesh PHercMANB_t{T[k]:03d}  row {A[k, 0, 0]:.0f}  column {A[k, 0, 1]:.0f}')
        return
    k = D.argmin(0)
    on = D.min(0) <= a.far
    if a.csv:
        w, second = runs_on(T[k], p, E[k, np.arange(len(p))]), np.partition(D, 1, 0)[1] if len(D) > 1 else np.full(len(p), np.inf)
        with open(a.csv, 'w') as f:
            f.write('row,column,turn,winding,distance_um,next_turn_um\n')   # next_turn_um stays empty beyond 260 um
            for (r, c), t, v, d, e in zip(rc[on], T[k[on]], w[on], D.min(0)[on], second[on]):
                f.write(f'{r},{c},{t},{v:.4f},{d * UM:.0f},{e * UM:.0f}\n' if np.isfinite(e) else f'{r},{c},{t},{v:.4f},{d * UM:.0f},\n')
        print(f'{on.sum()} of {len(p)} nodes in {a.csv}')
    print(f'{len(p)} points of the segment, {100 * on.mean():.1f} % within {a.far * UM:.0f} um of a turn')
    if not on.any() or np.median(D.min(0)[on]) * UM > 30:
        print('Careful: it lies as far from my turns as any surface would by chance. Is it in full resolution voxels of volume 20260323091048?')
    for t in np.unique(k[on]):
        w = on & (k == t)
        if w.mean() >= 0.01:
            r, c = A[t, w].min(0), A[t, w].max(0)
            print(f'turn {T[t]:3d}  {100 * w.mean():5.1f} %  rows {r[0]:.0f} to {c[0]:.0f}, columns {r[1]:.0f} to {c[1]:.0f}, typical distance {np.median(D[t, w]) * UM:.0f} um')


if __name__ == '__main__':
    main()
