
import sys

def solve():
    data = sys.stdin.read().split()
    pos = 0

    n = int(data[pos])
    p = int(data[pos + 1])
    t = int(data[pos + 2])
    q = int(data[pos + 3])
    k = int(data[pos + 4])
    b = int(data[pos + 5])
    pos += 6

    words = []
    frequency = {}

    for _ in range(n):
        word = data[pos]
        score = int(data[pos + 1])
        pos += 2

        if word not in frequency:
            words.append(word)

        frequency[word] = score

    pair = {}

    for _ in range(p):
        a = data[pos]
        c = data[pos + 1]
        weight = int(data[pos + 2])
        pos += 3

        pair[a + c] = weight

    triplet = {}

    for _ in range(t):
        a = data[pos]
        c = data[pos + 1]
        d = data[pos + 2]
        weight = int(data[pos + 3])
        pos += 4

        triplet[a + c + d] = weight

    transition = {}
    history = {}

    for word in words:
        score = 0

        for i in range(len(word) - 1):
            score += pair.get(word[i:i + 2], 0)

        for i in range(len(word) - 2):
            score += triplet.get(word[i:i + 3], 0)

        transition[word] = score
        history[word] = 0

    result = []

    for _ in range(q):
        command = data[pos]
        value = data[pos + 1]
        pos += 2

        if command == "SELECT":
            history[value] += 1

        elif command == "TYPE":
            matches = []

            for word in words:
                if word.startswith(value):
                    score = (
                        frequency[word]
                        + history[word] * b
                        + transition[word]
                    )

                    matches.append((score, word))

            matches.sort(key=lambda x: (-x[0], x[1]))

            result.append(str(len(matches)))

            for score, word in matches[:k]:
                result.append(word + " " + str(score))

    sys.stdout.write("\n".join(result))


if __name__ == "__main__":
    solve()
