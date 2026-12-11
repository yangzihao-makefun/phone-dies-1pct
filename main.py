import os

# The moment a phone dies at 1%: panic, bargaining, farewell tour.
# One line, tight enough to land in a single breath.
# Revised: farewell-tour framing replaces a plain battery gag.
LINE = (
    "At 1% my phone didn't die, it staged a farewell tour: brightness "
    "to max, flashlight on, and one last photo of my own panic."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
