import re
import socket
from collections import Counter

DATA_DIR = "/home/data"
OUTPUT_DIR = "/home/data/output"


def read_file(filepath):
    with open(filepath, "r") as f:
        return f.read()


def get_words(text):
    """Extract words from text (simple split on non-alpha characters)."""
    return re.findall(r"[a-zA-Z''\u2019]+", text)


def expand_contractions(word):
    """Split contractions into individual words.
    e.g. can't -> [can, t], I'm -> [I, m], don't -> [don, t]
    """
    # Normalize curly apostrophes to straight
    word = word.replace("\u2019", "'").replace("\u2018", "'")
    # Split on apostrophe
    parts = word.split("'")
    return [p for p in parts if p]


def top_n_words(words, n=3):
    """Return top n most frequent words (case-insensitive)."""
    counts = Counter(w.lower() for w in words)
    return counts.most_common(n)


def get_ip_address():
    """Get the IP address of the container."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return socket.gethostbyname(socket.gethostname())


def main():
    import os
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Read files
    if_text = read_file(f"{DATA_DIR}/IF.txt")
    always_text = read_file(f"{DATA_DIR}/AlwaysRememberUsThisWay.txt")

    # a. Count words in each file
    if_words = get_words(if_text)
    always_words = get_words(always_text)
    if_count = len(if_words)
    always_count = len(always_words)

    # b. Grand total
    grand_total = if_count + always_count

    # c. Top 3 most frequent words in IF.txt
    top3_if = top_n_words(if_words, 3)

    # d. Handle contractions in AlwaysRememberUsThisWay.txt, then top 3
    always_expanded = []
    for w in always_words:
        always_expanded.extend(expand_contractions(w))
    top3_always = top_n_words(always_expanded, 3)

    # e. IP address
    ip_address = get_ip_address()

    # f. Write results
    lines = []
    lines.append(f"Word count in IF.txt: {if_count}")
    lines.append(f"Word count in AlwaysRememberUsThisWay.txt: {always_count}")
    lines.append(f"Grand total word count: {grand_total}")
    lines.append("")
    lines.append("Top 3 most frequent words in IF.txt:")
    for word, count in top3_if:
        lines.append(f"  '{word}': {count}")
    lines.append("")
    lines.append("Top 3 most frequent words in AlwaysRememberUsThisWay.txt (contractions split):")
    for word, count in top3_always:
        lines.append(f"  '{word}': {count}")
    lines.append("")
    lines.append(f"IP address of the container: {ip_address}")

    result = "\n".join(lines) + "\n"

    output_path = f"{OUTPUT_DIR}/result.txt"
    with open(output_path, "w") as f:
        f.write(result)

    # Print to console
    print(result, end="")


if __name__ == "__main__":
    main()
