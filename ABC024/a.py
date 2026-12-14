a, b, c, k = map(int,input().split())
s, t = map(int,input().split())

otona_ryoukin = a * s
kodomo_ryoukin = b * t
ryoukin = otona_ryoukin + kodomo_ryoukin

if s+t >=k:
  waribikigaku = (s+t) * c
  print(ryoukin - waribikigaku)
else:
  print(ryoukin)