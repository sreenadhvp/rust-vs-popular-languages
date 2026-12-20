const make = (d) => (d === 0 ? { l: null, r: null } : { l: make(d - 1), r: make(d - 1) });
const check = (n) => (n.l === null ? 1 : 1 + check(n.l) + check(n.r));
const N = Number(process.argv[2] ?? 16);
const stretch = check(make(N + 1));
const long = make(N);
let total = 0;
for (let d = 4; d <= N; d += 2) { const it = 2 ** (N - d + 4); for (let i = 0; i < it; i++) total += check(make(d)); }
console.log(`stretch=${stretch} total=${total} long=${check(long)}`);
