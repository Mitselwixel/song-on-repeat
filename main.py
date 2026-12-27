"""Write the one-line entry for the song-on-repeat bounty."""

import os

LINE = (
    '"Nights" by Frank Ocean has lived on repeat for years; I always rewind '
    "to 3:30, where the beat switches and the whole song tilts into a colder, "
    "lonelier night."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
