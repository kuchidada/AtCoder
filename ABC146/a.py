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

s = ss()
l = {"SUN":7, "MON":6, "TUE":5, "WED":4, "THU":3, "FRI":2, "SAT":1}
print(l[s])