# One-line entry: writes the excuse sentence to entry.txt.
import os

SENTENCE = (
    "Sorry, my calendar reminded me so aggressively I assumed "
    "it was spam and reported the meeting."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
