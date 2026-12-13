# посимвольный подсчёт несовпадений двух строк
def hamming_distance(first: str, second: str) -> int:
    count = 0
    if len(first) != len(second):
        raise ValueError("strings must have equal length")
    for i in range(len(first)):
        if first[i] != second[i]: 
            count += 1
    return count

# число строек отличающихся от данной на d нуклеотидов
def neighbors(pattern: str, d: int) -> set[str]:
    if d < 0:
        raise ValueError("d must be non-negative")
    if d == 0:
        return {pattern}
    if len(pattern) == 1:
        return set("ACGT")
    result = set()
    for text in neighbors(pattern[1:], d):
        if hamming_distance(pattern[1:], text) < d:
            for nt in "ACGT":
                result.add(nt + text)
        else:
            result.add(pattern[0] + text)
    return result

# print(hamming_distance("attata", "attagc"))
# print(neighbors("attatagc",2))
# print(len(neighbors("attatagc",2)))