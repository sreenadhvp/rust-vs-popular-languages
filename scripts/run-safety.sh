#!/usr/bin/env bash
# Runs every safety demo in all 7 languages, then shows Rust rejecting the unsafe versions.
# Needs: cc/c++ (clang or gcc), rustc, go, javac/java, node, python3
cd "$(dirname "$0")/.." || exit 1
B=build/safety; mkdir -p "$B"
CC=${CC:-cc}; CXX=${CXX:-c++}

crash_safe() {
  sh -c "$1; exit \$?" 2>/dev/null; local rc=$?
  case $rc in 0) ;; 139) echo "         -> crashed (exit 139, segmentation fault)";;
    134) echo "         -> aborted (exit 134, a runtime check stopped it)";; *) echo "         -> crashed (exit $rc)";; esac
}

demo() {  # $1 = folder under safety/
  local d=safety/$1 o=$B/$1; mkdir -p "$o"
  [ -f $d/c.c ]       && $CC  -O0 -w -pthread -o $o/c $d/c.c && crash_safe ./$o/c
  [ -f $d/cpp.cpp ]   && $CXX -std=c++17 -O0 -w -pthread -o $o/cpp $d/cpp.cpp && crash_safe ./$o/cpp
  [ -f $d/rust.rs ]   && rustc -O --edition 2021 -o $o/rust $d/rust.rs 2>/dev/null && ./$o/rust
  [ -f $d/go.go ]     && go run $d/go.go
  [ -f $d/Main.java ] && javac -d $o $d/Main.java && java -cp $o Main
  [ -f $d/javascript.js ] && node $d/javascript.js
  [ -f $d/python.py ] && python3 $d/python.py
  return 0
}

echo "=================== 01 Out-of-bounds read (CWE-125/787) ==================="; demo 01-out-of-bounds-read
echo; echo "=================== 02 Use-after-free (CWE-416) ==================="; demo 02-use-after-free
echo "C++ with AddressSanitizer (special debug build) catches it only at runtime:"
$CXX -std=c++17 -g -fsanitize=address -w -o $B/02-use-after-free/cpp_asan safety/02-use-after-free/cpp.cpp \
  && ./$B/02-use-after-free/cpp_asan 2>&1 | grep -m1 -o 'AddressSanitizer: [a-z-]*' | sed 's/^/  -> /'
echo "Go / Java / JS / Python: not possible (a garbage collector keeps memory alive)"
echo; echo "=================== 03 Null dereference (CWE-476) ==================="; demo 03-null-dereference
echo; echo "=================== 04 Data race (CWE-362) ==================="; demo 04-data-race
echo; echo "=================== Rust rejects the unsafe versions at COMPILE time ==================="
scripts/check-rust-rejects.sh
