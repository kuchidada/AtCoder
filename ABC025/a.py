s = input()
n = int(input())
words = []

for i in s:
    for j in s:
        words.append(i + j)
words.sort()
print(words[n - 1])