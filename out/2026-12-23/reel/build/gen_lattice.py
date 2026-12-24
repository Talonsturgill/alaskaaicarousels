import json, math, numpy as np
from gen_relief import load, inv_vec, sample
from proj import fwd
mN, aN = load('ak-npacific-dem'); mK, aK = load('ak-kodiak-dem')
PX, PY = fwd(-151.95, 57.551)
d = np.array([0.62, 0.78]); d /= np.linalg.norm(d); nrm = np.array([-d[1], d[0]])
step = 2.6
cells = []
for i in range(-25, 71):
    for j in range(-5, 5):
        cx = PX + d[0] * i * step + nrm[0] * (j + 0.5) * step
        cy = PY + d[1] * i * step + nrm[1] * (j + 0.5) * step
        lon, lat = inv_vec(np.array([cx]), np.array([cy]))
        z, ins, _ = sample(mK, aK, lon, lat)
        if not ins[0]:
            z, ins, _ = sample(mN, aN, lon, lat)
        if z[0] < -5: cells.append([round(cx, 1), round(cy, 1), int(z[0]), i, j])
deps = [c[2] for c in cells if c[4] == 0]
print([ (cells[k][3], cells[k][2]) for k in range(0, len(cells), 60)])
open('lattice.json', 'w').write(json.dumps({'step': step, 'dir': d.round(4).tolist(), 'cells': cells}))
