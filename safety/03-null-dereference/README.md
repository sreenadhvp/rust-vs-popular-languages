# 03 Null dereference and uninitialised memory (CWE-476 / CWE-457)

**Scenario:** `find_user("bob")` returns "nothing" and the caller uses the result without checking.

| Language | What happens | Verdict |
|---|---|---|
| C | Segmentation fault (exit 139) | ❌ crash |
| C++ | Segmentation fault (exit 139) | ❌ crash |
| Go | `nil pointer dereference` panic | ⚠️ runtime |
| Java | `NullPointerException` | ⚠️ runtime |
| JavaScript | `TypeError: Cannot read properties of null` | ⚠️ runtime |
| Python | `TypeError: object of type 'NoneType' has no len()` | ⚠️ runtime |
| **Rust** | No null exists. "Maybe missing" is `Option<T>`, and using it unchecked (`rust_rejected.rs`) **does not compile**. Reading an uninitialised variable (`rust_rejected_uninitialized.rs`) → `error[E0381]` | ✅ compile time |

**How Rust prevents it:** `Option<T>` makes absence part of the type, so the compiler
forces a `match`/`if let`/`?` before use. Every variable must be initialised before it is read.
