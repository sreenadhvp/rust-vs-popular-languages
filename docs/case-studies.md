# Case study: Rust vs the industry's most popular languages
Tags: #rust #case-study #python #javascript #java #go #cpp #article
Date: 2026-12-19
Source: company engineering blogs (primary), listed per case

## Summary
Teams rarely rewrite whole products in Rust. They move the **hot path**: the one service
that is slow, eats memory, stalls on GC, or keeps producing security bugs. The results
follow a pattern:
- **vs C/C++:** about the same speed, far fewer memory-safety vulnerabilities.
- **vs Go and Java:** no garbage-collector pauses, so steadier latency and less memory.
- **vs Python and JavaScript:** 10-100x faster, on a small fraction of the CPU.

The counter-case (TypeScript chose Go, not Rust) shows where Rust is the wrong choice.

## Scorecard
| Rust vs | What that language wins | Where Rust wins | Flagship case | Headline result |
|---|---|---|---|---|
| **C / C++** | Huge legacy, every platform | Memory safety at the same speed | Google Android; Cloudflare Pingora | ~1000x lower memory-vuln density; −70% CPU, −67% memory vs NGINX-based service |
| **Go** | Simple, fast to learn, good concurrency | No GC pauses → flat tail latency | Discord Read States | GC spikes every ~2 min gone |
| **Java** | Huge ecosystem, enterprise tooling | Memory footprint, no GC tuning | Amazon Fire TV (reported) | ~10x less memory (reported) |
| **Python** | Fastest to write; AI/data ecosystem | Raw speed + Python bindings | Astral uv; Polars; HF tokenizers | uv 8-10x faster than pip cold, 80-115x warm |
| **JavaScript / TypeScript (Node)** | Web everywhere, fastest to prototype | CPU-bound services | npm auth service; Figma multiplayer | npm: "no alerts" in a year of production; Figma: big speed and memory gains |
| **Counter-case** | — | — | TypeScript compiler → **Go**, not Rust | Rust rejected: cyclic data structures + a port was needed, not a rewrite |

---

## 1. Rust vs C / C++: same speed, safer
### Case A: Google Android (OS platform)
- **Problem:** memory-safety bugs were the largest group of Android vulnerabilities.
- **Move:** write *new* code in Rust; leave old C++ alone. Vulnerabilities are densest in
  new code, so old code gets safer as it ages.
- **Result (2025):** memory-safety bugs fell **below 20%** of Android vulnerabilities for
  the first time. Rust shows about **1000x lower memory-safety vulnerability density** than
  Android's C/C++. Rust changes have about **4x lower rollback rates** and spend about
  **25% less time in code review**. Net new Rust code passed C++ in Q1-Q3 2025.
- **Lesson:** safety *and* speed of delivery improve. Rust isn't slowing the team down.
- Source: https://blog.google/security/rust-in-android-move-fast-fix-things/

### Case B: Cloudflare Pingora (replacing an NGINX-based proxy written in C)
- **Problem:** NGINX's per-worker model unbalanced load across cores; C isn't memory-safe;
  it was hard to extend.
- **Move:** an in-house Rust proxy (Pingora), later open-sourced.
- **Result:** in production, **about 70% less CPU and 67% less memory** for the same traffic
  (Cloudflare's own measurement). Most of the gain is architectural (shared connection
  pools), which Rust made safe to build.
- **Lesson:** Rust lets you build designs that would be too risky in C.
- Source: https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet/

### Supporting data: energy efficiency
Pereira et al. (2017, 27 languages, normalized to C = 1.00) measured energy:
**C 1.00 · Rust 1.03 · C++ 1.34 · Java 1.98 · Go 3.23**. AWS summarizes the study as
Rust/C being "about 50% more efficient than Java and 98% more efficient than Python."
- ⚠ Caveat: van Kempen et al. (2024) argue that energy mostly follows execution time, and
  that the ranking is often over-read. Use it as "faster code uses less energy," not as a
  law about languages.
- Sources: https://aws.amazon.com/blogs/opensource/sustainability-with-rust/ ·
  https://arxiv.org/abs/2410.05460

## 2. Rust vs Go: predictable latency
### Case: Discord Read States service (2020)
- **Service:** tracks which messages every user has read. It is touched on every connect,
  every message sent, and every message read, so it is one of Discord's hottest services.
- **Problem:** Go was fast on average, but its garbage collector forced a run at least every
  **~2 minutes**, scanning a huge cache and causing **latency spikes**. Tuning the GC didn't help.
- **Move:** rewrote the service in Rust. Memory is freed the moment a cache entry is evicted,
  with no collector.
- **Result:** latency matched or beat Go, and **the spikes disappeared**.
- **Lesson:** Go is great until tail latency (p99) matters at scale. Then the GC becomes the
  bottleneck, and Rust removes it.
