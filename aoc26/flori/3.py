#!/usr/bin/env python3

with open('2.in', 'r') as f:
  L = f.read().splitlines()
L = """
#####
#####
#####
#####
#####
""".strip().splitlines()
cnt = 0
for y in range(len(L)):
  for x in range(len(L[y])):
    if L[y][x] == '#':
      for i in range(1, min(len(L)-y, len(L[y])-x)):
        cnt += L[y+i][x+i] == '#' \
          and L[y][x+i] == '#' \
          and L[y+i][x] == '#'
      print()
print(cnt)

