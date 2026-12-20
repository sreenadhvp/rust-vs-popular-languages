# Benchmarks: speed and memory for the same algorithm

Each folder solves one problem with the **same algorithm in all 7 languages**. Every
version must print the same answer, or the run stops. Run `make bench`; results are
written to [../results/benchmarks.md](../results/benchmarks.md).

| Folder | What it does | What it tests | In everyday terms |
|---|---|---|---|
| [01-sieve-cpu-bound](01-sieve-cpu-bound/) | Counts the prime numbers up to 50 million (Sieve of Eratosthenes) | Raw number-crunching over one big block of memory | "How fast can you tick boxes on a 50-million-row checklist?" |
| [02-binary-trees-allocation-heavy](02-binary-trees-allocation-heavy/) | Builds and throws away about 67 million small linked objects (binary trees, depth 18) | How a language creates and cleans up memory | "How fast can you set up and tear down millions of tiny folders, and how big a desk do you need?" |

## Results (best of 5 runs, Apple Silicon)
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

## How to read it
- **Time:** lower is better. "vs C" shows how many times C's time each language takes.
- **Peak memory:** the most RAM the program used at once. Lower is cheaper to run.
- In benchmark 02, garbage-collected languages (Java, JavaScript, Go) delay clean-up and
  free memory in bulk. That can be **faster**, but it needs much **more memory**. Rust and C
  free each object immediately. It's a real trade-off, shown honestly.

Fairness rules: [../docs/methodology.md](../docs/methodology.md)
