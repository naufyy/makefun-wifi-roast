"""Entry: a one-line roast of my own Wi-Fi network.

Writes the winning line to /output/entry.txt.
"""

import pathlib

TEXT = "My video call froze on my own face for ten minutes while you showed four bars. I have had more honest conversations with a loading screen."


def main():
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
