#!/usr/bin/env python3

F = """
svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
""".strip()
F = open('11.in').read()

E = {}
for f in F.splitlines():
  fr, to = f.split(": ")
  E[fr] = to.split(" ")

P = []
S = [("svr", [])]
seen = []
while S:
  now, path = S.pop()
  npath = [*path, now]
  if npath in seen:
    continue
  seen.append(path)
  if now in path:
    continue
  if now == "out":
    print(npath)
    P.append(npath)
    continue
  for nn in E[now]:
    S.append((nn, npath))
print(P)
print(len(P))



