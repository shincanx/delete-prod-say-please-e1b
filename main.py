"""Pin a courteous lost-and-found tag on a very empty database."""

import os


NOTE = (
    "Found: one empty prod, spotless, answers no queries. "
    "Please claim it at my desk; donuts are on me."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
