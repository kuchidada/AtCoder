n = int(input()) 
k = int(input()) 
x = int(input()) 
y = int(input()) 

ryoukin = n*x
sagaku = x-y
if n>k:
  print(ryoukin-(sagaku*(n-k)))
else:
  print(ryoukin)