import os
from _heapq import heapify, heappop, heappush

# Nodes are below 5000, so 13 low bits hold a node id.
NODE_BITS = 13
NODE_MASK = (1 << NODE_BITS) - 1
UNREACHED = 1 << 60


def dijkstra(n, adj, hubs):
    """Return (reachable count, sum of distances) over all hubs at once."""
    dist = [UNREACHED] * n
    heap = []
    for h in hubs:
        dist[h] = 0
        heap.append(h)
    heapify(heap)
    count = 0
    total = 0
    while heap:
        packed = heappop(heap)
        u = packed & NODE_MASK
        d = packed >> NODE_BITS
        if d != dist[u]:
            continue
        count += 1
        total += d
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd << NODE_BITS) | v)
    return count, total


def solve_map(data, pos):
    """Parse one map at pos and return (answer line, next pos)."""
    n, m, s = data[pos], data[pos + 1], data[pos + 2]
    pos += 3
    hubs = data[pos:pos + s]
    pos += s
    adj = [[] for _ in range(n)]
    end = pos + 3 * m
    while pos < end:
        adj[data[pos]].append((data[pos + 1], data[pos + 2]))
        pos += 3
    count, total = dijkstra(n, adj, hubs)
    return f"{count} {total}", pos


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(input_dir) if f.endswith(".in"))
    in_path = os.path.join(input_dir, name)
    out_path = os.path.join(output_dir, name[:-3] + ".out")

    with open(in_path, "rb") as f:
        data = list(map(int, f.read().split()))

    num_maps = data[0]
    pos = 1
    lines = []
    for _ in range(num_maps):
        line, pos = solve_map(data, pos)
        lines.append(line)

    with open(out_path, "wb") as f:
        f.write(("\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
