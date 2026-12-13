n = input()
a = [n[0], n[1], n[2]]
b = [n[2], n[1], n[0]]
print("Yes" if a == b else "No")
#-------------------------------------------------
n = list(input())
print("Yes" if n == n[::-1] else "No")