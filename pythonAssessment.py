
import re
import string
from collections import Counter


def read_file(filepath):
    
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def count_specific_word(text, search_word):
    """
    Count occurrences of search_word in text (case-insensitive, whole-word match).
    Returns an integer (0 if no matches).
    """
    if not text or not search_word:
        return 0

    pattern = r"\b" + re.escape(search_word) + r"\b"
    matches = re.findall(pattern, text, flags=re.IGNORECASE)
    return len(matches)


def identify_most_common_word(text):
    """
    Return the most common word in text (case-insensitive).
    Returns None if text is empty.
    """
    if not text or not text.strip():
        return None

    translator = str.maketrans("", "", string.punctuation + "“”‘’—–")
    cleaned = text.translate(translator).lower()
    words = cleaned.split()

    if not words:
        return None

    counts = Counter(words)

    word_list = list(counts.items())
    index = 0
    most_common_word = word_list[0][0]
    most_common_count = word_list[0][1]
    while index < len(word_list):
        word, count = word_list[index]
        if count > most_common_count:
            most_common_word = word
            most_common_count = count
        index += 1

    return most_common_word


def calculate_average_word_length(text):
    """
    Return the average word length as a float.
    Excludes punctuation/special characters. Returns 0 for empty string.
    """
    if not text or not text.strip():
        return 0

    translator = str.maketrans("", "", string.punctuation + "“”‘’—–")
    cleaned = text.translate(translator)
    words = [w for w in cleaned.split() if any(ch.isalnum() for ch in w)]

    if not words:
        return 0

    total_length = 0
    for word in words:
        total_length += len(word)

    return total_length / len(words)


def count_paragraphs(text):
    """
    Count paragraphs based on empty lines between blocks of text.
    Empty string returns 1.
    """
    if not text or not text.strip():
        return 1

    blocks = re.split(r"\n\s*\n", text.strip())
    paragraphs = [b for b in blocks if b.strip()]
    return len(paragraphs)


def count_sentences(text):
    """
    Count sentences based on ., !, and ? punctuation.
    Empty string returns 1.
    """
    if not text or not text.strip():
        return 1

    sentences = re.split(r"[.!?]+", text.strip())
    count = 0
    for s in sentences:
        if s.strip():
            count += 1
    return count


def main():
    filepath = "ACME Inc. Unveils Revolutionary Apple Pie Machine,.txt"

    try:
        text = read_file(filepath)
    except FileNotFoundError:
        print(f"Error: Could not find '{filepath}'.")
        return

    search_word = "the"

    specific_count = count_specific_word(text, search_word)
    most_common = identify_most_common_word(text)
    avg_length = calculate_average_word_length(text)
    paragraph_count = count_paragraphs(text)
    sentence_count = count_sentences(text)

    if specific_count > 0:
        print(f"The word '{search_word}' appears {specific_count} times.")
    else:
        print(f"The word '{search_word}' was not found in the article.")

    if most_common is not None:
        print(f"Most common word: '{most_common}'")
    else:
        print("Most common word: None (empty article)")

    print(f"Average word length: {avg_length:.2f}")
    print(f"Number of paragraphs: {paragraph_count}")
    print(f"Number of sentences: {sentence_count}")


if __name__ == "__main__":
    main()