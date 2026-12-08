#!/bin/sh
# Build the C and assembly seeds and compare all three outputs byte for byte.
# Usage: sh kernel/v0.1c2/seed/a1/build.sh OUTDIR
set -e
D=$(dirname "$0"); O=${1:-/tmp/seed-a1}; mkdir -p "$O"
python3 -I "$D/seed.py" > "$O/tables-py.bin"
cc -O2 -std=c99 -Wall -o "$O/seed_c" "$D/seed.c" && "$O/seed_c" > "$O/tables-c.bin"
nasm -f elf64 "$D/seed.asm" -o "$O/seed.o" && ld -o "$O/seed_asm" "$O/seed.o" && "$O/seed_asm" > "$O/tables-asm.bin"
cmp "$O/tables-py.bin" "$O/tables-c.bin"
cmp "$O/tables-py.bin" "$O/tables-asm.bin"
sha256sum "$O"/tables-*.bin
echo "machine code bytes (text section):"; size "$O/seed.o" | tail -1 | awk '{print $1}'
