a, b = map(int,input().split())
print(a + b if a == b else max(a,b) +(max(a,b) - 1))