"""Generate little-endian binary requests and replies as hex TSV."""
import random

N = 1 << 256
rng = random.Random(256)
edges = [0, 1, 2, N - 1, N - 2, N // 2, N // 2 - 1]
for i in (64, 128, 192):
    edges.extend([(1 << i) - 1, 1 << i, (1 << i) + 1])
pairs = [(x, y) for x in edges for y in edges]
for _ in range(128):
    x, y = rng.randrange(N), rng.randrange(N)
    pairs.extend([(x, y), (y, x)])


def word(x):
    return (x % N).to_bytes(32, 'little')


for x, y in pairs:
    request = word(x) + word(y)
    m = y % (1 << 64)
    order = 0 if x < y else (1 if x == y else 2)
    reply = (word(x + y) + bytes([x + y >= N]) + word(x - y) + bytes([x < y])
             + word(x * m) + (x * m >> 256).to_bytes(8, 'little') + bytes([order]))
    print(request.hex(), reply.hex(), sep='\t')
