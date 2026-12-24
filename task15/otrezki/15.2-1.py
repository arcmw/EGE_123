from itertools import combinations as comb


def f(x):
    P = 12 <= x <= 26
    Q = 30 <= x <= 53
    A = A1 <= x <= A2
    return (A <= P) or Q


lineA = [12, 26, 30, 53]
linex = [12.1, 26.1, 30.1]


ans=[]
for A1, A2 in comb(lineA, 2):
    if all(f(x) for x in linex):
        ans.append(A2-A1)
print(max(ans))
