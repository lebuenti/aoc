#!/usr/bin/env python3

with open('3.in', 'r') as f:
  L = f.read().strip().splitlines()

cnt1 = cnt2 = 0
for y in range(len(L)):
  for x in range(len(L[y])):
    if L[y][x] != '#':
      continue
    for i in range(1, min(len(L)-y, len(L[y])-x)):
      cnt1 += all(
        L[y1][x1] == '#'
        for y1,x1
        in [(y+i,x+i), (y,x+i), (y+i,x)]
      )
      for j in range(1, len(L)-min(x,y)):
        x1,y1 = x,y
        # i: right, down, left, up = 3
        # j: down, left, up, right = 1 (rot)
        a = [
          (y1:=(y1+j), x1:=(x1+i)),
          (y1:=(y1+i), x1:=(x1-j)),
          (y1:=(y1-j), x1:=(x1-i)),
          (y1:=(y1-i), x1:=(x1+j)),
        ]
        assert y1 == y
        assert x1 == x
        if any(ay < 0 or ax < 0 or ay >= len(L) \
          or ax >= len(L[0]) for ay,ax in a):
          continue
        if all(L[ay][ax] == '#' for ay,ax in a):
          cnt2 += 1
print(cnt1)
print(cnt1+cnt2)

