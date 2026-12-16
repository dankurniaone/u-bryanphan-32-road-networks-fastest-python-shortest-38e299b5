import os
from heapq import heapify, heappop, heappush

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))

    out = []
    p = 1
    pop = heappop
    push = heappush
    for _ in range(nums[0]):
        n, m, s = nums[p], nums[p + 1], nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        adj = [[] for _ in range(n)]
        end = p + 3 * m
        for u, v, w in zip(nums[p:end:3], nums[p + 1:end:3], nums[p + 2:end:3]):
            adj[u].append((v << 20) | w)
        p = end

        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        count = 0
        total = 0
        while heap:
            x = pop(heap)
            u = x & 8191
            d = x >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")

    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


main()
