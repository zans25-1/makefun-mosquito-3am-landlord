"""One line from a mosquito who considers itself the landlord."""

from pathlib import Path

LINE = (
    "3:04 a.m. from your lampshade: per clause 9, rent is "
    "payable from your left ankle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100
    assert "\n" not in LINE
    # The brief requires all three: time, room place, and bite spot.
    for required in ("3:04 a.m.", "lampshade", "left ankle"):
        assert required in LINE, required
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
