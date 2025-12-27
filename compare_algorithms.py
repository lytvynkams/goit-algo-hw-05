import timeit
from kmp import kmp_search
from boyer_moore import boyer_moore_search
from rabin_karp import rabin_karp_search

files = ["article1.txt", "article2.txt"]

# Підрядки для пошуку
existing_substring = "algorithm"    # реально існуючий у тексті
fake_substring = "qwerty12345"      # вигаданий

algorithms = {
    "KMP": kmp_search,
    "Boyer-Moore": boyer_moore_search,
    "Rabin-Karp": rabin_karp_search
}

for file_name in files:
    with open(file_name, "r", encoding="utf-8") as f:
        text = f.read()
    print(f"\nФайл: {file_name}")

    for substr, desc in [(existing_substring, "існуючий"), (fake_substring, "вигаданий")]:
        print(f"\nПошук підрядка '{substr}' ({desc}):")
        for name, func in algorithms.items():
            timer = timeit.timeit(lambda: func(text, substr), number=10)
            print(f"{name}: {timer:.6f} секунд")