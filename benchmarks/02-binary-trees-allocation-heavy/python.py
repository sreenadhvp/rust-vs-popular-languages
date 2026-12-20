import sys
class Node:
    __slots__ = ("l", "r")
    def __init__(self, l, r): self.l, self.r = l, r
def make(d): return Node(None, None) if d == 0 else Node(make(d - 1), make(d - 1))
def check(n): return 1 if n.l is None else 1 + check(n.l) + check(n.r)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 16
stretch = check(make(N + 1))
long_ = make(N)
total = 0
for d in range(4, N + 1, 2):
    for _ in range(2 ** (N - d + 4)):
        total += check(make(d))
print(f"stretch={stretch} total={total} long={check(long_)}")
