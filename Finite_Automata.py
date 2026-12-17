def make_table(pattern):
    alphabet = set(pattern)
    m = len(pattern)
    table = []

    for state in range(m + 1):
        row = {}

        for harf in alphabet:
            word = pattern[:state] + harf
            k = min(m, len(word))

            while not word.endswith(pattern[:k]):
                k -= 1

            row[harf] = k

        table.append(row)

    return table


def search(text, pattern):
    if pattern == '':
        return list(range(len(text) + 1))

    table = make_table(pattern)
    state = 0
    result = []

    for i in range(len(text)):
        state = table[state].get(text[i], 0)

        if state == len(pattern):
            result.append(i - len(pattern) + 1)

    return result


text = "ababa"
pattern = "aba"

print(search(text, pattern))