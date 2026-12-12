import heapq
import sys


def make_intervals(init_val, changes):
    # Each interval is (start_time, end_time, travel_time)
    res = []
    cur_t = 0
    cur_val = init_val

    for t, nxt_val in changes:
        if cur_t < t:
            res.append((cur_t, t, cur_val))
        cur_t = t
        cur_val = nxt_val

    res.append((cur_t, None, cur_val))
    return res


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return

    it = iter(map(int, tokens))
    n = next(it)
    m = next(it)

    adj = [[] for _ in range(n + 1)]

    for _ in range(m):
        u = next(it)
        v = next(it)
        init_time = next(it)
        k = next(it)

        changes = []
        for _ in range(k):
            t = next(it)
            new_t = next(it)
            changes.append((t, new_t))

        segs = make_intervals(init_time, changes)
        adj[u].append((v, segs))
        adj[v].append((u, segs))

    s = next(it)
    d = next(it)

    if s == d:
        print(0)
        print(s)
        print(1, end="")
        return

    # State: (arrival_time, path_length, path_tuple, current_node, visited_mask)
    pq = [(0, 1, (s,), s, 1 << s)]
    best_seen = {}

    while pq:
        arr_t, length, path, u, mask = heapq.heappop(pq)

        if u == d:
            print(arr_t)
            print(" ".join(map(str, path)))
            print(length, end="")
            return

        state_key = (u, mask)
        prev = best_seen.get(state_key)
        if prev is not None and prev <= (arr_t, length, path):
            continue
        best_seen[state_key] = (arr_t, length, path)

        for v, segs in adj[u]:
            if mask & (1 << v):
                continue

            for start_t, end_t, cost in segs:
                if cost < 0:
                    continue
                if end_t is not None and arr_t >= end_t:
                    continue

                dep_t = arr_t if arr_t > start_t else start_t
                if end_t is not None and dep_t >= end_t:
                    continue

                heapq.heappush(pq, (dep_t + cost, length + 1, path + (v,), v, mask | (1 << v)))

    print("NO ROUTE", end="")


if __name__ == "__main__":
    main()