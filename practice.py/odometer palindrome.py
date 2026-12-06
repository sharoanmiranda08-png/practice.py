
t = int(input())

for _ in range(t):
    n = int(input())
    found = False

    for i in range(1, 1000001):
        num = (n + i) % 1000000
        s = str(num).zfill(6)

        rev = ""
        for j in range(5, -1, -1):
            rev += s[j]

        if s == rev:
            print(s, i)
            found = True
            break
