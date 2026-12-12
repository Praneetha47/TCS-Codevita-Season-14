
import sys
from collections import defaultdict, deque

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    idx = 0

    sx, sy = data[idx], data[idx + 1]
    idx += 2

    dx, dy = data[idx], data[idx + 1]
    idx += 2

    n, required = data[idx], data[idx + 1]
    idx += 2

    if (sx, sy) == (dx, dy):
        sys.stdout.write("0")
        return

    states = []
    north = defaultdict(list)
    south = defaultdict(list)

    for rod in range(n):
        nx, ny, x, y, steps, ns, ss = data[idx:idx + 7]
        idx += 7

        positions = [(nx, ny, x, y)]

        cx = nx + x
        cy = ny + y
        vx = nx - x
        vy = ny - y

        if steps >= 1:
            if (cx - vy) % 2 == 0 and (cy + vx) % 2 == 0:
                positions.append((
                    (cx - vy) // 2,
                    (cy + vx) // 2,
                    (cx + vy) // 2,
                    (cy - vx) // 2
                ))

            if (cx + vy) % 2 == 0 and (cy - vx) % 2 == 0:
                positions.append((
                    (cx + vy) // 2,
                    (cy - vx) // 2,
                    (cx - vy) // 2,
                    (cy + vx) // 2
                ))

        if steps >= 2:
            positions.append((x, y, nx, ny))

        for a, b, c, d in set(positions):
            state = len(states)
            states.append((rod, a, b, c, d, ns, ss))

            north[(a, b)].append(state)
            south[(c, d)].append(state)

    queue = deque()
    visited = set()

    for i, state in enumerate(states):
        rod, a, b, c, d, ns, ss = state

        if (a, b) == (sx, sy):
            visited.add((i, 0))
            queue.append((i, 0, 1))

        if (c, d) == (sx, sy):
            visited.add((i, 1))
            queue.append((i, 1, 1))

    answer = -1

    while queue:
        current, direction, distance = queue.popleft()

        rod, a, b, c, d, ns, ss = states[current]

        if direction == 0:
            exit_point = (c, d)

            if exit_point == (dx, dy):
                answer = distance
                break

            for nxt in north.get(exit_point, []):
                next_rod, na, nb, nc, nd, nns, nss = states[nxt]

                if next_rod == rod:
                    continue

                if ss + nns < required:
                    continue

                key = (nxt, 0)

                if key not in visited:
                    visited.add(key)
                    queue.append((nxt, 0, distance + 1))

        else:
            exit_point = (a, b)

            if exit_point == (dx, dy):
                answer = distance
                break

            for nxt in south.get(exit_point, []):
                next_rod, na, nb, nc, nd, nns, nss = states[nxt]

                if next_rod == rod:
                    continue

                if ns + nss < required:
                    continue

                key = (nxt, 1)

                if key not in visited:
                    visited.add(key)
                    queue.append((nxt, 1, distance + 1))

    sys.stdout.write(str(answer))


if __name__ == "__main__":
    solve()
