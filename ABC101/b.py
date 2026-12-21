n = input()
s = 0
for i in n:
    s = int(i) + s
print("Yes" if int(n) % s == 0 else "No")