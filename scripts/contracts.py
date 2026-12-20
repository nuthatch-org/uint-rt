"""List every public postcondition in src/lib.rt with its proof status.

Usage: python3 scripts/contracts.py [BAZEL_LOG]

A `rattle_library` build fails unless every obligation of every function in the
crate checks (docs/GUIDE.md, "Setting up a crate"), and BUILD.bazel lists no
unproved modules. So when BAZEL_LOG is the output of a completed
`bazel build //:uint_rt` that ends in "Build completed successfully", every
listed function is marked proved. Without such a log every row says "not yet".
"""
import re
import sys
from pathlib import Path

source = Path('src/lib.rt').read_text()
proved = False
if len(sys.argv) > 1:
    log = Path(sys.argv[1]).read_text(errors='replace')
    proved = 'Build completed successfully' in log and '//:uint_rt' in log
status = 'proved (bazel build //:uint_rt)' if proved else 'not yet'
print('| Function | AnTT postcondition | Status |')
print('| --- | --- | --- |')
for name, clause in re.findall(r'pub fn (\w+)\(.*?ensures \{(.*?)\}\s*\n\{', source, re.S):
    spec = ' '.join(clause.split()).replace('|', r'\|')
    print(f'| `{name}` | `{spec}` | {status} |')
