def word_counter(text):
    words = text.split()
    characters_with_spaces = len(text)
    characters_without_spaces = len(text.replace(" ", ""))
    sentences = text.count(".") + text.count("!") + text.count("?")

    word_frequency = {}

    for word in words:
        clean_word = word.lower().strip(".,!?;:\"()[]{}")
        if clean_word:
            word_frequency[clean_word] = word_frequency.get(clean_word, 0) + 1

    return {
        "words": len(words),
        "characters_with_spaces": characters_with_spaces,
        "characters_without_spaces": characters_without_spaces,
        "sentences": sentences,
        "word_frequency": word_frequency
    }


def show_results(results):
    print("\n--- WYNIKI ANALIZY ---")
    print(f"Liczba słów: {results['words']}")
    print(f"Liczba znaków ze spacjami: {results['characters_with_spaces']}")
    print(f"Liczba znaków bez spacji: {results['characters_without_spaces']}")
    print(f"Liczba zdań: {results['sentences']}")

    print("\n--- CZĘSTOTLIWOŚĆ SŁÓW ---")
    for word, count in results["word_frequency"].items():
        print(f"{word}: {count}")


def main():
    print("=== WORD COUNTER ===")
    print("Wpisz tekst do analizy:")

    text = input("> ")

    results = word_counter(text)
    show_results(results)


main()