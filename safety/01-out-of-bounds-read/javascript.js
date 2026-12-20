// JavaScript: out-of-range reads silently return undefined. No leak, but no error either.
const username = new Uint8Array([97, 108, 105, 99, 101, 0, 0, 0]);
let out = "", undef = 0;
for (let i = 0; i < 24; i++) {
  const ch = username[i];
  if (ch === undefined) { undef++; continue; }
  out += ch ? String.fromCharCode(ch) : ".";
}
console.log(`JS     : ${out}   <- ${undef} reads returned undefined silently (no error raised)`);
