#!/usr/bin/env python3

from collections import Counter
from math import prod

with open('1.in', 'r') as f:
  L = f.read().splitlines()

# using Counter
C = Counter(int(n) for n in L)
print(prod(n for n,_ in C.most_common(3)))
print(prod(d for _,d in sorted((c,n) for n,c in C.most_common())[:3]))

# without Counter
C = {}
for l in L:
  if int(l) not in C:
    C[int(l)] = 0
  C[int(l)] += 1
Cc = sorted((v,k) for k,v in C.items())
print(prod(d for _,d in Cc[-3:]))
print(prod(d for _,d in Cc[:3]))

