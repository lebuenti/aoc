#!/usr/bin/env python3

from itertools import product

L = """
???.### 1,1,3
.??..??...?##. 1,1,3
?#?#?#?#?#?#?#? 1,3,1,6
????.#...#... 4,1,1
????.######..#####. 1,6,5
?###???????? 3,2,1
""".strip()
#L = open('12.in').read()
ll = L.splitlines()

OPL, DMG, NON = ".", "#", "?"

DP = {}
sm = 0
for l in ll:
  springs, groups = l.split(" ")
  springs = [n for n in springs]
  springs = (["?", *springs] * 5)[1:]
  groups = [int(n) for n in groups.split(",")]
  groups = groups * 5
  nons = [i for i in range(len(springs)) if springs[i] == NON]
  arr = 0
  for prod in product([OPL, DMG], repeat=len(nons)):
    if prod not in DP:
      s = [*springs]
      #print(''.join(prod))
      for i, p in enumerate(prod):
        s[nons[i]] = p
      DP[prod] = [len(n) for n in ''.join(s).split(OPL) if n != ''] == groups
    arr += DP[prod]
  sm += arr
  print(arr)
print(sm)

