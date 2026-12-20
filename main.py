# Authored for the sick-excuse one-liner: canonical thermometer-in-tea self-own.
# Build notes: 8 candidates drafted, first discarded as presumed taken;
# winner ends on the action of paying Dana $5 for a refill.
import os

LINE = (
    "Sorry -- I warmed the thermometer in Dana's ginger tea to fake 38.9, "
    "drank the whole mug to hide it, and paid her $5 for a refill."
)

def main() -> None:
    # Gate: one line, at most 160 characters (asserted in bytes and chars).
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert 1 <= len(LINE.encode("utf-8")) <= 160, len(LINE.encode("utf-8"))
    assert LINE.isascii()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert os.path.isfile(path)


if __name__ == "__main__":
    main()
