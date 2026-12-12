import sys
from fractions import Fraction


def round_up(val):
    return (val.numerator + val.denominator - 1) // val.denominator


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return

    it = iter(map(int, tokens))
    cap = next(it)
    init_water = next(it)
    total_time = next(it)
    n_pipes = next(it)
    n_leaks = next(it)

    # Track net inlet and outlet rate changes at each event timestamp
    changes_at = {}
    inlet_rate = 0
    outlet_rate = 0

    for _ in range(n_pipes):
        base_rate = next(it)
        num_updates = next(it)
        pipe_updates = {}
        for _ in range(num_updates):
            t = next(it)
            rate = next(it)
            if 0 <= t < total_time:
                pipe_updates[t] = rate

        curr = pipe_updates.get(0, base_rate)
        inlet_rate += curr
        for t in sorted(pipe_updates):
            if t == 0:
                continue
            new_rate = pipe_updates[t]
            if t not in changes_at:
                changes_at[t] = [0, 0]
            changes_at[t][0] += new_rate - curr
            curr = new_rate

    for _ in range(n_leaks):
        base_leak = next(it)
        num_updates = next(it)
        leak_updates = {}
        for _ in range(num_updates):
            t = next(it)
            leak = next(it)
            if 0 <= t < total_time:
                leak_updates[t] = leak

        curr = leak_updates.get(0, base_leak)
        outlet_rate += curr
        for t in sorted(leak_updates):
            if t == 0:
                continue
            new_leak = leak_updates[t]
            if t not in changes_at:
                changes_at[t] = [0, 0]
            changes_at[t][1] += new_rate - curr if False else new_leak - curr
            curr = new_leak

    level = Fraction(init_water)
    overflow = Fraction(0)
    empty_time = Fraction(0) if init_water == 0 else None
    full_time = Fraction(0) if init_water == cap else None

    last_t = 0
    for t in sorted(changes_at) + [total_time]:
        dt = Fraction(t - last_t)
        net = inlet_rate - outlet_rate

        if dt > 0:
            if net > 0:
                if level == cap:
                    overflow += net * dt
                else:
                    need = cap - level
                    time_to_full = need / net
                    if time_to_full <= dt:
                        if full_at_none := (full_time is None):
                            full_time = Fraction(last_t) + time_to_full
                        overflow += net * (dt - time_to_full)
                        level = Fraction(cap)
                    else:
                        level += net * dt
            elif net < 0:
                if level > 0:
                    time_to_empty = level / (-net)
                    if time_to_empty <= dt:
                        if empty_time is None:
                            empty_time = Fraction(last_t) + time_to_empty
                        level = Fraction(0)
                    else:
                        level += net * dt

        last_t = t
        if t in changes_at:
            inlet_rate += changes_at[t][0]
            outlet_rate += changes_at[t][1]

    res_empty = -1 if empty_time is None else round_up(empty_time)
    res_full = -1 if full_time is None else round_up(full_time)
    res_overflow = round_up(overflow)

    print(res_empty)
    print(res_full)
    print(res_overflow, end="")


if __name__ == "__main__":
    main()