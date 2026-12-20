#!/usr/bin/env bash
# Proves each safety/*/rust_rejected*.rs is REJECTED by the Rust compiler. Exits 1 if any compiles.
cd "$(dirname "$0")/.." || exit 1
tmp=$(mktemp -d); status=0
for f in safety/*/rust_rejected*.rs; do
  if rustc --edition 2021 -o "$tmp/x" "$f" 2>"$tmp/err"; then
    echo "UNEXPECTED: $f compiled"; status=1
  else
    printf 'rejected  %-58s %s\n' "$f" "$(grep -m1 '^error' "$tmp/err")"
  fi
done
rm -rf "$tmp"; exit $status
