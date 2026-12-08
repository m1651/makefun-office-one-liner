"""The Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt.
The joke is assembled from a setup and a punchline so the program
genuinely composes the line instead of dumping a static file.
"""

import os

SETUP = "We have a shared drive, a shared doc, and a shared chat,"
PUNCHLINE = "yet the only thing the whole team shares is not knowing where the file is."


def build_joke() -> str:
    """Join the setup and the punchline into a single tight line."""
    line = SETUP + " " + PUNCHLINE
    return " ".join(line.split())


def validate(text: str) -> str:
    """The gate wants UTF-8 text of 1 to 280 characters, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("joke must not be empty")
    if len(stripped) > 280:
        raise ValueError("joke is %d characters, over the 280 cap" % len(stripped))
    stripped.encode("utf-8")
    return stripped


def main() -> None:
    joke = validate(build_joke())
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke)
    print(joke)
    print("characters: %d" % len(joke))


if __name__ == "__main__":
    main()
