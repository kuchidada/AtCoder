# =====テンプレ====================================

# =====入力待ち====================================
ss = lambda: input()
si = lambda: input().split()
ii = lambda: int(input())
mi = lambda: map(int, input().split())
li = lambda: list(map(int, input().split()))
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# =====シンプル Yes/No if 文========================
ifYES = lambda cond: print("YES" if cond else "NO")
ifYes = lambda cond: print("Yes" if cond else "No")
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ================================================


s = ss()
t = ss()
count = 0
for i in range (3):
    if s[i] == t[i]:
        count += 1
print(count)