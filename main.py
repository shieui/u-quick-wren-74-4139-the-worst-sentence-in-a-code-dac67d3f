"""Write the single worst sentence in a code review to /output/entry.txt."""

import os

SENTENCE = "Your test passes, but only because it never actually runs the code it's supposed to test."


def main():
    # The gate allows 1-280 characters; fail loudly rather than emit bad output.
    if not 1 <= len(SENTENCE) <= 280:
        raise ValueError("entry sentence must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
