from pathlib import Path
# A deadbolt is a hard sell to a customer walls cannot stop.

PITCH = "For only $29.95, this LockPro pick-proof deadbolt keeps every intruder out, Mr. Ghost — order today, two keys included, walls not included."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
