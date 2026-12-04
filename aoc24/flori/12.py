#!/usr/bin/env python3

L = """
AAAA
BBCD
BBCC
EEEC
""".strip().splitlines()
G = [[str(L[y][x]) for x in range(len(L[y]))] for y in range(len(L))]

# region has
#  peri
#  area

R = {}
seen = set()
S = {(x,y) for y in range(len(G)) for x in range(len(G[y]))}
while S:
  x,y = S.pop()
  if (x,y) in seen:
    continue
  if G[y][x] in R.keys():
    R[G[y][x]] = []
  if R[y][x]
    R[G[y][x]].append(
  seen.add((x,y))
  for nx,ny in [
    (x+1,y),
    (x,y+1),
    (x-1,y),
    (x,y-1)
  ]:
    if ny < 0 or ny >= len(G) or nx < 0 or nx >= len(G[ny]):
      continue
    S.add((nx,ny))

print(R)

