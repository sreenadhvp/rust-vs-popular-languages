# 02 Use-after-free and double free (CWE-416 / CWE-415)

**Scenario (C):** a `guest` session is freed; the allocator hands the same memory to a new
`admin` session; the old pointer is still used.
**Scenario (C++):** a reference into a `std::vector` is kept while the vector grows and
reallocates. This is a common bug in *modern* C++.

| Language | What happens | Verdict |
|---|---|---|
| C | Freed "guest" session reads **"admin"**: privilege escalation | ❌ silent |
| C++ | Dangling reference reads garbage (macOS) or crashes (Linux): undefined behaviour. Only an AddressSanitizer debug build names the bug: `heap-use-after-free` | ❌ undefined behaviour |
| Go, Java, JavaScript, Python | Not possible: a garbage collector keeps memory alive while referenced | ✅ at a runtime cost (see benchmark 02) |
| **Rust** | `rust_rejected.rs` → `error[E0502]: cannot borrow 'roles' as mutable because it is also borrowed`; `rust_rejected_double_free.rs` → `error[E0382]: use of moved value` | ✅ compile time, **no GC** |

**How Rust prevents it:** *ownership* (each value has exactly one owner that frees it
once) and *borrowing* (a reference can't outlive its data or coexist with a mutation).
Rust is the only language here that is safe from use-after-free **without** a garbage collector.
