#!/bin/sh
# Build GNU Awk 3.1.5, the awk on MHI2 units (/mnt/app/armle/usr/bin/gawk), for host tests.
# Output: .cache/gawk-3.1.5/gawk (ignored by git). Tests use it automatically when present.
set -eu
ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT=$ROOT/.cache/gawk-3.1.5
SHA256=463dcb9d0ca398b1d4f5a332f6cd9cec56441265fca616f2ea1b44d459e9f0f8
[ -x "$OUT/gawk" ] && { "$OUT/gawk" --version | head -1; exit 0; }
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
curl -sSfL -o "$WORK/gawk.tar.gz" https://ftp.gnu.org/gnu/gawk/gawk-3.1.5.tar.gz
echo "$SHA256  $WORK/gawk.tar.gz" | shasum -a 256 -c - >/dev/null
tar -xzf "$WORK/gawk.tar.gz" -C "$WORK"
cd "$WORK/gawk-3.1.5"
# 2005 sources: relax modern compiler defaults only.
CFLAGS="-O1 -std=gnu89 -w -Wno-error=implicit-function-declaration -Wno-error=implicit-int -Wno-error=int-conversion -Wno-error=incompatible-pointer-types" \
    ./configure --disable-nls --disable-dependency-tracking >/dev/null
make gawk >/dev/null
mkdir -p "$OUT"
cp gawk "$OUT/gawk"
"$OUT/gawk" --version | head -1
