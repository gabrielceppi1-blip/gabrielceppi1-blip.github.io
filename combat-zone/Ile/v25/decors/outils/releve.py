"""python releve.py <name> <x> <y> <z> <side> : the true ground round a place, for the bench, with this place as origin"""
import sys, json, numpy as np; from carte import *
n, x, y, z, c = sys.argv[1], *map(float, sys.argv[2:6]); N = 121; p = c / (N - 1); json.dump(dict(x0=-c / 2, y0=-c / 2, pas=p, n=N, mats={}, h=[round(sol(x - c / 2 + i * p, y - c / 2 + k * p) - z, 3) for k in range(N) for i in range(N)]), open(f"{S}/v25/decors/sortie/essai_{n}.json", "w"))
