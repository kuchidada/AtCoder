w, h = map(int,input().split())
if w == 4 and h == 3:
  print("4:3")
elif w == 16 and h == 9:
  print("16:9")
elif w%16==0 and h%9==0:
  print("16:9")
elif w%4==0 and h%3==0:
  print("4:3")
