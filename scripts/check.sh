#!/usr/bin/env bash
set -euo pipefail
count=0
while read -r request expected; do
    actual=$(printf %s "$request" | xxd -r -p | "$1" | xxd -p -c 512)
    ((++count))
    if [[ "$actual" != "$expected" ]]; then
        echo "vector $count: expected $expected, got $actual" >&2
        exit 1
    fi
done < "$2"
test "$count" -ge 500
echo "$count overflowing_add, $count overflowing_sub passed"
