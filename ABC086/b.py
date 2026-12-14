import math
a, b =input().split()
A = int(a + b)
B = math.isqrt(A)
print("Yes" if B * B == A else "No")