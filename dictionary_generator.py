
COMMON_PASSWORDS = [
    "password",
    "welcome",
    "admin",
    "qwerty",
    "letmein",
    "iloveyou",
    "changeme"
]


def generate_dictionary(
    custom_words,
    include_common=True,
    include_case_variations=True,
    include_number_variations=True,
    max_results=5000
):
    words = set()

    # Add common test passwords
    if include_common:
        words.update(COMMON_PASSWORDS)

    # Add custom sample words
    for word in custom_words:
        word = word.strip()

        if word:
            words.add(word)

    # Generate case variations
    if include_case_variations:
        new_words = set()

        for word in words:
            new_words.add(word.lower())
            new_words.add(word.upper())
            new_words.add(word.capitalize())

        words.update(new_words)

    # Generate controlled numeric suffix variations
    if include_number_variations:
        new_words = set()

        for word in words:
            for number in ["1", "12", "123", "2026"]:
                new_words.add(word + number)

        words.update(new_words)

    # Limit output size
    return sorted(words)[:max_results]


def save_dictionary(words, filename="generated_wordlist.txt"):

    with open(filename, "w", encoding="utf-8") as file:

        for word in words:
            file.write(word + "\n")

    return filename
