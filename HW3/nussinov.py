def can_pair(first: str, second: str) -> bool:
    pairs = {"AU", "UA", "GC", "CG"}
    if first + second in pairs:
        return True
    else:
        return False

# print(can_pair("A", "U"))
# print(can_pair("G", "C"))
# print(can_pair("A", "G"))

def build_matrix(seq: str) -> list[list[int]]:
    n = len(seq)
    dp = []

    for i in range(n):
        dp.append([0] * n)

    for length in range(5, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            # левое и правое непарные основания
            dp[i][j] = dp[i + 1][j]
            if dp[i][j - 1] > dp[i][j]:
                dp[i][j] = dp[i][j - 1]

            # крайние основания образуют пару
            if can_pair(seq[i], seq[j]):
                value = dp[i + 1][j - 1] + 1
                if value > dp[i][j]:
                    dp[i][j] = value

            # делим участок на 2 части
            for m in range(i, j):
                value = dp[i][m] + dp[m + 1][j]
                if value > dp[i][j]:
                    dp[i][j] = value
    return dp

# seq = "GGACC"
# seq = "AAACAUGAGGAUUACCCAUGU"
# seq = "CGGGAUGAUGGAUCUUGAUGUGCCGAGACAUUG"

# dp = build_matrix(seq)
# for row in dp:
    # print(row)
# print(dp[0][len(seq) - 1])

def traceback(seq: str, dp: list[list[int]], i: int, j: int) -> list[tuple[int, int]]:
    # если на участке нет пар
    if j - i < 4:
        return []
    if dp[i][j] == 0:
        return []

    if dp[i][j] == dp[i + 1][j]:
        return traceback(seq, dp, i + 1, j)

    if dp[i][j] == dp[i][j - 1]:
        return traceback(seq, dp, i, j - 1)

    if can_pair(seq[i], seq[j]):
        if dp[i][j] == dp[i + 1][j - 1] + 1:
            return [(i + 1, j + 1)] + traceback(seq, dp, i + 1, j - 1)

    for m in range(i, j):
        if dp[i][j] == dp[i][m] + dp[m + 1][j]:
            left = traceback(seq, dp, i, m)
            right = traceback(seq, dp, m + 1, j)
            return left + right
    return []

# seq = "GGACC"
# seq = "AAACAUGAGGAUUACCCAUGU"
# seq = "CGGGAUGAUGGAUCUUGAUGUGCCGAGACAUUG"

# dp = build_matrix(seq)
# print(traceback(seq, dp, 0, len(seq) - 1))

# искомая функция
def nussinov(seq: str) -> list[tuple[int, int]]:
    dp = build_matrix(seq)
    pairs = traceback(seq, dp, 0, len(seq) - 1)
    return pairs

if __name__ == "__main__":
    seq = input()
    pairs = nussinov(seq)
    for i, j in pairs:
        print(i, j, end=" ")
    print()

# 4 15 69 88 107 118 
# 3 21 4 20 5 19 6 18 7 17 9 16 10 15
# 1 17 5 15 7 14 8 13 18 31 19 30 20 29 21 28 23 27