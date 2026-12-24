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
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# =====シンプル  if 文========================
ife = lambda cond, t, f: print(t if cond else f)
# ife(条件式, t, f)
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ================================================

n, k = mi()
h = li()
count = 0
for i in h:
    if i >= k:
        count += 1
print(count)