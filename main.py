# 1
n = int(input())
while n > 0:
    print(n % 10, end=" ")
    n //= 10

# 2
n = int(input())
rev = 0
temp = n
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
print(rev == n)

# 3
n = int(input())
c = 0
while n > 0:
    if n % 2 == 0:
        c += 1
    n //= 10
print(c)

# 4
n = int(input())
s = 0
while n > 0:
    d = n % 10
    s += d * d
    n //= 10
print(s)

# 5
n = int(input())
p = 1
while n > 0:
    d = n % 10
    if d != 0:
        p *= d
    n //= 10
print(p)
