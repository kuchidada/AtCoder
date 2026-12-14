import math

a = int(input())
b = int(input())
n = int(input())

lcm = math.lcm(a, b)
ans = lcm

while ans < n:
    ans += lcm

print(ans)