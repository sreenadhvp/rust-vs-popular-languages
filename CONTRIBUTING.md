# Contributing

Corrections and new languages are welcome. Please keep the comparisons fair.

- **Same algorithm, plain idiomatic code** in every language. No hand-tuned SIMD, unsafe
  tricks or multithreading in benchmarks.
- **New safety demo:** add a folder `safety/NN-name/` with one file per language using the
  standard names (`c.c`, `cpp.cpp`, `go.go`, `Main.java`, `javascript.js`, `python.py`,
  `rust.rs`), a `rust_rejected*.rs` if Rust rejects the bug, and a `README.md` with the result table.
- **New language:** add it to `scripts/run-safety.sh` and `scripts/bench.py`.
- Run `make check safety bench` before opening a pull request, and include your machine
  details if you update `results/`.
- If you think a result is unfair to a language, open an issue. That feedback is valuable.
