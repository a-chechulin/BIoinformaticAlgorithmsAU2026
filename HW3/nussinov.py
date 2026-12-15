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