s = input()
t = input()
u = input()

s1 = s[0]+t[0]
s2 = s[0]+t[1]
s3 = s[1]+t[0]
s4 = s[1]+t[1]

if u==s1 or u==s2 or u==s3 or u==s4:
    print("Yes")
else:
    print("No")