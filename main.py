"""Write the one-line snooze excuse to /output/entry.txt."""
import os

# Winner after scoring 7 candidates against the kit rubric (see CANDIDATES.md):
# explicit snooze excuse, concrete physical image, nine-minute specificity,
# and a short punch word ("ransom") at the end.
LINE = "I hit snooze because my pillow had me in a headlock; nine minutes was the ransom."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
