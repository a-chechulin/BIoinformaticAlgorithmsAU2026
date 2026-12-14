import random

def score(motifs: list[str]) -> int:
    result = 0
    t = len(motifs)
    if t == 0:
        return 0
    k = len(motifs[0])

    # перебираем позиции в мотивах
    for j in range(k):
        counts = {"A": 0, "C": 0, "G": 0, "T": 0}

        for i in range(t):
            counts[motifs[i][j]] += 1

        max_count = 0
        for count in counts.values():
            if count > max_count:
                max_count = count

        result += t - max_count

    return result

# print(score(["ACGTA", "ACGTT", "ACGTA"]))
# print(score(["AAA", "AAA", "AAA"]))
# print(score(["AA", "CC", "GG", "TT"]))

def profile_with_pseudocounts(motifs: list[str], k: int) -> dict[str, list[float]]:
    t = len(motifs)

    # pseudocounts
    profile = {"A": [1] * k, "C": [1] * k, "G": [1] * k, "T": [1] * k,}
    for motif in motifs:
        for j in range(k):
            profile[motif[j]][j] += 1
    # вероятность
    for nucleotide in profile:
        for j in range(k):
            profile[nucleotide][j] /= t + 4

    return profile

# profile = profile_with_pseudocounts(["ATG", "ACG", "ATC"], 3)
# for nucleotide in profile:
    # print(nucleotide, [round(p, 3) for p in profile[nucleotide]])

def kmer_probability(pattern: str, profile: dict[str, list[float]]) -> float:
    probability = 1

    for j in range(len(pattern)):
        probability *= profile[pattern[j]][j]

    return probability

# profile = profile_with_pseudocounts(["ATG", "ACG", "ATC"], 3)
# print(kmer_probability("ATG", profile))
# print(kmer_probability("GGG", profile))