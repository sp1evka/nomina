def count_words(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return len(text.split())

if __name__ == "__main__":
    examples = ["  Hello   world  ", "", "   ", "Python", "One two three"]
    for s in examples:
        print(f"{s!r} -> {count_words(s)}")