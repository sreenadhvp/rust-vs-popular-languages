# 01 Out-of-bounds read (CWE-125 / CWE-787)

**Scenario:** an `account` stores an 8-byte `username`, followed by the `password`. The code
echoes 24 bytes of the username, as if an attacker asked for more than the buffer holds.
Heartbleed was this bug.

| Language | What happens | Verdict |
|---|---|---|
| C | Prints `alice...hunter2-secret..`: **the password leaks** | ❌ silent |
| C++ | Same leak with macOS clang: `std::array::operator[]` is unchecked (`.at()` is opt-in). Ubuntu's compiler enables library assertions by default, so there the program aborts at runtime instead | ❌ silent (⚠️ with hardening) |
| JavaScript | Reads past the end return `undefined` with no error | ⚠️ silent wrong data |
| Go | Runtime panic at index 8 | ⚠️ runtime |
| Java | `ArrayIndexOutOfBoundsException` at index 8 | ⚠️ runtime |
| Python | `IndexError` at index 8 | ⚠️ runtime |
| **Rust** | Bounds check stops at index 8; `.get()` returns `None` | ✅ no leak, no undefined behaviour |

**How Rust prevents it:** every slice and array access is bounds-checked, at little cost
because the optimiser removes checks it can prove unnecessary. Idiomatic Rust uses
iterators and `.get()`, so most indexing never happens.
