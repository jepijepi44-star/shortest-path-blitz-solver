# V9 (candidate): heap + dict-bucket Dial's for small max_w; stamp-based targets, no sets.
import os
import sys
from heapq import heappush, heappop
INF = 1 << 62
DIAL_MAX_W = 4096

def _heap_search(adj, dist, tgt, mark, s, n_targets):
    push = heappush; pop = heappop
    dist[s] = 0
    h = [(0, s)]
    remaining = n_targets
    while h and remaining:
        d, u = pop(h)
        if d != dist[u]:
            continue
        if tgt[u] == mark:
            remaining -= 1
            if not remaining:
                return
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(h, (nd, v))

def _dial_search(adj, dist, tgt, mark, s, n_targets):
    buckets = {}
    bh = []
    push = heappush; pop = heappop
    dist[s] = 0
    buckets[0] = [s]
    push(bh, 0)
    remaining = n_targets
    while bh and remaining:
        d = pop(bh)
        b = buckets.pop(d)
        for u in b:
            if dist[u] != d:
                continue
            if tgt[u] == mark:
                remaining -= 1
                if not remaining:
                    return
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    bl = buckets.get(nd)
                    if bl is None:
                        buckets[nd] = [v]
                        push(bh, nd)
                    else:
                        bl.append(v)

def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    max_w = 0
    idx = 3
    for _ in range(m):
        u = nums[idx]; v = nums[idx+1]; w = nums[idx+2]; idx += 3
        adj[u].append((v, w))
        if w > max_w: max_w = w
    by_src = {}
    for i in range(q):
        s = nums[idx]; t = nums[idx+1]; idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = [(i, t)]
        else:
            d.append((i, t))
    ans = [-1] * q
    if m == 0:
        for s, qs in by_src.items():
            for i, t in qs:
                if s == t:
                    ans[i] = 0
        return ans
    use_dial = 0 < max_w <= DIAL_MAX_W
    tgt = [0] * n
    mark = 0
    for s, qs in by_src.items():
        mark += 1
        nt = 0
        for _, t in qs:
            if tgt[t] != mark:
                tgt[t] = mark
                nt += 1
        dist = [INF] * n
        if use_dial:
            _dial_search(adj, dist, tgt, mark, s, nt)
        else:
            _heap_search(adj, dist, tgt, mark, s, nt)
        for i, t in qs:
            dt = dist[t]
            if dt != INF:
                ans[i] = dt
    return ans


def _io_paths():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        return (os.path.join(in_dir, name),
                os.path.join(out_dir, name[:-3] + ".out"))
    return (None, None)


def main():
    in_path, out_path = _io_paths()
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        out = solve(data)
        text = "\n".join(map(str, out))
        if out:
            text += "\n"
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            f.write(text)
    else:
        data = sys.stdin.buffer.read()
        out = solve(data)
        sys.stdout.write("\n".join(map(str, out)))
        if out:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
