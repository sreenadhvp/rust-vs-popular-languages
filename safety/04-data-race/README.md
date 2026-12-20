# 04 Data race (CWE-362)

**Scenario:** 4 threads each add 1 to a shared counter 1,000,000 times with no lock.
The correct answer is **4,000,000**.

| Language | Result (one run; varies every run) | Verdict |
|---|---|---|
| C | 1,102,063 | ❌ silent wrong answer |
| C++ | 998,509 | ❌ silent wrong answer |
| Go | 1,021,716 (`go run -race` would detect it, but only at runtime) | ❌ silent wrong answer |
| Java (`volatile`) | 1,250,488 | ❌ silent wrong answer |
| JavaScript (`worker_threads` + `SharedArrayBuffer`) | 1,435,614 | ❌ silent wrong answer |
| Python (with the GIL) | 2,561,427 | ❌ silent wrong answer |
| **Rust** | Racy version (`rust_rejected.rs`) → `error[E0373]`, does not compile. Atomic version: **4,000,000** every time | ✅ compile time |

**This is the strongest result in the repo:** all six other languages, including the
memory-safe, garbage-collected ones, compile and run this race and silently lose about 40–75%
of the updates. Rust is the only one that rejects it before the program runs.

**How Rust prevents it:** the `Send` and `Sync` traits mark which types may cross or be shared
between threads, and the borrow rules allow *many readers or one writer*, never both.
Shared mutation must go through `Mutex`, `RwLock` or atomics.
