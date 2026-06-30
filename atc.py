import time
import re

def build_automaton(pattern):
    """Builds a finite automaton for the given pattern."""
    m = len(pattern)
    alphabet = set(pattern)
    aut = [{} for _ in range(m + 1)]

    for q in range(m + 1):
        for a in alphabet:
            k = min(m, q + 1)
            while True:
                if pattern[:k] == (pattern[:q] + a)[-k:]:
                    break
                k -= 1
            aut[q][a] = k
    return aut

def automaton_search(text, pattern):
    """Search pattern in text using finite automaton."""
    aut = build_automaton(pattern)
    q = 0
    result = []
    for i, char in enumerate(text):
        q = aut[q].get(char, 0)
        if q == len(pattern):
            result.append(i - len(pattern) + 1)
    return result

def regex_search(text, pattern):
    """Search pattern using Python's re module."""
    return [m.start() for m in re.finditer(f'(?={re.escape(pattern)})', text)]

def main():
    text = input("Enter the text: ")
    pattern = input("Enter the pattern to search: ")

    # Automaton-based search
    start_auto = time.time()
    auto_result = automaton_search(text, pattern)
    end_auto = time.time()

    # Regex-based search
    start_re = time.time()
    re_result = regex_search(text, pattern)
    end_re = time.time()

    print("\n--- Results ---")
    print(f"Automaton-based match positions: {auto_result}")
    print(f"Regex-based match positions:     {re_result}")

    print("\n--- Time Comparison ---")
    print(f"Automaton search time: {end_auto - start_auto:.6f} seconds")
    print(f"Regex search time:     {end_re - start_re:.6f} seconds")

if __name__ == "__main__":
    main()
