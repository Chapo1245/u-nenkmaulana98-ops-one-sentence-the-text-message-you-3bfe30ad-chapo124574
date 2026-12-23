"""Write the one unsent text message to /output/entry.txt."""

import os

MESSAGE = (
    "I drove past your house on Christmas Eve and slowed down to check "
    "if my stocking was still up by the fireplace, then kept driving before "
    "anyone could wave me in"
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
