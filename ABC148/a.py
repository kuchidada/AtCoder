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

a = ii()
b = ii()
set1 = {1, 2, 3}
set2 = {a, b}
print((set1 - set2).pop())