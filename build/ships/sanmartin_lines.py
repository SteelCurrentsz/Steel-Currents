"""ARA San Martín's lines. She was never built: she is taken as what Philadelphia might have
sold Buenos Aires in 1946, the Navy's own light cruiser hull (fargo_lines.py, off the general
plans of the Miami) drawn out to two hundred metres on the same sections, her frames 1.313 m
apart instead of 1.22, floating at seven metres. Frame 0 at her forward perpendicular."""
import copy
from hullform import table
import fargo_lines as F

L = copy.copy(F.L); L.space, L.f0, L.base, L.cache = 1.313, 74.709, -7.0, {}
L.sheer = table([(L.z(f), L.y(F.L.d(f))) for f in [151.5-.75*i for i in range(204)] if f >= -1.53]+[(L.z(-1.53), L.y(F.L.d(-1.53)))])
STATIONS, STERN = F.STATIONS, F.STERN
