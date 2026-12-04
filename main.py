from pathlib import Path


LINE = "Next week Bitcoin breaks $120,000, and AI agents spend the rally's profits hiring humans to click 'I am not a robot'."


def write_entry() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent / "output"
        output_dir.mkdir(exist_ok=True)

    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    write_entry()
