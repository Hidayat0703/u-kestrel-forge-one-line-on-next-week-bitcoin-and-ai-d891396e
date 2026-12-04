from pathlib import Path


LINE = "Next week Bitcoin breaks $120,000, and AI agents spend the rally's profits hiring humans to click 'I am not a robot'."


def write_entry() -> None:
    content = LINE + "\n"
    mounted_output = Path("/output/entry.txt")
    try:
        mounted_output.parent.mkdir(parents=True, exist_ok=True)
        mounted_output.write_text(content, encoding="utf-8")
    except OSError:
        local_output = Path(__file__).resolve().parent / "output" / "entry.txt"
        local_output.parent.mkdir(parents=True, exist_ok=True)
        local_output.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
