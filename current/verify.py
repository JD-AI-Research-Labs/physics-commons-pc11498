# SPDX-License-Identifier: Apache-2.0
from itertools import product
# Exhaust equality of shifted counts at a site. Choose the most recent
# common instruction. Include every subsequent arrival count through 3.
def step(n,mark):
    if mark=='S':
        return -1 if n==1 else n
    return n-1
def arrive(x,a):
    return abs(x)+a if a else x
cases=[0,0]
for mark in 'SJ':
  for a,b,r,s in product(range(1,5),range(1,5),range(4),range(4)):
    low,high=arrive(step(a,mark),r),arrive(step(b,mark),s)
    if abs(low)>abs(high): continue
    for j in range(1,8):
        if j<=low:
            assert j<=high
            cases[mark=='J']+=1
print('legal rank implications at a common last instruction:',cases)
# No last upper instruction, all-active initial upper.
pairs=[(a,b) for a,b in product(range(-1,9),range(9)) if abs(a)<=b]
assert all(a<=b for a,b in pairs)
print('at zero upper count:',len(pairs))
