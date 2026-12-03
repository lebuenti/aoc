#!/usr/bin/env python3

with open('2.in', 'r') as f:
  L = f.read()
T = """
obbvb
roygbv
vbgyor
vvvvvv
""".strip().splitlines()
L = T[3]
X = "roygbv"
D = {}
for i in range(len(X)):
  for j in range(len(X)):
    D[X[i],X[j]] = len(X) if i == j else (j-i) % len(X)
now = 'r'
cnt = 0
for l in L:
  cnt += (did := D[now,l])
  now = l
print(cnt)