- ⚠ Secondary sites claim "10x memory" or "90% fewer spikes". Those numbers are not in Discord's post.
- Source: https://discord.com/blog/why-discord-is-switching-from-go-to-rust

## 3. Rust vs Java: memory and footprint
### Evidence (weaker: mostly self-reported)
- Amazon Fire TV team reportedly cut memory by about **10x** moving components to Rust (The New
  Stack). The same article warns that one Java→Rust rewrite was overtaken by Java's own
  improvements.
- Several single-team reports show memory falling **5-20x** (e.g. 7.7 GB → 1.5 GB) and p99
  latency improving several-fold, usually on GC-heavy, memory-hungry workloads.
- **Lesson:** a JVM rarely loses on raw throughput. Rust wins on **memory, startup time and
  GC-free tail latency**, which matters in containers, serverless, and edge/embedded.
- ⚠ No flagship primary case. In the article, call this "a recurring pattern" and keep the claim modest.
- Source: https://thenewstack.io/why-your-rust-adoption-will-probably-fail-and-how-to-beat-the-odds/

## 4. Rust vs Python: Rust powers Python rather than replacing it
### Case A: Astral uv (pip replacement, written in Rust)
- **Result:** Astral's launch benchmark showed **8-10x faster** installs than pip/pip-tools
  without a cache and **80-115x** with a warm cache. Real Python's independent test:
  JupyterLab install in **21.4 s (pip) vs 2.6 s (uv)**, about 8x.
- Astral also makes ruff (linter) and ty (type checker), both in Rust. OpenAI reportedly
  announced it would acquire Astral in March 2026 (verify before quoting).
- Sources: https://astral.sh/blog/uv · https://realpython.com/uv-vs-pip/
### Case B: AI/data engines in Rust with Python front-ends
- **Polars** (DataFrames, a pandas alternative), **Hugging Face tokenizers** and
  **safetensors**, and **candle** (ML inference) all have Rust cores with Python APIs.
- **Lesson:** the winning model is **Python for the user, Rust for the engine**, using
  PyO3/maturin bindings. Rust takes over the parts that used to be written in C/C++.
### Data point from this repo
- Same sieve algorithm, 50M numbers: **C 90 ms · Rust 112 ms · Python 2,899 ms** (about 32x
  slower than C). See [results/benchmarks.md](../results/benchmarks.md).

## 5. Rust vs JavaScript / TypeScript (Node.js)
### Case A: npm (the JavaScript package registry itself), 2019
- **Problem:** the authorization service was a CPU-bound bottleneck in Node.js.
- **Method:** a fair bake-off. The same service was rewritten in **Node.js (about 1 hour),
  Go (2 days) and Rust (about a week)**.
- **Result:** Rust was chosen. In production for over a year **"without a single alert"**.
  The team praised Cargo and the community.
- **Honest cost:** the biggest downside was running *two* stacks, plus slower first-time
  development.
- Source: https://www.rust-lang.org/static/pdfs/Rust-npm-Whitepaper.pdf
### Case B: Figma multiplayer server
- **Problem:** the TypeScript server couldn't keep up. A single document could block the process.
- **Move:** Figma rewrote **only the performance-critical part** in Rust, not the whole
  server (it dropped its full-rewrite plan).
- **Result:** large improvements in speed and memory. Figma's post is the reference;
  quote its numbers from there.
- Source: https://figma.com/blog/rust-in-production-at-figma/

## 6. Counter-case: when Rust lost (TypeScript compiler → Go, 2025)
- Microsoft ported the TypeScript compiler to native code for **about 10x faster builds**
  (VS Code type-check 77.8 s → about 7.5 s) and chose **Go, not Rust**.
- **Why not Rust (Anders Hejlsberg):** they needed a faithful *port* of existing JS code,
  not a redesign. The compiler relies on **cyclic data structures**, which the borrow checker
  makes hard. A GC'd language was a better fit. They tried Rust: "it just wasn't feasible".
- **Lesson for the article:** Rust is the best choice for **new, long-lived, performance-
  or security-critical** code. It is a poor choice for **line-by-line ports of GC-language
  code with heavily shared, cyclic object graphs**. Including this case makes the article
  more credible.
- Sources: https://devblogs.microsoft.com/typescript/ (2025-03-11) ·
  https://thenewstack.io/microsoft-typescript-devs-explain-why-they-chose-go-over-rust-c/

## Cross-case pattern
1. **Migrate the hot path, not the product.** Figma, npm and Discord each moved one service.
   Android moved only new code.
2. **Rust wins where costs come from the runtime**: GC pauses (Go/Java), interpreter speed
   (Python/JS), or memory bugs (C/C++).
3. **The price** is learning curve, compile times, and running two stacks. Every case
   mentions at least one of these.
4. **The payoff is operational:** fewer alerts, fewer CVEs, smaller servers, lower energy.

