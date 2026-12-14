n, s, t = map(int,input().split())
w = int(input())
A = []
for _ in range(n-1):
  a = int(input())
  A.append(a)
count=0
if s<=w<=t:
    count+=1

for i in A:
    w = w + i
    if s<=w<=t:
        count+=1
print(count)