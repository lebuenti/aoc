#!/usr/bin/env python3

F = """
0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
""".strip()
#F = open('12.in').read()


gifts = []
todos = []

for f in F.split("\n\n"):
  x = f.split(":")
  if x[0].isdigit():
    assert len(gifts) == int(x[0])
    gifts.append(f.splitlines())
  else:
    for f1 in f.split("\n"):
      reg, indic = f1.split(":")
      x,y = reg.split("x")
      gg = [int(n) for n in indic.strip().split(" ")]
      todos.append(((int(x), int(y)), gg))

def rot(X):
  for i in range(4):
    if i != 0:
      X = [''.join(n) for n in zip(*X[::-1])]
    yield X

for (x,y), gg in todos:
  G = ['.' * x] * y
  for i,n in enumerate(gg):
    print(i, n, 'times')
    gifts[i]  # n times
    S = [(n, 0, (0,0))]

  exit()

X = """
###
#..
###
""".strip().splitlines()
for x in rot(X):
  for x1 in x:
    print(x1)
  print()


