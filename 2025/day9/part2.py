from shapely.geometry import Point
from shapely.geometry.polygon import Polygon
import matplotlib.pyplot as plt
import geopandas as gpd


memory = {}


def is_in(P, p):
    if p not in memory:
        memory[p] = P.contains(p) or P.touches(p)
    return memory[p]


coord = [list(map(int, x.split(','))) for x in open(0).read().splitlines()]
areas = {}
for i in range(len(coord) - 1):
    for j in range(i + 1, len(coord)):
        c1, c2 = coord[i], coord[j]
        a = (abs(c1[0] - c2[0]) + 1) * (abs(c1[1] - c2[1]) + 1)
        if a not in areas:
            areas[a] = []
        areas[a].append((c1,c2))

poly = Polygon(coord)
p = gpd.GeoSeries(poly)
p.plot()
plt.show()

for area in sorted(areas, reverse=True):
    if area > 4479361110:
        continue
    print(area)
    for c1, c2 in areas[area]:
        all_in = True
        for x in range(min(c1[0], c2[0]), max(c1[0], c2[0]) + 1):
            for y in range(min(c1[1], c2[1]), max(c1[1], c2[1]) + 1):
                if not (x == c1[0] or x == c2[0] or y == c1[1] or y == c2[1]):
                    continue
                if not is_in(poly, Point(x, y)):
                    all_in = False
                    break
            if not all_in:
                break
        if all_in:
            print(area)
            quit()
