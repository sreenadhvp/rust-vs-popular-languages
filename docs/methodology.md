# Methodology and fairness

## Safety demos
- Each bug is written **as similarly as possible** in every language, in plain idiomatic
  code. Output is recorded in [results/safety-output.txt](../results/safety-output.txt).
- C/C++ bug demos are compiled with `-O0`, so the undefined behaviour is predictable and
  visible. With optimisation, undefined behaviour can do *anything*, which is worse.
- Data-race totals change on every run and between platforms. On Linux CI, Python 3.13's
  GIL happened to produce the right total, while every other non-Rust language still lost
  updates. The conclusion holds: only Rust rejects the racy code; the others accept it.
- Platform defaults matter. Ubuntu's C++ toolchain enables library assertions, so the
  out-of-bounds C++ demo aborts there instead of leaking. Both outcomes are in CI logs.
- Tools such as C++ hardening modes, sanitizers, `.at()` and Go's `-race` detector can catch
  some of these bugs. They are **opt-in** and work **at runtime**. Rust's checks are on by
  default and work at **compile time**. The repo shows AddressSanitizer catching the C++
  use-after-free for exactly this reason.

## Benchmarks
- **Same algorithm** in every language. No SIMD, no multithreading, no `unsafe`, no
  hand-tuning. C, C++ and Rust use `-O3`/`opt-level=3`; Go, Java and Node use defaults.
- **Wall time includes start-up** (JVM, Node, Python interpreter); best of 3 runs.
- **Peak memory** is the maximum resident set size reported by `/usr/bin/time`.
- Every implementation must print the **same answer**, or `bench.py` stops.
- The two benchmarks test different things:
  - *Sieve* is CPU- and array-bound: tight loops over one large buffer.
  - *Binary trees* is allocation-heavy: about 67 million small objects created and freed.
    Garbage collectors are good at this, so it is a fair test of the trade-off.

## Limits
- One machine (Apple Silicon). CI re-runs everything on Linux for every push; see the
  Actions tab.
- Python results use the interpreter that ships with macOS (3.9). Newer versions are faster,
  but still far from compiled languages.
- Memory safety doesn't stop logic bugs, injection or supply-chain attacks. Rust's guarantees
  cover *safe* Rust; `unsafe` blocks and C libraries called through FFI need review.
