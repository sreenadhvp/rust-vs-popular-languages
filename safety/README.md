# Safety demos: the same bug in 7 languages

Each folder holds **one classic bug**, written as similarly as possible in C, C++, Go, Java,
JavaScript, Python and Rust. Run them all with `make safety` (output: [../results/safety-output.txt](../results/safety-output.txt)).

| Folder | Bug | CWE | Real-world example |
|---|---|---|---|
| [01-out-of-bounds-read](01-out-of-bounds-read/) | Reading past the end of a buffer | 125 / 787 | Heartbleed (OpenSSL, 2014) |
| [02-use-after-free](02-use-after-free/) | Using memory after it was freed | 416 / 415 | #2 among actively exploited weaknesses (CWE KEV 2025) |
| [03-null-dereference](03-null-dereference/) | Using a "missing" value as if it exists | 476 / 457 | Tony Hoare's "billion-dollar mistake" |
| [04-data-race](04-data-race/) | Two threads writing the same data at once | 362 | Therac-25 radiation overdoses (race condition) |

## File naming (same in every folder)
| File | Meaning |
|---|---|
| `c.c`, `cpp.cpp`, `go.go`, `Main.java`, `javascript.js`, `python.py` | The bug, written plainly in that language |
| `rust.rs` | The same program in safe Rust. It compiles, and it is correct |
| `rust_rejected*.rs` | The bug written in Rust. **The compiler refuses it.** `make check` proves this |

## How to read the results
- ❌ **silent**: wrong result, leaked data or crash. Nothing warns you.
- ⚠️ **runtime**: the language detects it, but only when that line runs (in production, possibly).
- ✅ **prevented**: the bug cannot exist in a program that compiles.
