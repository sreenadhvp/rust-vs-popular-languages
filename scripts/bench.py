#!/usr/bin/env python3
"""Builds and times every benchmark in every language; writes results/benchmarks.md.

Wall time = best of RUNS runs (includes process/VM start-up).
Peak memory = maximum resident set size reported by /usr/bin/time.
Usage: python3 scripts/bench.py [--runs 3]   (or: make bench)
"""
import argparse, os, platform, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build", "bench")
BENCHES = {"01-sieve-cpu-bound": "50000000", "02-binary-trees-allocation-heavy": "18"}
LANGS = ["C", "C++", "Rust", "Go", "Java", "JavaScript", "Python"]


def sh(cmd, **kw):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, **kw)


def build(lang, bench):
    src, out = os.path.join(ROOT, "benchmarks", bench), os.path.join(BUILD, bench)
    os.makedirs(out, exist_ok=True)
    steps = {
        "C": (f"cc -O3 -o {out}/c {src}/c.c", f"{out}/c"),
        "C++": (f"c++ -std=c++17 -O3 -o {out}/cpp {src}/cpp.cpp", f"{out}/cpp"),
        "Rust": (f"rustc -C opt-level=3 --edition 2021 -o {out}/rust {src}/rust.rs", f"{out}/rust"),
        "Go": (f"go build -o {out}/go {src}/go.go", f"{out}/go"),
        "Java": (f"javac -d {out} {src}/Main.java", f"java -cp {out} Main"),
        "JavaScript": ("true", f"node {src}/javascript.js"),
        "Python": ("true", f"python3 {src}/python.py"),
    }
    b, run = steps[lang]
    r = sh(b)
    if r.returncode:
        sys.exit(f"build failed for {lang}/{bench}:\n{r.stderr}")
    return run


def measure(cmd, arg):
    tflag = "-l" if platform.system() == "Darwin" else "-v"
    t0 = time.perf_counter()
    r = sh(f"/usr/bin/time {tflag} {cmd} {arg}")
    wall = time.perf_counter() - t0
    if r.returncode:
        sys.exit(f"run failed: {cmd}\n{r.stderr}")
    if tflag == "-l":
        rss = int(re.search(r"(\d+)\s+maximum resident set size", r.stderr).group(1))
    else:
        rss = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", r.stderr).group(1)) * 1024
    return wall, rss, r.stdout.strip()


def version(cmd):
    r = sh(cmd)
    return (r.stdout or r.stderr).strip().splitlines()[0]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--runs", type=int, default=5)
    a = ap.parse_args()
    lines = ["# Benchmark results", "",
             f"Machine: {platform.system()} {platform.machine()}, {platform.processor() or ''}".rstrip(", "),
             f"Date: {time.strftime('%Y-%m-%d')} · best of {a.runs} runs · wall time includes start-up", "",
             "| Toolchain | Version |", "|---|---|"]
    for name, cmd in [("C/C++", "cc --version"), ("Rust", "rustc --version"), ("Go", "go version"),
                      ("Java", "java -version"), ("Node.js", "node --version"), ("Python", "python3 --version")]:
        lines.append(f"| {name} | `{version(cmd)}` |")
    for bench, arg in BENCHES.items():
        rows, expected = [], None
        for lang in LANGS:
            cmd = build(lang, bench)
            best = None
            for _ in range(a.runs):
                w, rss, out = measure(cmd, arg)
                if best is None or w < best[0]:
                    best = (w, rss, out)
            expected = expected or best[2]
            if best[2] != expected:
                sys.exit(f"{lang}/{bench}: wrong answer {best[2]!r} (expected {expected!r})")
            rows.append((lang, *best))
            print(f"{bench:34} {lang:11} {best[0]*1000:9.0f} ms {best[1]/2**20:8.1f} MB", flush=True)
        base_t = next(r[1] for r in rows if r[0] == "C")
        lines += ["", f"## {bench} (`{arg}`) → answer `{expected}`", "",
                  "| Language | Time (ms) | vs C | Peak memory (MB) |", "|---|---:|---:|---:|"]
        for lang, w, rss, _ in sorted(rows, key=lambda r: r[1]):
            name = f"**{lang}**" if lang == "Rust" else lang
            lines.append(f"| {name} | {w*1000:,.0f} | {w/base_t:.2f}x | {rss/2**20:,.1f} |")
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "benchmarks.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\nwrote results/benchmarks.md")


if __name__ == "__main__":
    main()
