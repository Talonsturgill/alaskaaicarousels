import math
W0 = 3580.0
K = 1746.98335172788 * W0 / 1000
TX, TY = 0.33899924254783337 * K, 0.3729431338859395 * K
p0, p1 = math.radians(55), math.radians(65)
n = (math.sin(p0) + math.sin(p1)) / 2
c = 1 + math.sin(p0) * (2 * n - math.sin(p0))
r0 = math.sqrt(c) / n
def raw(lam, phi):
    r = math.sqrt(c - 2 * n * math.sin(phi)) / n
    return r * math.sin(lam * n), r0 - r * math.cos(lam * n)
CX, CY = raw(0, math.radians(50))
def fwd(lon, lat):
    x, y = raw(math.radians(lon + 154), math.radians(lat))
    return TX + K * (x - CX), TY - K * (y - CY)
def inv(sx, sy):
    x = (sx - TX) / K + CX
    y = -(sy - TY) / K + CY
    r0y = r0 - y
    r = math.copysign(math.hypot(x, r0y), n)
    lam = math.atan2(x, abs(r0y)) * math.copysign(1, r0y) / n
    phi = math.asin(max(-1, min(1, (c - r * r * n * n) / (2 * n))))
    return math.degrees(lam) - 154, math.degrees(phi)
if __name__ == '__main__':
    print(fwd(-152.4072222, 57.79), fwd(-145.4882479, 59.9270447), fwd(-151.95, 57.551))
    print(inv(*fwd(-150, 58)))
