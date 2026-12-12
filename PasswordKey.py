import sys

MIRROR_TRANSFORMS = {
    "b": "d",
    "d": "b",
    "p": "q",
    "q": "p",
    "P": "q",
    "A": "A",
    "H": "H",
    "I": "I",
    "M": "M",
    "O": "O",
    "T": "T",
    "U": "U",
    "V": "V",
    "W": "W",
    "X": "X",
    "Y": "Y",
    "o": "o",
    "v": "v",
    "w": "w",
    "x": "x",
}

WATER_TRANSFORMS = {
    "b": "P",
    "P": "b",
    "d": "q",
    "q": "d",
    "M": "W",
    "W": "M",
    "p": "b",
    "B": "B",
    "C": "C",
    "D": "D",
    "E": "E",
    "H": "H",
    "I": "I",
    "K": "K",
    "O": "O",
    "X": "X",
    "c": "c",
    "o": "o",
    "x": "x",
}


def apply_step(ch, op):
    if op == "M":
        return MIRROR_TRANSFORMS.get(ch)
    if op == "W":
        return WATER_TRANSFORMS.get(ch)
    return None


def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    idx = 0
    rows = int(tokens[idx]); idx += 1
    cols = int(tokens[idx]); idx += 1

    matrix = [
        [chr(int(tokens[idx + r * cols + c])) for c in range(cols)]
        for r in range(rows)
    ]
    idx += rows * cols

    ops = tokens[idx].upper()
    step_count = len(ops)
    if step_count == 0:
        return

    total_score = 0
    cache = {}

    for r in range(rows):
        for c in range(cols):
            start = (r + c) % step_count
            ch = matrix[r][c]
            key = (start, ch)

            if key not in cache:
                result = ch
                valid = True
                for offset in range(step_count):
                    op = ops[(start + offset) % step_count]
                    result = apply_step(result, op)
                    if result is None:
                        valid = False
                        break
                cache[key] = ord(result) if valid else 0

            total_score += cache[key]

    sys.stdout.write(str(total_score))


if __name__ == "__main__":
    solve()