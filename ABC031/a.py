kougeki, bougyo = map(int,input().split())
kougeki1 = kougeki + 1
bougyo1 = bougyo +1
if kougeki == bougyo:
  print(kougeki*bougyo1)
elif kougeki1*bougyo > kougeki*bougyo1:
  print(kougeki1*bougyo)
else:
  print(kougeki*bougyo1)