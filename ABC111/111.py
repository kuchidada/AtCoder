n = input()
a = []
for i in n:
    if i == "1":
        a.append("9")
    else:
        a.append("1")
A = "".join(a)
print(A)