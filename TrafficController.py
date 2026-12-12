
import sys


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 8:
        return

    idx = 0

    n, gmin, gmax, P, Q, B, C, previous = data[:8]
    idx = 8

    phases = []

    for _ in range(n):
        q, w, W, r, e, ew, p, pw = data[idx:idx + 8]
        idx += 8
        phases.append([q, w if q else 0, W, r, e, ew if e else 0,
                       p, pw if p else 0])

    total = 0

    while True:
        if not any(q or e or p for q, w, W, r, e, ew, p, pw in phases):
            break

        selected = -1

        emergency = [i for i in range(n) if phases[i][4] > 0]

        if emergency:
            selected = min(emergency, key=lambda i: (-phases[i][5], i))

        else:
            pedestrian = [
                i for i in range(n)
                if phases[i][6] > 0 and phases[i][7] >= P
            ]

            if pedestrian:
                selected = min(pedestrian,
                               key=lambda i: (-phases[i][7], i))

            else:
                maximum_wait = [
                    i for i in range(n)
                    if phases[i][0] > 0 and phases[i][1] >= phases[i][2]
                ]

                if maximum_wait:
                    selected = min(maximum_wait,
                                   key=lambda i: (-phases[i][1], i))

                else:
                    candidates = [
                        i for i in range(n)
                        if phases[i][0] > 0 or phases[i][6] > 0
                    ]

                    other_traffic = any(
                        phases[i][0] > 0 and i != previous - 1
                        for i in range(n)
                    )

                    if other_traffic:
                        candidates = [
                            i for i in candidates
                            if i != previous - 1
                        ]

                    if candidates:
                        selected = min(
                            candidates,
                            key=lambda i: (
                                -(2 * phases[i][0] + phases[i][1]
                                  + (B if phases[i][0] >= Q else 0)),
                                i
                            )
                        )

        if selected == -1:
            break

        phase = phases[selected]
        q, w, W, r, e, ew, p, pw = phase

        if q > 0:
            base = (q + r - 1) // r
            base = max(gmin, min(gmax, base))
        else:
            base = gmin

        duration = base

        if p > 0:
            duration = min(gmax, base + C)

        remaining = duration

        # Emergency vehicles consume no green time.
        phase[4] = 0
        phase[5] = 0

        if phase[6] > 0:
            if remaining >= C:
                remaining -= C
                phase[6] = 0
                phase[7] = 0

        served = min(phase[0], remaining * phase[3])
        phase[0] -= served

        total += duration

        for current in phases:
            if current[0] > 0:
                current[1] += duration
            else:
                current[1] = 0

            if current[4] > 0:
                current[5] += duration
            else:
                current[5] = 0

            if current[6] > 0:
                current[7] += duration
            else:
                current[7] = 0

        previous = selected + 1

    sys.stdout.write(str(total))


if __name__ == "__main__":
    solve()
