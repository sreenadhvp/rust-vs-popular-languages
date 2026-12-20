# One-command entry points. Requires: cc/c++, rustc, go, javac/java, node, python3
.PHONY: all safety check bench clean

all: safety bench                 ## run everything

safety:                           ## run the 4 bug demos in all 7 languages
	@./scripts/run-safety.sh | tee results/safety-output.txt

check:                            ## prove Rust rejects every unsafe version (exit 1 if not)
	@./scripts/check-rust-rejects.sh

bench:                            ## time both benchmarks -> results/benchmarks.md
	@python3 scripts/bench.py --runs 5

clean:
	rm -rf build
