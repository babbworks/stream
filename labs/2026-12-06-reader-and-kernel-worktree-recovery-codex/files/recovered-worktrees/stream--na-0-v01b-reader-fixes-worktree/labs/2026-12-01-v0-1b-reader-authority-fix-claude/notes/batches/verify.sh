#!/bin/sh
# Usage: verify.sh <dir holding experiments/v01b-reader as published in lab 2026-12-01-v0-1b-reference-reader-claude>
# Applies RA-1..RA-4 to a COPY, checks every stage against SHA256SUMS, then unrolls RA-4..RA-1 and checks the base again.
set -e
SRC=$1; HERE=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
K=experiments/v01b-reader/stream01b/kernel.py; T=experiments/v01b-reader/tests/test_kernel_full.py
mkdir -p "$W/experiments/v01b-reader/stream01b" "$W/experiments/v01b-reader/tests"
cp "$SRC/stream01b/kernel.py" "$W/$K"; cp "$SRC/tests/test_kernel_full.py" "$W/$T"
chk() { want=$(grep " state:$1 " "$HERE/SHA256SUMS" | cut -d' ' -f1 | tr '\n' ' ')
        got="$(sha256sum "$W/$K" | cut -d' ' -f1) $(sha256sum "$W/$T" | cut -d' ' -f1) "
        [ "$want" = "$got" ] && echo "ok  state $1" || { echo "BAD state $1"; exit 1; }; }
chk base
for n in 1 2 3 4; do
  (cd "$W" && patch -s -p1 < "$(ls "$HERE"/RA-$n-*.patch)"); chk RA-$n
done
for n in 4 3 2 1; do
  (cd "$W" && patch -s -R -p1 < "$(ls "$HERE"/RA-$n-*.patch)")
done
chk base; echo "applied RA-1..RA-4 and unrolled to base: all hashes match"; rm -rf "$W"
