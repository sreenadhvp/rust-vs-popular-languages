import sys
n = int(sys.argv[1]) if len(sys.argv) > 1 else 50_000_000
p = bytearray([1]) * (n + 1); p[0] = p[1] = 0
i = 2
while i * i <= n:
    if p[i]:
        for j in range(i * i, n + 1, i):
            p[j] = 0
    i += 1
print(sum(p))
