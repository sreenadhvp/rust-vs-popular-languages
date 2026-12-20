# Rust vs popular languages: memory safety and speed, in runnable code

[![verify](https://github.com/sreenadhvp/rust-vs-popular-languages/actions/workflows/ci.yml/badge.svg)](https://github.com/sreenadhvp/rust-vs-popular-languages/actions/workflows/ci.yml)
![languages](https://img.shields.io/badge/languages-C%20%7C%20C%2B%2B%20%7C%20Go%20%7C%20Java%20%7C%20JavaScript%20%7C%20Python%20%7C%20Rust-blue)
![license](https://img.shields.io/badge/license-MIT-green)

> **In one sentence:** the same programs, with the same bugs, written in the 7 most popular
> programming languages, show that **Rust is the only one that blocks all four classic
> security mistakes before the program even runs**, while staying close to C's speed.

**New to programming?** Start with the [plain-English guide](docs/plain-english-guide.md):
it uses everyday analogies and has a glossary.

---

## Why this exists
About **70% of serious security vulnerabilities** in large software products (Windows,
Chrome, Android) are **memory-safety bugs**. That is the figure from Microsoft and Google.
Governments now urge companies to move to memory-safe languages. This repo lets anyone
**see and re-run** the difference, instead of taking it on trust.

## What's inside
| | What | Where |
|---|---|---|
| 🛡️ | **4 classic bugs × 7 languages**: what each language does when the code is wrong | [`safety/`](safety/) |
| ⚡ | **2 benchmarks × 7 languages**: speed and memory for the same algorithm | [`benchmarks/`](benchmarks/) |
| 🏢 | **Industry case studies**: Android, Cloudflare, Discord, npm, Figma, uv, plus a counter-example | [`docs/case-studies.md`](docs/case-studies.md) |
| 📖 | **Plain-English guide and glossary** | [`docs/plain-english-guide.md`](docs/plain-english-guide.md) |
| ⚖️ | **Methodology and fairness notes** | [`docs/methodology.md`](docs/methodology.md) |
| ✅ | **Automatic re-check on Linux** for every change (GitHub Actions) | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) |

---

## Result 1: safety (the same bug in every language)
✅ prevented before running · ⚠️ caught only while running · ❌ silent leak, crash or wrong answer

| Bug | Everyday analogy | C | C++ | Go | Java | JS | Python | **Rust** |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| [Out-of-bounds read](safety/01-out-of-bounds-read/) | Reading past your page into someone's private file | ❌ leaks password | ❌ leaks password¹ | ⚠️ | ⚠️ | ⚠️ silent `undefined` | ⚠️ | ✅ |
| [Use-after-free](safety/02-use-after-free/) | A returned hotel key that still opens the room | ❌ guest → **admin** | ❌ | ✅ GC | ✅ GC | ✅ GC | ✅ GC | ✅ **no GC** |
| [Null dereference](safety/03-null-dereference/) | Dialling a contact that has no number | ❌ crash | ❌ crash | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ✅ |
| [Data race](safety/04-data-race/) | 4 cashiers overwriting one ledger | ❌ | ❌ | ❌ | ❌ | ❌ | ❌² | ✅ |

¹ Ubuntu's compiler turns on extra checks by default, so there it stops at runtime (⚠️) instead of leaking; macOS clang does not.
² Lost updates on Python 3.9 (macOS). On Python 3.13 (Linux CI) the GIL happened to give the right total, but that is not guaranteed, and free-threaded Python removes the GIL.

**The headline:** in the data-race test, 4 threads each add 1 a million times, so the
answer should be **4,000,000**. Every language except Rust **compiled the racy code without
complaint**, and on this Mac every one of them silently got the wrong answer:

```
C      : expected 4000000, got 1102063   <- lost updates
C++    : expected 4000000, got 998509    <- lost updates
Go     : expected 4000000, got 1021716   <- lost updates
Java   : expected 4000000, got 1250488   <- lost updates
JS     : expected 4000000, got 1435614   <- lost updates
Python : expected 4000000, got 2561427   <- lost updates
Rust   : the racy version does not compile; the correct version gives 4000000 every time
```

Each unsafe version written in Rust is **rejected by the compiler**, and `make check` proves it:

```
rejected  02-use-after-free/rust_rejected.rs        error[E0502]: cannot borrow `roles` as mutable because it is also borrowed
rejected  02-use-after-free/rust_rejected_double_free.rs  error[E0382]: use of moved value: `data`
rejected  03-null-dereference/rust_rejected_uninitialized.rs  error[E0381]: used binding `secret` isn't initialized
rejected  04-data-race/rust_rejected.rs             error[E0373]: closure may outlive the current function
```
Full output: [results/safety-output.txt](results/safety-output.txt)

## Result 2: speed and memory
Same algorithm in every language, best of 5 runs, Apple Silicon. Full table with tool
versions: [results/benchmarks.md](results/benchmarks.md)

**01 Sieve: primes up to 50 million** (number crunching)

| | C | C++ | **Rust** | Go | Java | JavaScript | Python |
|---|---:|---:|---:|---:|---:|---:|---:|
| Time (ms) | 90 | 108 | 112 | 128 | 151 | 142 | 2,899 |
| vs C | 1.00x | 1.20x | 1.24x | 1.42x | 1.67x | 1.57x | 32.17x |
| Peak memory (MB) | 49.9 | 49.9 | 50.1 | 54.2 | 92.8 | 104.8 | 56.9 |

**02 Binary trees, depth 18** (about 67 million small objects created and freed)

| | C | C++ | **Rust** | Go | Java | JavaScript | Python |
|---|---:|---:|---:|---:|---:|---:|---:|
| Time (ms) | 606 | 734 | 619 | 517 | 290 | 473 | 15,313 |
| vs C | 1.00x | 1.21x | 1.02x | 0.85x | 0.48x | 0.78x | 25.25x |
| Peak memory (MB) | 18.3 | 18.4 | 18.6 | 45.2 | 843.2 | 328.9 | 58.0 |

**What it means:**
- **Rust is close to C's speed while being memory-safe:** 2% slower than C on binary trees and
  24% slower on the sieve, where its automatic bounds checks cost a little. It is on par with C++.
- **Garbage-collected languages trade memory for speed.** Java and JavaScript are quick at
  creating millions of small objects, but used 45x and 18x more memory than Rust.
  On cloud servers and phones, memory costs money and battery.
- **Python is 25–32x slower** in pure-Python code. That is why Python's modern tools
  (uv, ruff, Polars, Hugging Face tokenizers) are built in Rust underneath.

## Result 3: industry evidence
| Company | Moved from | Result |
|---|---|---|
| Google Android | C/C++ | Memory bugs fell **below 20%** of vulnerabilities; about **1000x** fewer memory bugs per line of Rust |
| Cloudflare | C (NGINX-based proxy) | **−70% CPU, −67% memory** for the same traffic |
| Discord | Go | Garbage-collector latency spikes **eliminated** |
| npm | JavaScript | Rust service ran a year **"without a single alert"** |
| Microsoft TypeScript | JavaScript → **Go, not Rust** | Counter-example: Rust is a poor fit for line-by-line ports of GC code |

Details and sources: [docs/case-studies.md](docs/case-studies.md)

---

## Run it yourself
You need: a C/C++ compiler, [Rust](https://rustup.rs), [Go](https://go.dev/dl/),
a JDK ([Temurin](https://adoptium.net)), [Node.js](https://nodejs.org) and Python 3.

```bash
git clone https://github.com/sreenadhvp/rust-vs-popular-languages
cd rust-vs-popular-languages
make safety   # 4 bugs × 7 languages
make check    # Rust compiler rejects every unsafe version
make bench    # speed + memory -> results/benchmarks.md
```

## Project structure
```
rust-vs-popular-languages/
├── README.md                          ← you are here
├── safety/                            ← 4 bugs × 7 languages (each folder has its own README)
│   ├── 01-out-of-bounds-read/
│   ├── 02-use-after-free/
│   ├── 03-null-dereference/
│   └── 04-data-race/
│       ├── c.c  cpp.cpp  go.go  Main.java  javascript.js  python.py
│       ├── rust.rs                    ← safe Rust version (compiles, correct)
│       ├── rust_rejected.rs           ← the bug in Rust (the compiler refuses it)
│       └── README.md                  ← result table + explanation
├── benchmarks/
│   ├── 01-sieve-cpu-bound/            ← number crunching
│   └── 02-binary-trees-allocation-heavy/  ← millions of small objects
├── results/                           ← recorded output (safety-output.txt, benchmarks.md)
├── docs/
│   ├── plain-english-guide.md         ← start here if you're not a programmer
│   ├── methodology.md                 ← how the tests were kept fair
│   └── case-studies.md                ← real companies, real numbers, sources
├── scripts/                           ← run-safety.sh, check-rust-rejects.sh, bench.py
├── Makefile                           ← make safety | check | bench
├── .github/workflows/ci.yml           ← re-runs everything on Linux for every change
├── CONTRIBUTING.md
└── LICENSE                            ← MIT
```

## Honest limits
Rust is harder to learn and slower to compile. It doesn't prevent logic mistakes, and code
marked `unsafe` or C libraries called through FFI still need care. Sanitizers and runtime
detectors (C++ ASan, Go `-race`) can catch some of these bugs, but they are opt-in and only
work while running. See [docs/methodology.md](docs/methodology.md).

## Sources
- Microsoft MSRC (2019), *We need a safer systems programming language*: https://www.microsoft.com/en-us/msrc/blog/2019/07/we-need-a-safer-systems-programming-language
- CISA, *The urgent need for memory safety in software products*: https://cisa.gov/news-events/news/urgent-need-memory-safety-software-products
- CISA/NSA, *The Case for Memory Safe Roadmaps*: https://www.cisa.gov/case-memory-safe-roadmaps
- MITRE CWE Top 25 (2025): https://cwe.mitre.org/top25/archive/2025/2025_cwe_top25
- Google (2025), *Rust in Android: move fast and fix things*: https://blog.google/security/rust-in-android-move-fast-fix-things/

## Author and license
Created by **Sreenadh Payyambally** · MIT License · corrections welcome (see [CONTRIBUTING.md](CONTRIBUTING.md))
