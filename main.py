"""Write and print the umbrella's storm excuse."""
import os

ENTRY = "I survived a hundred drizzles for you, but that sideways gust hit like your boss moving the meeting earlier, so I folded before the puddle could finish the paperwork."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as file:
            file.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as file:
            file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
