a, b, c, d = map(int,input().split())
A = b/a
C = d/c
if A==C:
  print("DRAW")
elif A>C:
  print("TAKAHASHI")
else:
  print("AOKI")