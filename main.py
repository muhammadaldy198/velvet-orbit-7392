import os
# Writes the single prediction line to the output directory.

TEXT = "February 29, 2032: all 1,461 tomorrows I promised since 2028 arrive together, evict me from today, and rent Earth to yesterday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
