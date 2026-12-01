from itertools import product, combinations_with_replacement
from math import gcd
steps = cases = good_count = 0
n = 3
pairs = list(combinations_with_replacement(range(n), 2))
for m in range(5):
  for seq in product(pairs, repeat=m):
    raw, moved = list(range(n)), list(range(n))
    perm = list(range(n))
    vectors = []
    def join(colors, a, b):
      x,y = colors[a], colors[b]
      colors[:] = [x if c == y else c for c in colors]
    for a,b in seq:
      va,vb = perm[a],perm[b]
      vectors.append(tuple(int(k in (va,vb)) for k in range(n)))
      join(raw,a,b)
      join(moved,va,vb)
      assert all((raw[j]==raw[k]) == (moved[j]==moved[k])
                 for j in range(n) for k in range(n))
      perm[a],perm[b]=perm[b],perm[a]
      steps+=1
    if len(set(raw)) == 1 and any(a==b for a,b in seq):
      good_count+=1
      for r in (2,3,4,6):
        image={(0,)*n}
        for v in vectors:
          image={tuple((x_i+k*v_i)%r for x_i,v_i in zip(x,v))
                   for x in image for k in range(r)}
        assert len(image)==r**n
    cases+=1
print(f"{cases:,} schedules, {steps:,} component checks, {good_count:,} good schedules over four moduli")
