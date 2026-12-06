import os
import sys

ENTRY = "$42,000. Continued de-risking and year-end profit-taking after a 27% weekly drop, with $90B+ daily volume, pushes BTC toward the $41,703 support by 8 December."


def resolve_output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 280:
        print("entry must be 1-280 non-blank characters", file=sys.stderr)
        sys.exit(1)
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote " + path)


if __name__ == "__main__":
    main()
