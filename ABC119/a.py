y, m, d = map(int, input().split("/")) 
if (y == 2019 and m == 4 and d <= 30) or (y == 2019 and m <= 3) or (y <2019):
    print("Heisei")
else:
    print("TBD")