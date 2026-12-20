# Benchmark results

Machine: Darwin arm64, arm
Date: 2026-12-20 · best of 5 runs · wall time includes start-up

| Toolchain | Version |
|---|---|
| C/C++ | `Apple clang version 21.0.0 (clang-2100.5.3.3)` |
| Rust | `rustc 1.100.1 (20ddd0171 2026-11-25)` |
| Go | `go version go1.27.5 darwin/arm64` |
| Java | `openjdk version "25.0.5.1" 2026-11-17 LTS` |
| Node.js | `v26.15.1` |
| Python | `Python 3.9.6` |

## 01-sieve-cpu-bound (`50000000`) → answer `3001134`

| Language | Time (ms) | vs C | Peak memory (MB) |
|---|---:|---:|---:|
| C | 90 | 1.00x | 49.9 |
| C++ | 108 | 1.20x | 49.9 |
| **Rust** | 112 | 1.24x | 50.1 |
| Go | 128 | 1.42x | 54.2 |
| JavaScript | 142 | 1.57x | 104.8 |
| Java | 151 | 1.67x | 92.8 |
| Python | 2,899 | 32.17x | 56.9 |

## 02-binary-trees-allocation-heavy (`18`) → answer `stretch=1048575 total=66759344 long=524287`

| Language | Time (ms) | vs C | Peak memory (MB) |
|---|---:|---:|---:|
| Java | 290 | 0.48x | 843.2 |
| JavaScript | 473 | 0.78x | 328.9 |
| Go | 517 | 0.85x | 45.2 |
| C | 606 | 1.00x | 18.3 |
| **Rust** | 619 | 1.02x | 18.6 |
| C++ | 734 | 1.21x | 18.4 |
| Python | 15,313 | 25.25x | 58.0 |
