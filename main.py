import os
import sys

LINE = (
    "I'm not a fridge, I'm your unpaid 2 a.m. therapist: you whisper "
    "'just water,' confess your whole life to cold pizza in my light, "
    "then eat the witness."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
