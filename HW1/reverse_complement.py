# нужно взять строку, каждому её символу сопоставить
# противоположный из алфавита, и перевернуть результат
def reverse_complement(pattern: str) -> str:
    complement = {
        "A": "T", "T": "A", "C": "G", "G": "C",
        "a": "t", "t": "a", "c": "g", "g": "c",
        }
    result = ""
    for ch in reversed(pattern):
        result += complement[ch]
    return result

# print(reverse_complement("cattatgataatAtgcCtgaGctaTagc"))