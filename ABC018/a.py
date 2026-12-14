a = int(input())
b = int(input())
c = int(input())
A = [a, b, c]

B = sorted(A, reverse=True) 

for x in A:
    print(B.index(x) + 1)