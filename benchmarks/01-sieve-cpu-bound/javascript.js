const n = Number(process.argv[2] ?? 50_000_000);
const p = new Uint8Array(n + 1).fill(1); p[0] = p[1] = 0;
for (let i = 2; i * i <= n; i++) if (p[i]) for (let j = i * i; j <= n; j += i) p[j] = 0;
let c = 0; for (let i = 0; i <= n; i++) c += p[i];
console.log(c);
