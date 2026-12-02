# https://open.kattis.com/problems/splitthebill
n,m = map(int, input().split()) 
# n = friends, m = meals
total_bill = 0
for i in range(m):
    total_bill = int(input()) + total_bill
    # the following is considered more idiomatic:
    # total_bill += int(input())

if total_bill % n == 0:
    print(1) # split bill
else:
    print(0) # cant split


# this could be better approch
"""
n, m = map(int, input().split())
total_bill = sum(int(input()) for _ in range(m))
print(1 if total_bill % n == 0 else 0)
"""