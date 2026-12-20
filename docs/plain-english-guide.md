# The plain-English guide (no programming background needed)

## What is this project?
Software is written in *programming languages*. This project takes the 7 most widely used
ones (C, C++, Go, Java, JavaScript, Python and Rust) and gives each the **same tasks**:
1. **Four classic mistakes** that cause most of the world's security breaches. What happens
   when each language meets them?
2. **Two speed tests.** How fast is each language, and how much memory does it use?

## Why does it matter?
About **70% of serious security holes** in big software products (Windows, Chrome,
Android) come from one family of mistakes: **memory-safety bugs**. Governments (the US
CISA, the NSA and their partners) now urge companies to move to *memory-safe* languages.
Rust is the memory-safe language built for the places where speed matters most:
operating systems, browsers, cloud servers, cars and phones.

## The four mistakes, with everyday analogies
| Mistake | Analogy | Why it's dangerous |
|---|---|---|
| **Out-of-bounds read** | You ask a librarian for "the 24 pages after page 1" of an 8-page leaflet, and they keep reading into the *next* person's private file | Leaks secrets such as passwords. Heartbleed (2014) did this. |
| **Use-after-free** | You hand back a hotel key card, but it still opens the room, now occupied by someone else | Attackers can take over the room, meaning the program |
| **Null dereference** | You phone a number from a contact that says "no number" and the phone crashes | Crashes apps and servers |
| **Data race** | Four cashiers update the same paper ledger at once and overwrite each other's entries | Totals come out wrong with no warning: money, stock, medical doses |

## What the results mean
- ❌ **Silent failure**: the program leaks, crashes or gives a wrong answer, and nothing warns you.
- ⚠️ **Caught while running**: the language notices, but only when the faulty line runs,
  which may be in front of customers.
- ✅ **Prevented**: the mistake is caught **before the program is even built**, so it can
  never reach users.

**Key finding:** only Rust achieves ✅ for all four mistakes. For the "four cashiers"
problem, every other language accepted the faulty code, and on our test Mac **every one
of them gave the wrong total** (about 1–2.5 million instead of 4 million). Python sometimes
gets lucky, which makes the mistake harder to notice. Rust refused to build the faulty
version at all.

## What about speed?
- Rust runs close to C, the long-time speed champion: 2–24% slower in these tests,
  and on par with C++, while staying safe.
- Python is 25–32x slower at raw calculation. That is why Python's own modern tools are
  increasingly built in Rust underneath.
- Java and JavaScript can be faster at creating millions of tiny objects, but they used
  **18–45x more memory** to do it. On cloud servers, memory costs money.

## Is Rust perfect?
No. It takes longer to learn, it builds (compiles) more slowly, and it cannot prevent
*logic* mistakes, such as a wrong tax rate. Some projects choose other languages for good
reasons; see the TypeScript example in [case-studies.md](case-studies.md). But for software
where security and speed both matter, the evidence here and in industry is strong.

## Glossary
| Term | Meaning |
|---|---|
| **Compile / compiler** | Translating code into a runnable program. Rust's compiler checks for safety mistakes during this step |
| **Compile-time vs runtime** | *Compile-time* = while building, before users see it. *Runtime* = while the program is running |
| **Memory** | The computer's short-term workspace where a program keeps its data |
| **Memory-safe** | The language stops a program from reading or writing memory it shouldn't |
| **Garbage collector (GC)** | An automatic cleaner that frees unused memory. Safe, but costs extra memory and causes short pauses. Go, Java, JavaScript and Python use one; Rust and C don't |
| **Ownership / borrowing** | Rust's rules: every piece of data has exactly one owner, and others may only *borrow* it under strict rules the compiler checks |
| **Thread** | One of several tasks a program runs at the same time |
| **CWE** | Common Weakness Enumeration: the standard catalogue of software weakness types (e.g. CWE-416 = use-after-free) |
| **Segmentation fault** | The operating system killing a program that touched memory it doesn't own |
| **Benchmark** | A standard task used to compare speed fairly |
