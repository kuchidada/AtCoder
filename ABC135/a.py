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

a, b = mi()
if (a + b) % 2 == 0:
    print((a + b) // 2)
else:
    print("IMPOSSIBLE")