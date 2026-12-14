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

profile = profile_with_pseudocounts(["ATG", "ACG", "ATC"], 3)
# print(kmer_probability("ATG", profile))
# print(kmer_probability("GGG", profile))

def random_motifs(dna: list[str], k: int, rng: random.Random) -> list[str]:
    motifs = []

    for sequence in dna:
        i = rng.randint(0, len(sequence) - k)
        motifs.append(sequence[i:i + k])

    return motifs

# dna = ["ACGTAC", "TTGCAT", "AGCTGA"]
rng = random.Random(42)
# print(random_motifs(dna, 3, rng))

def profile_randomly_generated_kmer(text: str, k: int, profile: dict[str, list[float]], rng: random.Random) -> str:
    kmers = []
    weights = []

    # получаем все k-меры и их веса
    for i in range(len(text) - k + 1):
        pattern = text[i:i + k]
        kmers.append(pattern)
        weights.append(kmer_probability(pattern, profile))

    result = rng.choices(kmers, weights=weights, k=1)

    return result[0]

# сид и profile заданы раньше
# for i in range(10):
    # print(profile_randomly_generated_kmer("ATGACGATC", 3, profile, rng))

def gibbs_sampler(dna: list[str], k: int, n_iterations: int, rng: random.Random) -> list[str]:
    motifs = random_motifs(dna, k, rng)
    best_motifs = motifs.copy()

    for iteration in range(n_iterations):
        # выбираем случайный мотив
        i = rng.randint(0, len(dna) - 1)

        # исключаем его из набора для построения профиля
        other_motifs = motifs[:i] + motifs[i + 1:]
        profile = profile_with_pseudocounts(other_motifs, k)

        # заменяем выбранный
        motifs[i] = profile_randomly_generated_kmer(dna[i], k, profile, rng)

        # берём лучший набор
        if score(motifs) < score(best_motifs):
            best_motifs = motifs.copy()

    return best_motifs

# motifs = ["ATG", "ACG", "TCA", "ATC", "ATG"]
# i = 2
# print(motifs[:i] + motifs[i + 1:])

def repeated_gibbs_sampler(dna: list[str], k: int, n_iterations: int, n_restarts: int, seed: int) -> tuple[list[str], list[int]]:
    rng = random.Random(seed)

    best_motifs = []
    scores = []

    for i in range(n_restarts):
        motifs = gibbs_sampler(dna, k, n_iterations, rng)
        current_score = score(motifs)
        scores.append(current_score)

        if i == 0 or current_score < score(best_motifs):
            best_motifs = motifs.copy()

    return best_motifs, scores

dna = ["ATGCCG", "GATGTC", "CGATGA"]
best_motifs, scores = repeated_gibbs_sampler(dna, 3, 200, 30, 42)
print(best_motifs)
print(score(best_motifs))
print(scores)