"""List public postconditions without inferring proof success from source."""
import re
from pathlib import Path

source = Path('src/lib.rt').read_text()
print('| Function | AnTT postcondition | Status |')
print('| --- | --- | --- |')
for name, clause in re.findall(r'pub fn (\w+)\(.*?ensures \{(.*?)\}\s*\n\{', source, re.S):
    spec = ' '.join(clause.split()).replace('|', r'\|')
    print(f'| `{name}` | `{spec}` | not yet |')
