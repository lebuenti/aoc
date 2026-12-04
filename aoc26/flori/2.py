#!/usr/bin/env python3

with open('2.in', 'r') as f:
  L = f.read().strip()

X = "roygbv"
Y = ""
D = {}
for i in range(len(X)):
  for j in range(len(X)):
    D[X[i],X[j]] = len(X) if i == j else (j-i) % len(X)
now = 'r'
cnt = 0
for l in L:
  cnt += D[now,l]
  now = l
print(cnt)

cons = [l for l in L]
now = 'r'
cnt = 0
while len(cons):
  mx, mxi = 0, None
  for k in range(len(cons)):
    if D[now,cons[k]] > mx:
      mx = D[now,cons[k]]
      mxi = k
  now = cons.pop(mxi)
  cnt += mx
print(cnt)

