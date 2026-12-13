def frequent_words_with_mismatches_and_reverse_complements(text: str, k: int, d: int) -> set[str]:
    try:
        from .reverse_complement import reverse_complement
        from .neighbors import neighbors
    except ImportError:
        from reverse_complement import reverse_complement
        from neighbors import neighbors

    if k <= 0:
        raise ValueError("k must be positive")
    if d < 0:
        raise ValueError("d must be non-negative")
    if k > len(text):
        return set()

    counts = {}
    for i in range(len(text) - k + 1):
        window = text[i:i + k]
        for neighbor in neighbors(window, d):
            # плюс один соседу
            if neighbor in counts:
                counts[neighbor] += 1
            else:
                counts[neighbor] = 1

            # плюс один его обратному комплементу
            reverse = reverse_complement(neighbor)
            if reverse in counts:
                counts[reverse] += 1
            else:
                counts[reverse] = 1

    # ищем максимум
    max_count = 0
    for count in counts.values():
        if count > max_count:
            max_count = count

    # собираем все, у кого частота = максимум
    result = set()
    for pattern, count in counts.items():
        if count == max_count:
            result.add(pattern)
    return result

# print(frequent_words_with_mismatches_and_reverse_complements("ACGTTGCATGTCGCATGATGCATGAGAGCT", 4, 1))
# {'ACAT', 'ATGT'}